from __future__ import annotations

import json
import logging
from copy import copy
from pathlib import Path
import re
import time
from typing import Any, Callable, Literal

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel, ConfigDict, Field, model_validator

from . import rules
from .librarian import (
    AnthropicFoodEx2Answerer,
    AnthropicFoodEx2Solver,
    AnthropicWikiLibrarian,
    AnthropicWikiPageSelector,
    JsonFoodEx2Answerer,
    JsonWikiPageSelector,
    PageSelectionResult,
    infer_model_provider,
    resolve_answerer_model,
    resolve_selector_model,
)
from .jev_selector import JevWikiPageSelector
from .policy import build_policy_contract
from .qdrant_ask import QdrantAskError, retrieve_qdrant_ask_context
from .rag_skeleton import (
    apply_rag_skeleton,
    detect_reporting_domain,
    question_with_reporting_domain,
)
from .rag_index import (
    DEFAULT_WIKI_CATEGORIES,
    DEFAULT_WIKI_CHUNK_MAX_CHARS,
    get_wiki_rag_status,
)
from .selection_policy import enforce_skeleton, load_selection_policy
from .wiki_store import WikiPage, WikiStore


_WIKI_LINK_RE = re.compile(r"\[\[([a-zA-Z0-9_\-]+)(?:\|[^\]]+)?\]\]")
_SEARCH_TOKEN_RE = re.compile(r'"([^"]+)"|(\S+)')
_SEARCH_TOKEN_TRIM = " \t\r\n.,;:!?()[]{}'“”"
REPO_ROOT = Path(__file__).resolve().parent.parent
store = WikiStore(REPO_ROOT)
librarian_runner: AnthropicWikiLibrarian | Any | None = None
selector_runner: Any | None = None
ask_selector_runner: Any | None = None
solver_runner: AnthropicFoodEx2Solver | Any | None = None
answerer_runner: AnthropicFoodEx2Answerer | Any | None = None
logger = logging.getLogger("wiki_api")
if not logging.getLogger().handlers:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")


def _uses_messages_client(model: str | None) -> bool:
    return infer_model_provider(model) in {"anthropic", "lmstudio"}


def get_librarian_runner() -> AnthropicWikiLibrarian | Any:
    global librarian_runner
    if librarian_runner is None:
        librarian_runner = AnthropicWikiLibrarian(store=store)
    return librarian_runner


def get_selector_runner(
    *,
    model: str | None = None,
    max_pages: int | None = None,
    reasoning_effort: str | None = None,
    scope: str = "coding",
) -> Any:
    """Return a selector for the given catalog scope ("coding" or "ask").

    `catalog_scope` is fixed at construction time and never mutated afterwards
    on a shared instance — the two default singletons below
    (`selector_runner` for coding, `ask_selector_runner` for ask) are each
    built once, locked to their own scope, so /wiki/context-pack and
    /wiki/ask can never cross-contaminate each other's catalog even though
    both may share the no-override code path in the same running process.
    """
    def build_selector() -> Any:
        resolved_model = resolve_selector_model(model)
        kwargs: dict[str, Any] = {
            "store": store,
            "model": resolved_model,
            "max_pages": max_pages,
            "catalog_scope": scope,
        }
        if infer_model_provider(resolved_model) == "typesafe":
            return JevWikiPageSelector(**kwargs)
        if reasoning_effort is not None:
            kwargs["reasoning_effort"] = reasoning_effort
        if _uses_messages_client(resolved_model):
            return AnthropicWikiPageSelector(**kwargs)
        return JsonWikiPageSelector(**kwargs)

    if model is not None or reasoning_effort is not None:
        return build_selector()

    if scope == "ask":
        global ask_selector_runner
        if ask_selector_runner is None:
            ask_selector_runner = build_selector()
        return ask_selector_runner

    global selector_runner
    if selector_runner is None:
        selector_runner = build_selector()
    return selector_runner


def get_solver_runner() -> AnthropicFoodEx2Solver | Any:
    global solver_runner
    if solver_runner is None:
        solver_runner = AnthropicFoodEx2Solver()
    return solver_runner


def get_answerer_runner(
    *,
    model: str | None = None,
    reasoning_effort: str | None = None,
) -> AnthropicFoodEx2Answerer | Any:
    resolved_model = resolve_answerer_model(model)

    def create_answerer() -> AnthropicFoodEx2Answerer | Any:
        if _uses_messages_client(resolved_model):
            kwargs: dict[str, Any] = {"model": resolved_model}
            if reasoning_effort is not None:
                kwargs["reasoning_effort"] = reasoning_effort
            return AnthropicFoodEx2Answerer(**kwargs)
        kwargs = {"model": resolved_model}
        if reasoning_effort is not None:
            kwargs["reasoning_effort"] = reasoning_effort
        return JsonFoodEx2Answerer(**kwargs)

    if model is not None or reasoning_effort is not None:
        return create_answerer()
    global answerer_runner
    if answerer_runner is None:
        answerer_runner = create_answerer()
    return answerer_runner


class CandidateHint(BaseModel):
    model_config = ConfigDict(extra="allow")

    code: str = Field(description="FoodEx2 code.")
    name: str = Field(description="FoodEx2 display name.")
    termType: str = Field(description="FoodEx2 term type such as r, d, c, s, g, f, or n. H is a detail level.")


class CandidateFacet(BaseModel):
    model_config = ConfigDict(extra="allow")

    facetType: str
    facetCode: str
    facetMeaning: str | None = None


class CandidateTrimmed(BaseModel):
    model_config = ConfigDict(extra="allow")

    code: str = Field(description="FoodEx2 code.")
    name: str = Field(description="FoodEx2 display name.")
    termType: str = Field(description="FoodEx2 term type such as r, d, c, s, g, f, or n. H is a detail level.")
    coverageText: str | None = Field(
        default=None,
        description="Optional candidate coverage text used for base-term and facet reasoning.",
    )
    implicitFacets: list[CandidateFacet] = Field(
        default_factory=list,
        description="Optional implicit facets already carried by the candidate term.",
    )

    @model_validator(mode="before")
    @classmethod
    def _upgrade_legacy_scope_note(cls, data: Any) -> Any:
        if isinstance(data, dict):
            normalized = dict(data)
            legacy = normalized.pop("scopeNote", None)
            if normalized.get("coverageText") is None and legacy is not None:
                normalized["coverageText"] = legacy
            return normalized
        return data


class SolveCandidate(BaseModel):
    model_config = ConfigDict(extra="allow")

    code: str = Field(description="FoodEx2 code.")
    name: str = Field(description="FoodEx2 display name.")
    termType: str = Field(description="FoodEx2 term type such as r, d, c, s, g, f, or n. H is a detail level.")
    coverageText: str | None = Field(
        default=None,
        description="Optional candidate coverage text from retrieval.",
    )
    implicitFacets: list[CandidateFacet] = Field(
        default_factory=list,
        description="Optional implicit facets already carried by the candidate term.",
    )
    monitoringFlags: dict[str, Any] = Field(
        default_factory=dict,
        description="Optional monitoring or regulatory flags from the search system.",
    )
    additionalMetadata: dict[str, Any] = Field(
        default_factory=dict,
        description="Optional extra candidate metadata preserved for the solver.",
    )

    @model_validator(mode="before")
    @classmethod
    def _upgrade_legacy_scope_note(cls, data: Any) -> Any:
        if isinstance(data, dict):
            normalized = dict(data)
            legacy = normalized.pop("scopeNote", None)
            if normalized.get("coverageText") is None and legacy is not None:
                normalized["coverageText"] = legacy
            return normalized
        return data


class CommonRequestFields(BaseModel):
    search_term: str
    deconstructed_query: dict[str, Any] = Field(default_factory=dict)
    context: dict[str, Any] = Field(default_factory=dict)
    max_pages: int | None = Field(default=None, ge=1)
    include_page_content: bool = True


class ContextPackRequest(CommonRequestFields):
    max_pages: int | None = Field(
        default=None,
        ge=4,
        description=(
            "Optional page budget. By default keep every selected page. If set, include RUNTIME_RULES.md and any "
            "deterministic skeleton backfills."
        ),
    )
    candidate_hints: list[CandidateHint] = Field(
        default_factory=list,
        description=(
            "Preferred candidate input for /wiki/context-pack. Keep this minimal: "
            "code, name, and termType only."
        ),
    )
    candidates: list[SolveCandidate] = Field(
        default_factory=list,
        description=(
            "Legacy compatibility input. If provided, the service will internally reduce it to "
            "candidate hints before page selection."
        ),
        deprecated=True,
    )
    selector_model: str | None = Field(
        default=None,
        description=(
            "Optional per-request selector override. Coverage evaluation uses this "
            "to keep the full retrieval path on a local LM Studio model."
        ),
    )
    selector_reasoning_effort: Literal["low", "medium", "high"] | None = None

    @model_validator(mode="before")
    @classmethod
    def _normalize_selector_overrides(cls, data: Any) -> Any:
        if isinstance(data, dict):
            normalized = dict(data)
            for field_name in ("selector_model", "selector_reasoning_effort"):
                value = normalized.get(field_name)
                if isinstance(value, str):
                    normalized[field_name] = value.strip() or None
            return normalized
        return data


class PolicyPackRequest(CommonRequestFields):
    candidates_trimmed: list[CandidateTrimmed] = Field(
        default_factory=list,
        description=(
            "Preferred candidate input for /wiki/policy-pack. Include only fields needed for "
            "reasoning: code, name, termType, optional coverageText, and optional implicitFacets."
        ),
    )
    candidates: list[SolveCandidate] = Field(
        default_factory=list,
        description=(
            "Legacy compatibility input. If provided, the service will internally reduce it to "
            "trimmed candidates before calling the LLM librarian."
        ),
        deprecated=True,
    )


class SolveRequest(CommonRequestFields):
    candidates: list[SolveCandidate] = Field(
        default_factory=list,
        description=(
            "Required full candidate universe for /wiki/solve. This endpoint keeps the richer "
            "candidate payload because it makes the final coding decision."
        ),
    )


class PageSummary(BaseModel):
    page_name: str
    title: str
    summary: str
    category: str | None = None
    source_tier: str | None = None
    sources: list[str] = Field(default_factory=list)
    related: list[str] = Field(default_factory=list)
    content: str | None = None


class WikiSearchResult(BaseModel):
    page_name: str
    title: str
    category: str
    source_tier: str | None = None
    summary: str
    score: int
    matches: list[str] = Field(default_factory=list)
    snippets: list[str] = Field(default_factory=list)


class WikiSearchResponse(BaseModel):
    query: str
    terms: list[str] = Field(default_factory=list)
    result_count: int
    results: list[WikiSearchResult] = Field(default_factory=list)
    knowledge_revision: str | None = None


class AskSelectionRequest(BaseModel):
    reporting_domain: str | None = Field(
        default=None, description="Optional explicit domain for selection and the answer."
    )
    collection_year: int | None = Field(
        default=None, gt=0, description="Applicable reporting collection, if known."
    )

    @model_validator(mode="after")
    def _apply_reporting_context(self):
        domain = (self.reporting_domain or "").strip().lower()
        stated = detect_reporting_domain(self.question)
        if domain and stated and domain != stated:
            raise ValueError("Conflicting reporting domains in question and request")
        self.question = question_with_reporting_domain(self.question, self.reporting_domain)
        if self.collection_year:
            self.question = f"Collection year: {self.collection_year}. {self.question}"
        return self

    question: str = Field(min_length=1, description="The user's FoodEx2 coding question.")
    max_pages: int | None = Field(default=None, ge=1)
    include_page_content: bool = True
    selector_model: str | None = Field(
        default=None,
        description=(
            "Optional per-request model override for wiki page selection. "
            "Use jev-* for TypeSafe, claude* for Anthropic, lmstudio:<model> for LM Studio, "
            "or gpt*/gemini* for JSON-only hosted overrides. If omitted, "
            "the service uses WIKI_CONTEXT_MODEL, then WIKI_LIBRARIAN_MODEL, then jev-1.13.0."
        ),
    )
    selector_reasoning_effort: Literal["low", "medium", "high"] | None = Field(
        default=None,
        description=(
            "Optional reasoning effort for LM Studio/OpenAI-compatible selector calls. "
            "Ignored by providers that do not support it."
        ),
    )

    @model_validator(mode="before")
    @classmethod
    def _normalize_selector_overrides(cls, data: Any) -> Any:
        if isinstance(data, dict):
            normalized = dict(data)
            for field_name in ("selector_model", "selector_reasoning_effort"):
                value = normalized.get(field_name)
                if isinstance(value, str):
                    normalized[field_name] = value.strip() or None
            return normalized
        return data


class AskRequest(AskSelectionRequest):
    use_graph_expansion: bool = Field(
        default=False,
        description=(
            "If true, use any slots remaining inside max_pages for question-ranked, "
            "summary-only context from curated related pages. Disabled by default."
        ),
    )
    answerer_model: str | None = Field(
        default=None,
        description=(
            "Optional per-request model override for the synthesized answer. "
            "Use claude* for Anthropic, lmstudio:<model> for LM Studio, "
            "or gpt*/gemini* for JSON-only hosted overrides. If omitted, the "
            "service uses WIKI_ANSWERER_MODEL; the built-in default is claude-sonnet-5-5."
        ),
    )
    answerer_reasoning_effort: Literal["low", "medium", "high"] | None = Field(
        default=None,
        description=(
            "Optional reasoning effort for supported Anthropic, OpenAI and LM Studio answerer calls. "
            "Ignored by providers that do not support it."
        ),
    )

    @model_validator(mode="before")
    @classmethod
    def _normalize_answerer_overrides(cls, data: Any) -> Any:
        if isinstance(data, dict):
            normalized = dict(data)
            for field_name in ("answerer_model", "answerer_reasoning_effort"):
                value = normalized.get(field_name)
                if isinstance(value, str):
                    normalized[field_name] = value.strip() or None
            return normalized
        return data


class AskRagRequest(BaseModel):
    question: str = Field(min_length=1, description="The user's FoodEx2 coding question.")
    retrieval_mode: Literal["wiki", "source"] = Field(
        default="wiki",
        description=(
            "Which Qdrant corpus should provide the answer context: `wiki` for curated "
            "markdown chunks or `source` for raw source-document chunks."
        ),
    )
    limit: int = Field(default=7, ge=1, description="Number of nearest results requested from Qdrant.")
    retrieval_strategy: Literal["legacy_topk", "diverse_pages"] | None = Field(
        default=None,
        description=(
            "Optional wiki-mode retrieval strategy. `legacy_topk` returns the "
            "nearest chunks; `diverse_pages` oversamples candidates and keeps "
            "the highest-ranked chunk from each unique page. If omitted, "
            "WIKI_RAG_RETRIEVAL_STRATEGY or `legacy_topk` is used."
        ),
    )
    include_page_content: bool = False
    apply_selection_skeleton: bool = Field(
        default=True,
        description=(
            "Wiki mode only. Apply the selection-policy skeleton to retrieved "
            "pages: put RUNTIME_RULES.md first, backfill any missing base-term, "
            "facet or validation role default, and drop overlays owned by other "
            "domains when a reporting domain is named. `limit` controls retrieval. "
            "Required pages are added without displacing retrieved evidence."
        ),
    )
    hydrate_domain_overlay: bool = Field(
        default=True,
        description=(
            "Wiki mode with the skeleton only. When a reporting domain is named "
            "and retrieval returns a chunk of that domain's primary overlay page, "
            "send the whole page. This can increase token use. "
            "Set false to keep retrieved chunks only."
        ),
    )
    reporting_domain: str | None = Field(
        default=None,
        description=(
            "Optional reporting domain (for example `contaminants`). If omitted, "
            "a `Reporting domain: <name>` phrase in the question is used. A value "
            "that conflicts with the question's phrase is rejected with 422."
        ),
    )
    answerer_model: str | None = Field(
        default=None,
        description=(
            "Optional per-request model override for the synthesized answer. "
            "If omitted, the service uses WIKI_ANSWERER_MODEL; the built-in "
            "default is claude-sonnet-5-5."
        ),
    )
    collection: str | None = Field(
        default=None,
        description=(
            "Optional Qdrant collection override. If omitted, `wiki` uses "
            "WIKI_QDRANT_COLLECTION and `source` uses SOURCE_QDRANT_COLLECTION."
        ),
    )
    qdrant_url: str | None = Field(
        default=None,
        description="Optional Qdrant URL override. If omitted, QDRANT_URL or localhost is used.",
    )
    embedding_model: str | None = Field(
        default=None,
        description="Optional embedding model override. Defaults to WIKI_EMBED_MODEL/SOURCE_EMBED_MODEL.",
    )
    embedding_dimension: int | None = Field(
        default=None,
        ge=1,
        description="Optional embedding output dimension override.",
    )
    timeout_seconds: float = Field(default=180.0, gt=0, allow_inf_nan=False)

    @model_validator(mode="before")
    @classmethod
    def _normalize_optional_strings(cls, data: Any) -> Any:
        if isinstance(data, dict):
            normalized = dict(data)
            for field_name in (
                "answerer_model",
                "collection",
                "qdrant_url",
                "embedding_model",
            ):
                value = normalized.get(field_name)
                if isinstance(value, str):
                    normalized[field_name] = value.strip() or None
            return normalized
        return data


class WikiRagStatusResponse(BaseModel):
    model_config = ConfigDict(extra="allow")

    ok: bool
    collection: str
    qdrant_url: str
    embedding_provider: str
    embedding_model: str
    embedding_dimension: int
    chunking: dict[str, Any]
    expected: dict[str, Any]
    indexed: dict[str, Any]
    drift: dict[str, Any]
    errors: list[str] = Field(default_factory=list)


class AskResponse(BaseModel):
    answer: str
    citations: list[str] = Field(default_factory=list)
    pages_used: list[str] = Field(default_factory=list)
    pages: list[PageSummary] = Field(default_factory=list)
    trace: dict[str, Any]
    knowledge_revision: str | None = None


class AskSelectionResponse(BaseModel):
    pages_used: list[str] = Field(default_factory=list)
    pages: list[PageSummary] = Field(default_factory=list)
    trace: dict[str, Any]


class GraphEdge(BaseModel):
    source: str
    target: str
    type: str
    section: str | None = None
    label: str | None = None


class GraphNode(BaseModel):
    page_name: str
    title: str
    summary: str
    incoming_count: int
    outgoing_count: int


class GraphHub(BaseModel):
    page_name: str
    title: str
    incoming_count: int
    outgoing_count: int
    total_links: int


class GraphSummary(BaseModel):
    page_count: int
    edge_count: int
    orphan_pages: list[str] = Field(default_factory=list)
    hub_pages: list[GraphHub] = Field(default_factory=list)


class WikiGraphResponse(BaseModel):
    nodes: list[GraphNode] = Field(default_factory=list)
    edges: list[GraphEdge] = Field(default_factory=list)
    summary: GraphSummary


class CompactGraphNode(BaseModel):
    id: str
    label: str
    category: str
    incoming_count: int
    outgoing_count: int
    total_links: int


class CompactGraphEdge(BaseModel):
    source: str
    target: str
    type: str


class CompactWikiGraphResponse(BaseModel):
    nodes: list[CompactGraphNode] = Field(default_factory=list)
    edges: list[CompactGraphEdge] = Field(default_factory=list)
    summary: GraphSummary


class BacklinkEntry(BaseModel):
    source: str
    source_title: str
    type: str
    section: str | None = None
    label: str | None = None


class BacklinksResponse(BaseModel):
    page_name: str
    title: str
    summary: str
    backlinks: list[BacklinkEntry] = Field(default_factory=list)
    backlink_count: int


class QueryClassification(BaseModel):
    food_type: str
    domain: str
    signals: list[str] = Field(default_factory=list)
    candidate_term_types: list[str] = Field(default_factory=list)


class CandidateFocus(BaseModel):
    promising_codes: list[str] = Field(default_factory=list)
    rejected_patterns: list[str] = Field(default_factory=list)


class PolicyPackBody(BaseModel):
    base_term_rules: list[str] = Field(default_factory=list)
    facet_rules: list[str] = Field(default_factory=list)
    validation_rules: list[str] = Field(default_factory=list)
    domain_rules: list[str] = Field(default_factory=list)
    construction_rules: list[str] = Field(default_factory=list)
    open_questions: list[str] = Field(default_factory=list)
    wiki_gaps: list[str] = Field(default_factory=list)


class ConstitutionRule(BaseModel):
    provenance: str
    id: str
    text: str
    priority: int
    derived_from: list[str] = Field(default_factory=list)


class DecisionProcedureStep(BaseModel):
    provenance: str
    step: int
    name: str
    instruction: str
    derived_from: list[str] = Field(default_factory=list)


class BindingRule(BaseModel):
    provenance: str
    id: str
    when: str
    must: str | None = None
    must_not: str | None = None
    may: str | None = None
    should: str | None = None
    derived_from: list[str] = Field(default_factory=list)


class TieBreakRule(BaseModel):
    provenance: str
    id: str
    when: str
    prefer: str
    derived_from: list[str] = Field(default_factory=list)


class AntiPattern(BaseModel):
    provenance: str
    id: str
    pattern: str
    reject: bool = True
    derived_from: list[str] = Field(default_factory=list)


class PolicyContract(BaseModel):
    policy_version: str
    constitution: list[ConstitutionRule] = Field(default_factory=list)
    decision_procedure: list[DecisionProcedureStep] = Field(default_factory=list)
    binding_rules: list[BindingRule] = Field(default_factory=list)
    tie_break_rules: list[TieBreakRule] = Field(default_factory=list)
    anti_patterns: list[AntiPattern] = Field(default_factory=list)


class PolicyPackResponse(BaseModel):
    guiding_principles: list[str]
    policy_contract: PolicyContract
    pages_used: list[str]
    pages: list[PageSummary]
    query_classification: QueryClassification
    candidate_focus: CandidateFocus
    policy_pack: PolicyPackBody
    trace: dict[str, Any]


class ContextPackResponse(BaseModel):
    guiding_principles: list[str]
    policy_contract: PolicyContract
    pages_used: list[str]
    pages: list[PageSummary]
    trace: dict[str, Any]
    knowledge_revision: str | None = None


class FacetSelection(BaseModel):
    facetType: str
    facetCode: str
    facetMeaning: str


class ValidationCheck(BaseModel):
    passes: bool
    rulesConsulted: list[str] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)


class AlternativeCode(BaseModel):
    code: str
    name: str
    reason: str


class SolveResultBody(BaseModel):
    selectedCode: str
    selectedName: str
    selectedTermType: str
    constructedCode: str
    reasoning: str
    implicitFacets: list[FacetSelection] = Field(default_factory=list)
    suggestedExplicitFacets: list[FacetSelection] = Field(default_factory=list)
    validationCheck: ValidationCheck
    alternativeCodes: list[AlternativeCode] = Field(default_factory=list)
    confidence: int = Field(ge=1, le=5)
    regulatoryNotes: str = ""


class SolveResponse(BaseModel):
    guiding_principles: list[str]
    policy_contract: PolicyContract
    pages_used: list[str]
    pages: list[PageSummary]
    query_classification: QueryClassification
    candidate_focus: CandidateFocus
    policy_pack: PolicyPackBody
    solution: SolveResultBody
    trace: dict[str, Any]


def _plain_models(items: list[BaseModel | dict[str, Any]]) -> list[dict[str, Any]]:
    plain: list[dict[str, Any]] = []
    for item in items:
        if isinstance(item, BaseModel):
            plain.append(item.model_dump(exclude_none=True))
        else:
            plain.append(dict(item))
    return plain


def _to_candidate_hints(items: list[BaseModel | dict[str, Any]]) -> list[dict[str, Any]]:
    hints: list[dict[str, Any]] = []
    for item in _plain_models(items):
        hints.append(
            {
                "code": item.get("code", ""),
                "name": item.get("name", ""),
                "termType": item.get("termType", ""),
            }
        )
    return hints


def _to_candidates_trimmed(items: list[BaseModel | dict[str, Any]]) -> list[dict[str, Any]]:
    trimmed: list[dict[str, Any]] = []
    for item in _plain_models(items):
        candidate: dict[str, Any] = {
            "code": item.get("code", ""),
            "name": item.get("name", ""),
            "termType": item.get("termType", ""),
        }
        coverage_text = item.get("coverageText") or item.get("scopeNote")
        if coverage_text:
            candidate["coverageText"] = coverage_text
        implicit_facets = item.get("implicitFacets") or []
        if implicit_facets:
            candidate["implicitFacets"] = implicit_facets
        trimmed.append(candidate)
    return trimmed


def _normalize_confidence(value: Any) -> int:
    if isinstance(value, str):
        try:
            value = float(value)
        except ValueError:
            return 1
    if isinstance(value, bool):
        return 1
    if isinstance(value, (int, float)):
        numeric = float(value)
        if 0.0 <= numeric <= 1.0:
            return max(1, min(5, round(1 + numeric * 4)))
        return max(1, min(5, round(numeric)))
    return 1


def _normalize_solver_data(data: dict[str, Any]) -> dict[str, Any]:
    normalized = dict(data)
    normalized["confidence"] = _normalize_confidence(normalized.get("confidence"))
    return normalized


def _parse_search_terms(query: str) -> list[str]:
    terms: list[str] = []
    seen: set[str] = set()
    for match in _SEARCH_TOKEN_RE.finditer(query):
        raw_term = match.group(1) or match.group(2) or ""
        term = raw_term.strip(_SEARCH_TOKEN_TRIM)
        if not term:
            continue
        key = term.casefold()
        if key in seen:
            continue
        seen.add(key)
        terms.append(term)
    return terms


def _search_snippet(text: str, term: str, *, width: int = 180) -> str | None:
    folded_text = text.casefold()
    folded_term = term.casefold()
    index = folded_text.find(folded_term)
    if index < 0:
        return None

    start = max(0, index - width // 2)
    end = min(len(text), index + len(term) + width // 2)
    snippet = re.sub(r"\s+", " ", text[start:end]).strip()
    if start > 0:
        snippet = "..." + snippet
    if end < len(text):
        snippet += "..."
    return snippet


def _search_score(page: WikiPage, terms: list[str]) -> tuple[int, list[str], list[str]]:
    title = page.title
    summary = page.summary
    body = store.clean_content_for_model(page)
    title_folded = title.casefold()
    summary_folded = summary.casefold()
    body_folded = body.casefold()
    full_folded = f"{title}\n{summary}\n{body}".casefold()

    score = 0
    matches: list[str] = []
    snippets: list[str] = []
    for term in terms:
        folded = term.casefold()
        if folded not in full_folded:
            continue
        matches.append(term)
        score += 10
        if folded in title_folded:
            score += 40
        if folded in summary_folded:
            score += 20
        score += min(body_folded.count(folded), 10)
        for source in (summary, body):
            snippet = _search_snippet(source, term)
            if snippet and snippet not in snippets:
                snippets.append(snippet)
                break

    if matches and len(matches) == len(terms):
        score += 60
    return score, matches, snippets


def _search_wiki(query: str, *, limit: int | None) -> WikiSearchResponse:
    normalized_query = query.strip()
    terms = _parse_search_terms(normalized_query)
    if not terms:
        return WikiSearchResponse(
            query=normalized_query, terms=[], result_count=0, results=[],
            knowledge_revision=store.knowledge_revision(),
        )

    results: list[WikiSearchResult] = []
    for page_name in sorted(store.allowed_page_names()):
        page = store.read_page(page_name)
        score, matches, snippets = _search_score(page, terms)
        if not matches:
            continue
        results.append(
            WikiSearchResult(
                page_name=page.name,
                title=page.title,
                category=store.page_category(page.name),
                source_tier=page.source_tier,
                summary=page.summary,
                score=score,
                matches=matches,
                snippets=snippets,
            )
        )

    full_matches = [item for item in results if len(item.matches) == len(terms)]
    if full_matches:
        results = full_matches

    results.sort(key=lambda item: (-len(item.matches), -item.score, item.page_name.casefold()))
    return WikiSearchResponse(
        query=normalized_query,
        terms=terms,
        result_count=len(results),
        results=results[:limit],
        knowledge_revision=store.knowledge_revision(),
    )


POLICY_PAGE_NAME = "policy-contract.md"
RUNTIME_RULES_PAGE_NAME = "RUNTIME_RULES.md"


def _ensure_front_page(
    front_page_name: str,
    pages_used: list[str],
    pages: list["PageSummary"],
    *,
    include_content: bool,
    content_for_page: Callable[[WikiPage], str | None] | None = None,
) -> tuple[list[str], list["PageSummary"]]:
    """Ensure a given page is always included first in pages_used and pages."""
    if content_for_page is None:
        content_for_page = store.clean_content_for_model
    pages_used = [front_page_name, *[name for name in pages_used if name != front_page_name]]

    pages_by_name = {page.page_name: page for page in pages}
    if front_page_name not in pages_by_name:
        page = store.read_page(front_page_name)
        pages_by_name[front_page_name] = PageSummary(
            page_name=page.name,
            title=page.title,
            summary=page.summary,
            category=store.page_category(page.name),
            source_tier=page.source_tier,
            sources=page.sources,
            related=page.related,
            content=content_for_page(page) if include_content else None,
        )

    ordered_pages: list[PageSummary] = [pages_by_name[front_page_name]]
    ordered_pages.extend(page for page in pages if page.page_name != front_page_name)
    return pages_used, ordered_pages


def _expand_related_summaries(
    selected_page_names: list[str],
    *,
    query: str,
    max_neighbors: int | None,
) -> list[dict[str, Any]]:
    """Return question-ranked related summaries within an explicit slot budget."""
    if max_neighbors is not None and max_neighbors <= 0:
        return []

    already_selected = set(selected_page_names)
    allowed = store.allowed_page_names()
    candidates: list[str] = []
    seen_candidates: set[str] = set()

    for page_name in selected_page_names:
        try:
            page = store.read_page(page_name)
        except FileNotFoundError:
            continue
        for ref in page.related:
            match = _WIKI_LINK_RE.search(ref)
            if not match:
                continue
            target = f"{match.group(1)}.md"
            if target in already_selected or target in seen_candidates or target not in allowed:
                continue
            seen_candidates.add(target)
            candidates.append(target)

    terms = _parse_search_terms(query)
    ranked_candidates: list[tuple[int, int, int, WikiPage]] = []
    for position, candidate in enumerate(candidates):
        try:
            neighbor = store.read_page(candidate)
        except FileNotFoundError:
            continue
        if store.page_category(neighbor.name) not in {
            "runtime",
            "guidance",
            "validation",
        }:
            continue
        score, matches, _ = _search_score(neighbor, terms)
        if terms and not matches:
            continue
        ranked_candidates.append((-len(matches), -score, position, neighbor))
    ranked_candidates.sort(key=lambda item: item[:3])

    blocks: list[dict[str, Any]] = []
    for _, _, _, neighbor in ranked_candidates:
        if max_neighbors is not None and len(blocks) >= max_neighbors:
            break
        summary_text = neighbor.summary or "(no summary available; see full page for details)"
        content = (
            "[RELATED CONTEXT - summary-only neighbor page.]\n"
            f"Title: {neighbor.title}\n"
            f"{summary_text}"
        )
        blocks.append({"page_name": neighbor.name, "content": content, "expansion": True})
    return blocks


def _normalize_ask_citations(raw_citations: list[Any], allowed_pages: set[str]) -> list[str]:
    citations: list[str] = []
    for raw_citation in raw_citations:
        if not isinstance(raw_citation, str):
            continue
        citation = raw_citation.strip()
        if not citation:
            continue
        if not citation.endswith(".md"):
            citation = f"{citation}.md"
        citation = store.normalize_page_name(citation)
        if citation in allowed_pages:
            citations.append(citation)
    return list(dict.fromkeys(citations))


def _normalize_direct_citations(raw_citations: list[Any], allowed_pages: set[str]) -> list[str]:
    citations: list[str] = []
    for raw_citation in raw_citations:
        if not isinstance(raw_citation, str):
            continue
        citation = raw_citation.strip()
        if not citation:
            continue
        if citation in allowed_pages:
            citations.append(citation)
            continue
        for allowed_page in allowed_pages:
            if citation in allowed_page or allowed_page in citation:
                citations.append(allowed_page)
                break
    return list(dict.fromkeys(citations))


def _effective_context_candidates(request: ContextPackRequest) -> tuple[list[dict[str, Any]], str]:
    if request.candidate_hints:
        return _plain_models(request.candidate_hints), "candidate_hints"
    legacy_candidates = request.__dict__.get("candidates", [])
    if legacy_candidates:
        return _to_candidate_hints(legacy_candidates), "candidates->candidate_hints"
    return [], "none"


def _effective_policy_candidates(request: PolicyPackRequest) -> tuple[list[dict[str, Any]], str]:
    if request.candidates_trimmed:
        return _plain_models(request.candidates_trimmed), "candidates_trimmed"
    legacy_candidates = request.__dict__.get("candidates", [])
    if legacy_candidates:
        return _to_candidates_trimmed(legacy_candidates), "candidates->candidates_trimmed"
    return [], "none"


app = FastAPI(
    title="FoodEx2 Wiki API",
    version="0.2.0",
    description="Wiki-owned retrieval API for FoodEx2 guidance and validation knowledge.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


STATIC_DIR = Path(__file__).resolve().parent / "static"


@app.get("/wiki/view", include_in_schema=False)
def wiki_viewer():
    return FileResponse(
        STATIC_DIR / "viewer.html",
        media_type="text/html",
        headers={"Cache-Control": "no-store, max-age=0"},
    )


@app.get("/wiki/graph-view", include_in_schema=False)
def wiki_graph_viewer():
    return FileResponse(STATIC_DIR / "graph.html", media_type="text/html")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/wiki/index")
def get_index() -> dict[str, Any]:
    index = store.read_page("index.md")
    return {
        "page_name": index.name,
        "title": index.title,
        "summary": index.summary,
        "content": index.content,
    }


@app.get("/wiki/rules", summary="Search the current Markdown rule register without a model call")
def get_rules(
    q: str = "", source: str = "", family: str = "", scope: str = "",
    kind: str = "", status: str = "", collection: str = "", severity: str = "",
    review: str = "", topic: str = "", id: str = "",
) -> dict:
    try:
        definitions, rows = rules.read_register(store.root)
    except (ValueError, OSError) as exc:
        raise HTTPException(status_code=503, detail=f"Rule register unavailable: {exc}") from exc
    selected = list(rules.select(
        rows, q=q, source=source, family=family, scope=scope, kind=kind,
        status=status, collection=collection, severity=severity, review=review, topic=topic, id=id,
    ))
    used = {e["source"] for row in selected for e in row["evidence"]}
    return {
        "knowledge_revision": store.knowledge_revision(),
        "sources": {k: v for k, v in definitions.items() if k in used},
        "count": len(selected),
        "rules": selected,
    }


@app.get("/wiki/pages")
def list_pages() -> dict[str, Any]:
    pages = [
        {
            "page_name": page.name,
            "title": page.title,
            "summary": page.summary,
            "category": store.page_category(page.name),
            "source_tier": page.source_tier,
            "sources": page.sources,
            "related": page.related,
        }
        for page in store.catalog()
    ]
    return {"pages": pages, "count": len(pages)}


@app.get(
    "/wiki/search",
    response_model=WikiSearchResponse,
    summary="Find text in served wiki pages",
    description=(
        "Deterministic case-insensitive text search over served wiki pages. "
        "Use quotes for exact phrases; no LLM is used."
    ),
)
def search_wiki(
    q: str = Query(min_length=1, description="Text or quoted phrase to find."),
    limit: int | None = Query(default=None, ge=1),
) -> WikiSearchResponse:
    return _search_wiki(q, limit=limit)


@app.get(
    "/wiki/rag/status",
    response_model=WikiRagStatusResponse,
    summary="Return deterministic drift status for the curated wiki Qdrant index",
    description=(
        "Compares the current markdown-derived wiki chunks with the configured Qdrant "
        "wiki collection. No LLM is used. The markdown wiki remains the source of truth; "
        "Qdrant is treated as a rebuildable derived index."
    ),
)
def get_rag_status(
    collection: str | None = Query(default=None, description="Optional Qdrant collection override."),
    qdrant_url: str | None = Query(default=None, description="Optional Qdrant URL override."),
    embedding_model: str | None = Query(default=None, description="Expected embedding model."),
    embedding_dimension: int | None = Query(default=None, ge=1, description="Expected embedding dimension."),
    categories: str = Query(
        default=DEFAULT_WIKI_CATEGORIES,
        description="Comma-separated page categories that belong in the wiki RAG index.",
    ),
    max_chars: int = Query(
        default=DEFAULT_WIKI_CHUNK_MAX_CHARS,
        ge=200,
        description="Chunk max length used by the markdown indexer.",
    ),
    timeout_seconds: float = Query(default=30.0, gt=0, allow_inf_nan=False),
) -> WikiRagStatusResponse:
    return WikiRagStatusResponse(
        **get_wiki_rag_status(
            root=REPO_ROOT,
            collection=collection,
            qdrant_url=qdrant_url,
            embedding_model=embedding_model,
            embedding_dimension=embedding_dimension,
            categories=categories,
            max_chars=max_chars,
            timeout=timeout_seconds,
        )
    )


@app.get("/wiki/pages/{page_name}")
def get_page(
    page_name: str, include_content: bool = Query(default=True), show_rules: bool = False,
) -> dict[str, Any]:
    try:
        page = store.read_page(page_name)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    return {
        "page_name": page.name,
        "title": page.title,
        "summary": page.summary,
        "source_tier": page.source_tier,
        "sources": page.sources,
        "related": page.related,
        "content": (
            store.clean_content_for_model(page) if show_rules else page.content
        ) if include_content else None,
        "knowledge_revision": store.knowledge_revision(),
    }


def _run_ask_page_selection(
    request: AskSelectionRequest,
) -> tuple[Any, PageSelectionResult, list[WikiPage], list[dict[str, Any]], int, int]:
    selector_start = time.perf_counter()
    selector = get_selector_runner(
        model=request.selector_model,
        max_pages=request.max_pages,
        reasoning_effort=request.selector_reasoning_effort,
        scope="ask",
    )
    if request.max_pages != selector.max_pages:
        # Page budgets belong to a request, not the shared cached selector.
        selector = copy(selector)
        selector.max_pages = request.max_pages
    selector_payload = {
        "search_term": request.question,
        "deconstructed_query": {"question": request.question},
        "candidates": [],
        "context": {"endpoint": "wiki.ask"},
    }
    try:
        selection_result = selector.run(selector_payload)
    except (RuntimeError, ValueError) as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    selected_page_names = [
        page_name
        for page_name in dict.fromkeys(selection_result.pages_used)
        if page_name != "index.md"
    ][: request.max_pages]
    if selected_page_names != selection_result.pages_used:
        selection_result = PageSelectionResult(
            pages_used=selected_page_names,
            tool_trace=selection_result.tool_trace,
            token_summary=selection_result.token_summary,
            timing_summary=selection_result.timing_summary,
        )
    selector_total_ms = int((time.perf_counter() - selector_start) * 1000)

    page_read_start = time.perf_counter()
    selected_pages_raw = [store.read_page(page_name) for page_name in selection_result.pages_used]
    selected_page_contents = [
        {
            "page_name": page.name,
            "content": store.clean_content_for_model(page),
        }
        for page in selected_pages_raw
    ]
    page_read_ms = int((time.perf_counter() - page_read_start) * 1000)
    return (
        selector,
        selection_result,
        selected_pages_raw,
        selected_page_contents,
        selector_total_ms,
        page_read_ms,
    )


def _ask_page_summaries(
    selected_pages: list[WikiPage], *, include_content: bool
) -> list[PageSummary]:
    return [
        PageSummary(
            page_name=page.name,
            title=page.title,
            summary=page.summary,
            category=store.page_category(page.name),
            source_tier=page.source_tier,
            sources=page.sources,
            related=page.related,
            content=store.clean_content_for_model(page) if include_content else None,
        )
        for page in selected_pages
    ]


@app.post(
    "/wiki/ask/select-pages",
    response_model=AskSelectionResponse,
    summary="Select pages for a FoodEx2 guidance question without answering it",
    description=(
        "Run only the /wiki/ask page selector with the ask catalog scope. This endpoint is "
        "intended for selector evaluation and diagnostics; it never invokes the answerer "
        "or graph expansion."
    ),
)
def select_ask_pages(request: AskSelectionRequest) -> AskSelectionResponse:
    request_started = time.perf_counter()
    logger.info(
        "ask_selection_request %s",
        json.dumps(
            {
                "question": request.question,
                "max_pages": request.max_pages,
                "selector_model": request.selector_model,
                "selector_reasoning_effort": request.selector_reasoning_effort,
            },
            ensure_ascii=False,
        ),
    )
    (
        selector,
        selection_result,
        selected_pages_raw,
        _,
        selector_total_ms,
        page_read_ms,
    ) = _run_ask_page_selection(request)
    request_wall_time_ms = int((time.perf_counter() - request_started) * 1000)
    response = AskSelectionResponse(
        pages_used=selection_result.pages_used,
        pages=_ask_page_summaries(
            selected_pages_raw,
            include_content=request.include_page_content,
        ),
        trace={
            "index_used": True,
            "max_pages": request.max_pages,
            "selection_method": "service-owned llm page selector",
            "retrieval": {
                "model": selector.model,
                "reasoning_effort": request.selector_reasoning_effort,
                "tool_trace": selection_result.tool_trace,
                "token_summary": selection_result.token_summary,
                "timing_summary": selection_result.timing_summary,
            },
            "total": {
                "request_wall_time_ms": request_wall_time_ms,
                "total_llm_calls": int(selection_result.token_summary["calls"]),
                "total_tracked_tokens": int(
                    selection_result.token_summary["total_tracked_tokens"]
                ),
            },
            "phase_timings_ms": {
                "selector_total": selector_total_ms,
                "page_read": page_read_ms,
            },
        },
    )
    logger.info(
        "ask_selection_response %s",
        json.dumps(
            {
                "question": request.question,
                "pages_used": response.pages_used,
                "total_trace": response.trace["total"],
            },
            ensure_ascii=False,
        ),
    )
    return response


@app.post(
    "/wiki/ask",
    response_model=AskResponse,
    summary="Ask a FoodEx2 guidance question",
    description=(
        "Send a natural language FoodEx2 coding question. The service selects relevant wiki "
        "pages, answers from those pages, and returns citations plus a trace."
    ),
)
def ask_question(request: AskRequest) -> AskResponse:
    request_started = time.perf_counter()
    logger.info(
        "ask_request %s",
        json.dumps(
            {
                "question": request.question,
                "max_pages": request.max_pages,
                "use_graph_expansion": request.use_graph_expansion,
                "selector_model": request.selector_model,
                "answerer_model": request.answerer_model,
                "selector_reasoning_effort": request.selector_reasoning_effort,
                "answerer_reasoning_effort": request.answerer_reasoning_effort,
            },
            ensure_ascii=False,
        ),
    )

    (
        selector,
        selection_result,
        selected_pages_raw,
        selected_page_contents,
        selector_total_ms,
        page_read_ms,
    ) = _run_ask_page_selection(request)

    graph_expansion_start = time.perf_counter()
    expansion_blocks: list[dict[str, Any]] = []
    selected_page_count = len(dict.fromkeys(selection_result.pages_used))
    remaining_page_slots = (
        max(request.max_pages - selected_page_count, 0)
        if request.max_pages is not None else None
    )
    if request.use_graph_expansion and remaining_page_slots != 0:
        expansion_blocks = _expand_related_summaries(
            selection_result.pages_used,
            query=request.question,
            max_neighbors=remaining_page_slots,
        )
    graph_expansion_ms = int((time.perf_counter() - graph_expansion_start) * 1000)

    expanded_page_names = [block["page_name"] for block in expansion_blocks]
    pages_used = list(
        dict.fromkeys([*selection_result.pages_used, *expanded_page_names])
    )[: request.max_pages]
    expanded_page_names = [
        page_name for page_name in expanded_page_names if page_name in pages_used
    ]
    expansion_blocks = [
        block for block in expansion_blocks if block["page_name"] in expanded_page_names
    ]
    answerer_input_pages = selected_page_contents + expansion_blocks

    expansion_content_by_page = {block["page_name"]: block["content"] for block in expansion_blocks}
    pages = _ask_page_summaries(
        selected_pages_raw,
        include_content=request.include_page_content,
    )
    for page_name in expanded_page_names:
        try:
            page = store.read_page(page_name)
        except FileNotFoundError:
            continue
        pages.append(
            PageSummary(
                page_name=page.name,
                title=page.title,
                summary=page.summary,
                category=store.page_category(page.name),
                source_tier=page.source_tier,
                sources=page.sources,
                related=page.related,
                content=expansion_content_by_page.get(page.name)
                if request.include_page_content
                else None,
            )
        )

    answerer = get_answerer_runner(
        model=request.answerer_model,
        reasoning_effort=request.answerer_reasoning_effort,
    )
    answerer_start = time.perf_counter()
    try:
        answer_result = answerer.run(question=request.question, pages=answerer_input_pages)
    except (RuntimeError, ValueError) as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    answerer_total_ms = int((time.perf_counter() - answerer_start) * 1000)

    request_wall_time_ms = int((time.perf_counter() - request_started) * 1000)
    response = AskResponse(
        answer=answer_result.answer,
        knowledge_revision=store.knowledge_revision(),
        citations=_normalize_ask_citations(answer_result.citations, set(pages_used)),
        pages_used=pages_used,
        pages=pages,
        trace={
            "index_used": True,
            "max_pages": request.max_pages,
            "selection_method": "service-owned llm page selector + answerer",
            "retrieval": {
                "model": selector.model,
                "reasoning_effort": request.selector_reasoning_effort,
                "tool_trace": selection_result.tool_trace,
                "token_summary": selection_result.token_summary,
                "timing_summary": selection_result.timing_summary,
            },
            "graph_expansion": {
                "enabled": request.use_graph_expansion,
                "ranking": "question lexical relevance",
                "remaining_slots": remaining_page_slots,
                "neighbors_added": expanded_page_names,
                "neighbors_count": len(expansion_blocks),
            },
            "answerer": {
                "model": answerer.model,
                "reasoning_effort": request.answerer_reasoning_effort,
                "token_summary": answer_result.token_summary,
                "timing_summary": answer_result.timing_summary,
            },
            "total": {
                "request_wall_time_ms": request_wall_time_ms,
                "total_llm_calls": (
                    int(selection_result.token_summary["calls"])
                    + int(answer_result.token_summary["calls"])
                ),
                "total_tracked_tokens": (
                    int(selection_result.token_summary["total_tracked_tokens"])
                    + int(answer_result.token_summary["total_tracked_tokens"])
                ),
            },
            "phase_timings_ms": {
                "selector_total": selector_total_ms,
                "page_read": page_read_ms,
                "graph_expansion": graph_expansion_ms,
                "answerer_total": answerer_total_ms,
            },
        },
    )
    logger.info(
        "ask_response %s",
        json.dumps(
            {
                "question": request.question,
                "answer_length": len(response.answer),
                "citations": response.citations,
                "pages_used": response.pages_used,
                "total_trace": response.trace["total"],
            },
            ensure_ascii=False,
        ),
    )
    return response


@app.post(
    "/wiki/ask-rag",
    response_model=AskResponse,
    summary="Ask a FoodEx2 guidance question with Qdrant retrieval",
    description=(
        "Send a natural language FoodEx2 coding question and retrieve answer context from "
        "a Qdrant collection. Use `retrieval_mode=wiki` for curated markdown chunks or "
        "`retrieval_mode=source` for raw source-document chunks. This endpoint preserves "
        "`/wiki/ask` as the service-owned page-selector path and gives DMT a separate "
        "A/B surface for vector retrieval."
    ),
)
def ask_question_rag(request: AskRagRequest) -> AskResponse:
    request_started = time.perf_counter()
    logger.info(
        "ask_rag_request %s",
        json.dumps(
            {
                "question": request.question,
                "retrieval_mode": request.retrieval_mode,
                "limit": request.limit,
                "answerer_model": request.answerer_model,
                "collection": request.collection,
            },
            ensure_ascii=False,
        ),
    )

    question_domain = detect_reporting_domain(request.question)
    if (
        request.reporting_domain
        and question_domain
        and request.reporting_domain.strip().lower() != question_domain
    ):
        # One resolved domain must drive both overlay filtering and the answer.
        raise HTTPException(
            status_code=422,
            detail=(
                f"reporting_domain {request.reporting_domain!r} conflicts with "
                f"'Reporting domain: {question_domain}' in the question"
            ),
        )

    retrieval_start = time.perf_counter()
    try:
        context = retrieve_qdrant_ask_context(
            question=request.question,
            retrieval_mode=request.retrieval_mode,
            collection=request.collection,
            limit=request.limit,
            qdrant_url=request.qdrant_url,
            embedding_model=request.embedding_model,
            embedding_dimension=request.embedding_dimension,
            retrieval_strategy=request.retrieval_strategy,
            timeout=request.timeout_seconds,
        )
    except QdrantAskError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    skeleton_trace: dict[str, Any] | None = None
    if request.retrieval_mode == "wiki" and request.apply_selection_skeleton:
        try:
            selection_policy = load_selection_policy(store)
        except ValueError as exc:
            raise HTTPException(status_code=500, detail=str(exc)) from exc
        context, skeleton_trace = apply_rag_skeleton(
            question=request.question,
            context=context,
            limit=request.limit,
            store=store,
            policy=selection_policy,
            reporting_domain=request.reporting_domain,
            hydrate_domain_overlay=request.hydrate_domain_overlay,
        )
        for backfill in skeleton_trace["backfilled"]:
            logger.info(
                "selector_miss %s",
                json.dumps(
                    {
                        "surface": "ask-rag",
                        "question": request.question,
                        "role": backfill["role"],
                        "page": backfill["page"],
                    },
                    ensure_ascii=False,
                ),
            )
    retrieval_total_ms = int((time.perf_counter() - retrieval_start) * 1000)

    pages = [
        PageSummary(
            **{
                **page_summary,
                "content": page_summary.get("content") if request.include_page_content else None,
            }
        )
        for page_summary in context["page_summaries"]
    ]
    pages_used = context["pages_used"]

    # A request-level reporting domain must reach the answerer too: the runtime
    # rules forbid inferring a domain the question does not state.
    answerer_question = question_with_reporting_domain(
        request.question, request.reporting_domain
    )
    answerer = get_answerer_runner(model=request.answerer_model)
    answerer_start = time.perf_counter()
    try:
        answer_result = answerer.run(question=answerer_question, pages=context["answerer_pages"])
    except (RuntimeError, ValueError) as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    answerer_total_ms = int((time.perf_counter() - answerer_start) * 1000)

    answerer_tokens = int(answer_result.token_summary.get("total_tracked_tokens", 0))
    embedding_tokens = context["embedding"].get("tracked_tokens")
    total_tracked_tokens = answerer_tokens
    if isinstance(embedding_tokens, int):
        total_tracked_tokens += embedding_tokens
    request_wall_time_ms = int((time.perf_counter() - request_started) * 1000)
    response = AskResponse(
        answer=answer_result.answer,
        citations=_normalize_direct_citations(answer_result.citations, set(pages_used)),
        pages_used=pages_used,
        pages=pages,
        trace={
            "index_used": False,
            "retrieval_limit": request.limit,
            "max_pages": None,
            "selection_method": f"qdrant {request.retrieval_mode} retrieval + answerer",
            "retrieval": context["retrieval"],
            "selection_skeleton": skeleton_trace,
            "embedding": context["embedding"],
            "answerer": {
                "model": answerer.model,
                "token_summary": answer_result.token_summary,
                "timing_summary": answer_result.timing_summary,
            },
            "total": {
                "request_wall_time_ms": request_wall_time_ms,
                "total_llm_calls": int(answer_result.token_summary.get("calls", 0)),
                "total_embedding_calls": 1,
                "total_model_calls": int(answer_result.token_summary.get("calls", 0)) + 1,
                "total_tracked_tokens": total_tracked_tokens,
                "answerer_tracked_tokens": answerer_tokens,
                "embedding_tracked_tokens": embedding_tokens,
            },
            "phase_timings_ms": {
                "retrieval_total": retrieval_total_ms,
                "embedding": context["embedding"].get("elapsed_ms"),
                "qdrant_search": context["retrieval"].get("elapsed_ms"),
                "answerer_total": answerer_total_ms,
            },
        },
    )
    logger.info(
        "ask_rag_response %s",
        json.dumps(
            {
                "question": request.question,
                "retrieval_mode": request.retrieval_mode,
                "answer_length": len(response.answer),
                "citations": response.citations,
                "pages_used": response.pages_used,
                "total_trace": response.trace["total"],
            },
            ensure_ascii=False,
        ),
    )
    return response


@app.get(
    "/wiki/graph",
    response_model=WikiGraphResponse,
    summary="Return the generated wiki adjacency map",
)
def get_wiki_graph() -> WikiGraphResponse:
    graph = store.graph_data()
    return WikiGraphResponse(
        nodes=[GraphNode(**node) for node in graph["nodes"]],
        edges=[GraphEdge(**edge) for edge in graph["edges"]],
        summary=GraphSummary(**graph["summary"]),
    )


@app.get(
    "/wiki/graph/compact",
    response_model=CompactWikiGraphResponse,
    summary="Return a frontend-friendly compact wiki graph",
)
def get_compact_wiki_graph() -> CompactWikiGraphResponse:
    graph = store.compact_graph_data()
    return CompactWikiGraphResponse(
        nodes=[CompactGraphNode(**node) for node in graph["nodes"]],
        edges=[CompactGraphEdge(**edge) for edge in graph["edges"]],
        summary=GraphSummary(**graph["summary"]),
    )


@app.get(
    "/wiki/pages/{page_name}/backlinks",
    response_model=BacklinksResponse,
    summary="Return backlinks for one wiki page",
)
def get_page_backlinks(page_name: str) -> BacklinksResponse:
    try:
        backlinks = store.page_backlinks(page_name)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    return BacklinksResponse(
        page_name=backlinks["page_name"],
        title=backlinks["title"],
        summary=backlinks["summary"],
        backlinks=[BacklinkEntry(**entry) for entry in backlinks["backlinks"]],
        backlink_count=backlinks["backlink_count"],
    )


@app.post(
    "/wiki/policy-pack",
    response_model=PolicyPackResponse,
    summary="Return selected wiki pages plus a synthesized policy pack",
    description=(
        "Use this when the wiki service should retrieve pages and synthesize a reasoning pack, "
        "but should not return the final FoodEx2 code. Preferred request field: "
        "`candidates_trimmed`. Include only `code`, `name`, `termType`, optional `coverageText`, "
        "and optional `implicitFacets`. Legacy full `candidates` input is still accepted, but "
        "the service reduces it internally before the librarian LLM call."
    ),
)
def create_policy_pack(request: PolicyPackRequest) -> PolicyPackResponse:
    request_started = time.perf_counter()
    effective_candidates, candidate_input_mode = _effective_policy_candidates(request)
    policy_contract = PolicyContract(**build_policy_contract())
    logger.info(
        "policy_pack_request %s",
        json.dumps(
            {
                "search_term": request.search_term,
                "deconstructed_query": request.deconstructed_query,
                "candidate_input_mode": candidate_input_mode,
                "candidate_count": len(effective_candidates),
                "context": request.context,
                "max_pages": request.max_pages,
            },
            ensure_ascii=False,
        ),
    )
    runner = get_librarian_runner()
    if request.max_pages != runner.max_pages:
        runner = copy(runner)
        runner.max_pages = request.max_pages
    payload = {
        "search_term": request.search_term,
        "deconstructed_query": request.deconstructed_query,
        "candidates": effective_candidates,
        "context": request.context,
    }
    try:
        librarian_result = runner.run(payload)
    except (RuntimeError, ValueError) as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc

    pages = [
        PageSummary(
            page_name=page.name,
            title=page.title,
            summary=page.summary,
            category=store.page_category(page.name),
            source_tier=page.source_tier,
            sources=page.sources,
            related=page.related,
            content=store.clean_content_for_model(page) if request.include_page_content else None,
        )
        for page in [store.read_page(page_name) for page_name in librarian_result.data["pages_used"]]
    ]
    final_pages_used, pages = _ensure_front_page(
        POLICY_PAGE_NAME,
        librarian_result.data["pages_used"], pages, include_content=request.include_page_content,
    )
    response = PolicyPackResponse(
        guiding_principles=store.guiding_principles(),
        policy_contract=policy_contract,
        pages_used=final_pages_used,
        pages=pages,
        query_classification=QueryClassification(**librarian_result.data["query_classification"]),
        candidate_focus=CandidateFocus(**librarian_result.data["candidate_focus"]),
        policy_pack=PolicyPackBody(**librarian_result.data["policy_pack"]),
        trace={
            "index_used": True,
            "max_pages": request.max_pages,
            "selection_method": "service-owned llm librarian",
            "candidate_input_mode": candidate_input_mode,
            "tool_trace": librarian_result.tool_trace,
            "token_summary": librarian_result.token_summary,
            "timing_summary": {
                **librarian_result.timing_summary,
                "request_wall_time_ms": int((time.perf_counter() - request_started) * 1000),
            },
            "model": runner.model,
        },
    )
    logger.info(
        "policy_pack_response %s",
        json.dumps(
            {
                "search_term": request.search_term,
                "guiding_principles_count": len(response.guiding_principles),
                "policy_version": response.policy_contract.policy_version,
                "pages_used": response.pages_used,
                "query_classification": response.query_classification.model_dump(),
                "candidate_focus": response.candidate_focus.model_dump(),
                "policy_pack": response.policy_pack.model_dump(),
                "token_summary": librarian_result.token_summary,
                "timing_summary": response.trace["timing_summary"],
            },
            ensure_ascii=False,
        ),
    )
    return response


@app.post(
    "/wiki/context-pack",
    response_model=ContextPackResponse,
    summary="Return selected wiki pages as prompt-facing context without synthesized rules",
    description=(
        "Use this when the wiki service should choose and return prompt-ready context pages "
        "without synthesizing a policy pack or final code. Page metadata is returned for "
        "traceability, while `content` is projected for runtime prompts and excludes "
        "orientation, maintenance, and navigation-only sections. Preferred request field: "
        "`candidate_hints`. Keep it minimal with only `code`, `name`, and `termType`."
    ),
)
def create_context_pack(request: ContextPackRequest) -> ContextPackResponse:
    request_started = time.perf_counter()
    effective_candidates, candidate_input_mode = _effective_context_candidates(request)
    policy_contract = PolicyContract(**build_policy_contract())
    logger.info(
        "context_pack_request %s",
        json.dumps(
            {
                "search_term": request.search_term,
                "deconstructed_query": request.deconstructed_query,
                "candidate_input_mode": candidate_input_mode,
                "candidate_count": len(effective_candidates),
                "context": request.context,
                "max_pages": request.max_pages,
                "selector_model": request.selector_model,
                "selector_reasoning_effort": request.selector_reasoning_effort,
            },
            ensure_ascii=False,
        ),
    )
    runner = get_selector_runner(
        model=request.selector_model,
        max_pages=request.max_pages,
        reasoning_effort=request.selector_reasoning_effort,
        scope="coding",
    )
    if request.max_pages != runner.max_pages:
        runner = copy(runner)
        runner.max_pages = request.max_pages
    payload = {
        "search_term": request.search_term,
        "deconstructed_query": request.deconstructed_query,
        "candidates": effective_candidates,
        "context": request.context,
    }
    try:
        selection_result = runner.run(payload)
    except (RuntimeError, ValueError) as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc

    try:
        selection_policy = load_selection_policy(store)
    except ValueError as exc:
        raise HTTPException(status_code=503, detail=f"selection policy unavailable: {exc}") from exc
    # Reserve one slot for RUNTIME_RULES.md, which is injected below. The
    # skeleton then owns the remaining strict response-page budget.
    skeleton = enforce_skeleton(
        selection_result.pages_used,
        selection_policy,
        max_pages=request.max_pages - 1 if request.max_pages is not None else None,
    )
    for backfill in skeleton.backfilled:
        logger.info(
            "selector_miss %s",
            json.dumps(
                {
                    "surface": "context-pack",
                    "search_term": request.search_term,
                    "role": backfill["role"],
                    "page": backfill["page"],
                },
                ensure_ascii=False,
            ),
        )

    pages = [
        PageSummary(
            page_name=page.name,
            title=page.title,
            summary=page.summary,
            category=store.page_category(page.name),
            source_tier=page.source_tier,
            sources=page.sources,
            related=page.related,
            content=store.prompt_content_for_context_pack(page) if request.include_page_content else None,
        )
        for page in [store.read_page(page_name) for page_name in skeleton.final_pages]
    ]
    final_pages_used, pages = _ensure_front_page(
        RUNTIME_RULES_PAGE_NAME,
        skeleton.final_pages,
        pages,
        include_content=request.include_page_content,
        content_for_page=store.prompt_content_for_context_pack,
    )
    response = ContextPackResponse(
        knowledge_revision=store.knowledge_revision(),
        guiding_principles=store.guiding_principles(),
        policy_contract=policy_contract,
        pages_used=final_pages_used,
        pages=pages,
        trace={
            "index_used": True,
            "max_pages": request.max_pages,
            "selection_method": "service-owned llm page selector",
            "candidate_input_mode": candidate_input_mode,
            "tool_trace": selection_result.tool_trace,
            "prompt_projection": {
                "content_mode": "classification_prompt",
                "omitted_page_categories": ["maintenance", "orientation"],
                "omitted_page_scaffolding": [],
                "omitted_sections": [],
            },
            "skeleton_enforcement": {
                "policy_version": selection_policy.skeleton_version,
                "backfilled": skeleton.backfilled,
                "dropped": skeleton.dropped,
                "trimmed": skeleton.trimmed,
                "selector_covered_roles": skeleton.selector_covered_roles,
            },
            "token_summary": selection_result.token_summary,
            "timing_summary": {
                **selection_result.timing_summary,
                "request_wall_time_ms": int((time.perf_counter() - request_started) * 1000),
            },
            "model": runner.model,
        },
    )
    logger.info(
        "context_pack_response %s",
        json.dumps(
            {
                "search_term": request.search_term,
                "guiding_principles_count": len(response.guiding_principles),
                "policy_version": response.policy_contract.policy_version,
                "pages_used": response.pages_used,
                "token_summary": selection_result.token_summary,
                "timing_summary": response.trace["timing_summary"],
            },
            ensure_ascii=False,
        ),
    )
    return response


@app.post(
    "/wiki/solve",
    response_model=SolveResponse,
    summary="Return the final FoodEx2 coding result plus wiki context and trace",
    description=(
        "Use this when the wiki service should make the final FoodEx2 coding decision. This "
        "endpoint expects the full external candidate universe in the `candidates` field, "
        "because the solver chooses among candidates and constructs the final code."
    ),
)
def solve_foodex2(request: SolveRequest) -> SolveResponse:
    if not request.candidates:
        raise HTTPException(status_code=400, detail="solve requires a non-empty candidates list")

    request_started = time.perf_counter()
    policy_contract = PolicyContract(**build_policy_contract())
    logger.info(
        "solve_request %s",
        json.dumps(
            {
                "search_term": request.search_term,
                "deconstructed_query": request.deconstructed_query,
                "candidate_input_mode": "candidates",
                "candidate_count": len(request.candidates),
                "context": request.context,
                "max_pages": request.max_pages,
            },
            ensure_ascii=False,
        ),
    )

    librarian = get_librarian_runner()
    if request.max_pages != librarian.max_pages:
        librarian = copy(librarian)
        librarian.max_pages = request.max_pages
    solver = get_solver_runner()
    plain_candidates = _plain_models(request.candidates)
    payload = {
        "search_term": request.search_term,
        "deconstructed_query": request.deconstructed_query,
        "candidates": plain_candidates,
        "context": request.context,
    }
    try:
        librarian_result = librarian.run(payload)
        raw_page_names = [POLICY_PAGE_NAME, *[name for name in librarian_result.data["pages_used"] if name != POLICY_PAGE_NAME]]
        pages_raw = [store.read_page(page_name) for page_name in raw_page_names]
        solver_payload = {
            "search_term": request.search_term,
            "deconstructed_query": request.deconstructed_query,
            "candidates": plain_candidates,
            "context": request.context,
            "guiding_principles": store.guiding_principles(),
            "policy_contract": policy_contract.model_dump(),
            "query_classification": librarian_result.data["query_classification"],
            "candidate_focus": librarian_result.data["candidate_focus"],
            "policy_pack": librarian_result.data["policy_pack"],
            "pages_used": raw_page_names,
            "pages": [
                {
                    "page_name": page.name,
                    "title": page.title,
                    "summary": page.summary,
                    "content": page.content,
                }
                for page in pages_raw
            ],
        }
        solver_result = solver.run(solver_payload)
    except (RuntimeError, ValueError) as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc

    pages = [
        PageSummary(
            page_name=page.name,
            title=page.title,
            summary=page.summary,
            category=store.page_category(page.name),
            source_tier=page.source_tier,
            sources=page.sources,
            related=page.related,
            content=store.clean_content_for_model(page) if request.include_page_content else None,
        )
        for page in pages_raw
    ]
    final_pages_used, pages = _ensure_front_page(
        POLICY_PAGE_NAME,
        librarian_result.data["pages_used"], pages, include_content=request.include_page_content,
    )

    response = SolveResponse(
        guiding_principles=store.guiding_principles(),
        policy_contract=policy_contract,
        pages_used=final_pages_used,
        pages=pages,
        query_classification=QueryClassification(**librarian_result.data["query_classification"]),
        candidate_focus=CandidateFocus(**librarian_result.data["candidate_focus"]),
        policy_pack=PolicyPackBody(**librarian_result.data["policy_pack"]),
        solution=SolveResultBody(**_normalize_solver_data(solver_result.data)),
        trace={
            "index_used": True,
            "max_pages": request.max_pages,
            "selection_method": "service-owned llm librarian + solver",
            "candidate_input_mode": "candidates",
            "retrieval": {
                "model": librarian.model,
                "tool_trace": librarian_result.tool_trace,
                "token_summary": librarian_result.token_summary,
                "timing_summary": librarian_result.timing_summary,
            },
            "solver": {
                "model": solver.model,
                "token_summary": solver_result.token_summary,
                "timing_summary": solver_result.timing_summary,
            },
            "total": {
                "request_wall_time_ms": int((time.perf_counter() - request_started) * 1000),
                "total_llm_calls": (
                    int(librarian_result.token_summary["calls"])
                    + int(solver_result.token_summary["calls"])
                ),
                "total_tracked_tokens": (
                    int(librarian_result.token_summary["total_tracked_tokens"])
                    + int(solver_result.token_summary["total_tracked_tokens"])
                ),
            },
        },
    )
    logger.info(
        "solve_response %s",
        json.dumps(
            {
                "search_term": request.search_term,
                "guiding_principles_count": len(response.guiding_principles),
                "policy_version": response.policy_contract.policy_version,
                "pages_used": response.pages_used,
                "constructed_code": response.solution.constructedCode,
                "retrieval_token_summary": librarian_result.token_summary,
                "solver_token_summary": solver_result.token_summary,
                "total_trace": response.trace["total"],
            },
            ensure_ascii=False,
        ),
    )
    return response
