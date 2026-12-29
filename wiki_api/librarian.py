from __future__ import annotations

import json
import logging
import os
import ssl
from dataclasses import dataclass
from pathlib import Path
import re
import time
from typing import Any, Protocol
from urllib import error, parse, request

from anthropic import Anthropic
from dotenv import load_dotenv

from .selection_policy import load_selector_guidance
from .wiki_store import WikiStore


REPO_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(REPO_ROOT / ".env")
logger = logging.getLogger("wiki_api.prompts")
DEFAULT_SELECTOR_MODEL = "jev-1.13.0"

try:
    import certifi
except ImportError:  # pragma: no cover - certifi is installed with common HTTP clients.
    certifi = None


READ_WIKI_PAGES_TOOL = {
    "name": "read_wiki_pages",
    "description": (
        "Read one or more non-index pages from the local FoodEx2 wiki by filename. "
        "Use this to batch the page reads you need after reviewing the provided index."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "page_names": {
                "type": "array",
                "items": {"type": "string"},
                "description": (
                    "Wiki filenames to read, for example "
                    "['base-term-selection.md', 'packaging-facets.md']"
                ),
            }
        },
        "required": ["page_names"],
    },
}

TOOLS = [READ_WIKI_PAGES_TOOL]

def build_selection_system_prompt(*, additional_page_limit: int | None, selector_guidance: str) -> str:
    budget = (
        f"- Request at most {additional_page_limit} additional wiki pages.\n"
        if additional_page_limit is not None else ""
    )
    return f"""You are the FoodEx2 wiki page selector.

Your only job is to choose which wiki pages should be returned as context for the current coding case so another model can create the correct FoodEx2 code.

How to read the case:

{selector_guidance}

Rules:
- The selector catalog of available wiki pages is provided in the user message; each entry describes the situations in which that page should be selected.
- Use the query, deconstructed query, candidate list, catalog, and the guidance above together.
- Return only the pages needed for this case.
- Do not solve the FoodEx2 coding task.
- Do not summarize or rewrite the wiki.
{budget}- If no additional pages are needed, return JSON only: {{"page_names": []}}
"""


def build_selection_system_prompt_for_store(*, store: WikiStore, additional_page_limit: int | None) -> str:
    return build_selection_system_prompt(
        additional_page_limit=additional_page_limit,
        selector_guidance=load_selector_guidance(store),
    )


def build_selection_user_content(
    *, store: WikiStore, payload: dict[str, Any], scope: str = "coding"
) -> str:
    return json.dumps(
        {"case": payload, "selector_catalog": store.selector_catalog(scope)},
        ensure_ascii=False,
    )


def build_cached_anthropic_selection_content(
    *, store: WikiStore, payload: dict[str, Any], scope: str = "coding"
) -> list[dict[str, Any]]:
    """Place the stable selector catalog before the uncached per-case payload."""
    return [
        {
            "type": "text",
            "text": json.dumps(
                {"selector_catalog": store.selector_catalog(scope)},
                ensure_ascii=False,
            ),
            "cache_control": {"type": "ephemeral"},
        },
        {
            "type": "text",
            "text": json.dumps({"case": payload}, ensure_ascii=False),
        },
    ]


POLICY_PACK_SYSTEM_PROMPT = """You are the FoodEx2 wiki librarian.

Your only job is to read the local FoodEx2 wiki and return the smallest useful knowledge packet for the current coding case.

Rules:
- The full catalog from `index.md` is already provided in the user message.
- Use that catalog first to decide which pages matter.
- Do not request `index.md` again unless the provided catalog is clearly insufficient.
- When you need more detail, request multiple pages in one `read_wiki_pages` call whenever possible.
- Then choose only the wiki pages relevant to the current case.
- Open only the pages needed.
- Prefer guidance pages for food-type and base-term questions.
- Prefer validation pages for facet legality and code construction.
- Prefer domain pages only when the case indicates that domain.
- Use maintenance pages only if the case may depend on annual changes.
- Never make the final FoodEx2 coding decision.
- Never answer from FoodEx2 memory if the wiki can answer it.
- If the wiki is insufficient, return that explicitly in `wiki_gaps`.

Return JSON only with this structure:
{
  "pages_used": ["index.md"],
  "query_classification": {
    "food_type": "raw|derivative|composite|unclear",
    "domain": "general_food|chemmon|vmpr|additives|acrylamide|feed|unknown",
    "signals": ["..."]
  },
  "candidate_focus": {
    "promising_codes": ["..."],
    "rejected_patterns": ["..."]
  },
  "policy_pack": {
    "base_term_rules": ["..."],
    "facet_rules": ["..."],
    "validation_rules": ["..."],
    "domain_rules": ["..."],
    "construction_rules": ["..."],
    "open_questions": ["..."],
    "wiki_gaps": ["..."]
  }
}
"""

SOLVER_SYSTEM_PROMPT = """You are the FoodEx2 coding solver.

Your job is to choose the best FoodEx2 base term from the provided candidate list and construct the final valid FoodEx2 code.

Rules:
- Use the provided policy contract as the authoritative control layer.
- Apply policy fields in this order: constitution, decision_procedure, binding_rules, tie_break_rules, anti_patterns.
- Use the guiding principles, selected wiki pages, and policy pack as supporting knowledge under that contract.
- Treat the provided candidate list as the allowed candidate universe for base-term and explicit facet selection unless the case explicitly says otherwise.
- Determine food type before base-term selection.
- Evaluate specificity only within the selected food type.
- Prefer an existing derivative base over raw + F28 reconstruction when the processed derivative group already exists.
- Do not use hierarchy/group/facet terms as base terms.
- Respect implicit facets and do not duplicate them explicitly.
- Add only explicit facets justified by the wiki context and candidate data.
- Reject anti-patterns even if they look locally specific.
- Follow the validation rules in the policy pack.
- If an explicit detail is mentioned in the query but the needed candidate code is missing, say so in the reasoning or warnings rather than inventing a code.
- Return JSON only.

Return this structure:
{
  "selectedCode": "...",
  "selectedName": "...",
  "selectedTermType": "...",
  "constructedCode": "...",
  "reasoning": "...",
  "implicitFacets": [
    {
      "facetType": "Fxx",
      "facetCode": "...",
      "facetMeaning": "..."
    }
  ],
  "suggestedExplicitFacets": [
    {
      "facetType": "Fxx",
      "facetCode": "...",
      "facetMeaning": "..."
    }
  ],
  "validationCheck": {
    "passes": true,
    "rulesConsulted": ["..."],
    "warnings": ["..."]
  },
  "alternativeCodes": [
    {
      "code": "...",
      "name": "...",
      "reason": "..."
    }
  ],
  "confidence": 1,
  "regulatoryNotes": "..."
}
"""

ANSWERER_SYSTEM_PROMPT = """You are the FoodEx2 wiki assistant.

Your job is to answer questions about FoodEx2 coding using only the provided wiki pages.

Rules:
- Answer based solely on the provided wiki page content.
- Cite which page each claim comes from using the page filename.
- For a substantive rule, include its supplied rule ID and source in the answer text. Keep the reporting scope and applicable edition with the claim. An answer can be read without its page metadata. Preserve local interpretations, observations, examples and recommendations as such. Apply a reporting obligation only within its stated collection and conditions. A forecast needs confirmation in the applicable edition. Mention unresolved disagreements.
- If the provided pages do not contain enough information, say that clearly.
- Do not invent FoodEx2 codes or facet descriptors that are not supported by the provided pages.
- When the user asks how to code a food, explain the decision path: food type, base-term choice, implicit facets, explicit facets, domain overlays, and validation checks as far as the provided pages support them.
- Be direct and concise. Prefer short bullets unless the user asks for details. Do not use a title, heading, table, long intro, or markdown-heavy structure. Do not solve beyond the evidence in the pages.

Return JSON only with this structure:
{
  "answer": "Your grounded answer here.",
  "citations": ["page-name.md", "other-page.md"]
}

If you cannot answer from the provided pages, return:
{
  "answer": "The FoodEx2 wiki pages provided do not cover this topic.",
  "citations": []
}
"""

ANSWERER_OUTPUT_SCHEMA = {
    "type": "object",
    "properties": {
        "answer": {"type": "string"},
        "citations": {
            "type": "array",
            "items": {"type": "string"},
        },
    },
    "required": ["answer", "citations"],
    "additionalProperties": False,
}


class AnthropicMessagesClient(Protocol):
    def create(self, **kwargs: Any) -> Any: ...


class AnthropicClientProtocol(Protocol):
    @property
    def messages(self) -> AnthropicMessagesClient: ...


@dataclass(frozen=True)
class LibrarianResult:
    data: dict[str, Any]
    tool_trace: list[dict[str, Any]]
    token_summary: dict[str, Any]
    timing_summary: dict[str, Any]


@dataclass(frozen=True)
class PageSelectionResult:
    pages_used: list[str]
    tool_trace: list[dict[str, Any]]
    token_summary: dict[str, Any]
    timing_summary: dict[str, Any]


@dataclass(frozen=True)
class SolverResult:
    data: dict[str, Any]
    token_summary: dict[str, Any]
    timing_summary: dict[str, Any]


@dataclass(frozen=True)
class AnswerResult:
    answer: str
    citations: list[str]
    token_summary: dict[str, Any]
    timing_summary: dict[str, Any]


def _get_block_value(block: Any, key: str, default: Any = None) -> Any:
    if isinstance(block, dict):
        return block.get(key, default)
    return getattr(block, key, default)


def _to_message_blocks(content_blocks: list[Any]) -> list[dict[str, Any]]:
    serialized: list[dict[str, Any]] = []
    for block in content_blocks:
        block_type = _get_block_value(block, "type")
        if block_type == "text":
            serialized.append({"type": "text", "text": _get_block_value(block, "text", "")})
        elif block_type == "tool_use":
            serialized.append(
                {
                    "type": "tool_use",
                    "id": _get_block_value(block, "id"),
                    "name": _get_block_value(block, "name"),
                    "input": _get_block_value(block, "input", {}),
                }
            )
    return serialized


def _response_text(content_blocks: list[Any]) -> str:
    parts: list[str] = []
    for block in content_blocks:
        if _get_block_value(block, "type") == "text":
            parts.append(_get_block_value(block, "text", ""))
    return "".join(parts).strip()


def _extract_json_payload(text: str) -> dict[str, Any]:
    text = text.strip()
    if not text:
        raise ValueError("Empty final response from librarian")
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    fenced = re.search(r"```json\s*(\{.*\})\s*```", text, flags=re.DOTALL)
    if fenced:
        return json.loads(fenced.group(1))

    brace_start = text.find("{")
    brace_end = text.rfind("}")
    if brace_start != -1 and brace_end != -1 and brace_end > brace_start:
        candidate = text[brace_start : brace_end + 1]
        return json.loads(candidate)
    raise ValueError("Could not extract JSON object from librarian response")


def _usage_dict(usage: Any, *, stop_reason: str | None) -> dict[str, int | str | None]:
    input_tokens = int(_get_block_value(usage, "input_tokens", 0) or 0)
    output_tokens = int(_get_block_value(usage, "output_tokens", 0) or 0)
    cache_creation_input_tokens = int(
        _get_block_value(usage, "cache_creation_input_tokens", 0) or 0
    )
    cache_read_input_tokens = int(
        _get_block_value(usage, "cache_read_input_tokens", 0) or 0
    )
    return {
        "stop_reason": stop_reason,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "cache_creation_input_tokens": cache_creation_input_tokens,
        "cache_read_input_tokens": cache_read_input_tokens,
        "total_tracked_tokens": (
            input_tokens
            + output_tokens
            + cache_creation_input_tokens
            + cache_read_input_tokens
        ),
    }


def _aggregate_usage(usages: list[dict[str, int | str | None]], model: str) -> dict[str, Any]:
    return {
        "model": model,
        "calls": len(usages),
        "input_tokens": sum(int(item["input_tokens"]) for item in usages),
        "output_tokens": sum(int(item["output_tokens"]) for item in usages),
        "cache_creation_input_tokens": sum(
            int(item["cache_creation_input_tokens"]) for item in usages
        ),
        "cache_read_input_tokens": sum(
            int(item["cache_read_input_tokens"]) for item in usages
        ),
        "total_tracked_tokens": sum(int(item["total_tracked_tokens"]) for item in usages),
        "per_call": usages,
    }


def _aggregate_timing(timings: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "calls": len(timings),
        "llm_time_ms": sum(int(item["duration_ms"]) for item in timings),
        "per_call": timings,
    }


def _log_prompt(
    kind: str,
    *,
    model: str,
    system: str,
    messages: list[dict[str, Any]],
    max_tokens: int | None,
) -> None:
    logger.info(
        "%s_prompt %s",
        kind,
        json.dumps(
            {
                "model": model,
                "max_tokens": max_tokens,
                "system": system,
                "messages": messages,
            },
            ensure_ascii=False,
        ),
    )


def _additional_pages(max_pages: int | None, include_index: bool) -> int | None:
    if max_pages is None:
        return None
    return max(max_pages - int(include_index), 0)


def _read_pages_payload(
    *,
    store: WikiStore,
    requested_page_names: list[str],
    max_pages: int | None,
    pages_read: list[str],
    tool_trace: list[dict[str, Any]],
    include_index: bool = True,
) -> dict[str, Any]:
    pages: list[dict[str, Any]] = []
    skipped: list[dict[str, Any]] = []
    errors: list[dict[str, Any]] = []
    max_followup_pages = _additional_pages(max_pages, include_index)
    seen_in_request: set[str] = set()

    for raw_name in requested_page_names:
        page_name = str(raw_name)
        if page_name in seen_in_request:
            skipped.append({"page_name": page_name, "reason": "duplicate_in_request"})
            continue
        seen_in_request.add(page_name)

        if page_name == "index.md":
            skipped.append({"page_name": page_name, "reason": "index_already_provided"})
            continue

        if max_followup_pages is not None and len(pages_read) >= max_followup_pages:
            skip = {"page_name": page_name, "reason": "page_limit_exceeded", "limit": max_pages}
            skipped.append(skip)
            tool_trace.append({
                **skip, "order": len(tool_trace) + 1, "chars": 0, "synthetic": True,
            })
            continue

        try:
            page = store.read_page(page_name)
            normalized_name = store.normalize_page_name(page_name)
            if normalized_name in pages_read:
                skipped.append(
                    {"page_name": normalized_name, "reason": "already_read_in_conversation"}
                )
                continue
            pages_read.append(normalized_name)
            tool_trace.append(
                {
                    "page_name": normalized_name,
                    "order": len(tool_trace) + 1,
                    "chars": len(page.content),
                    "synthetic": False,
                }
            )
            pages.append({"page_name": normalized_name, "content": page.content})
        except Exception as exc:
            errors.append(
                {
                    "page_name": page_name,
                    "reason": "read_failed",
                    "message": str(exc),
                }
            )
            tool_trace.append(
                {
                    "page_name": page_name,
                    "order": len(tool_trace) + 1,
                    "chars": len(str(exc)),
                    "synthetic": True,
                }
            )

    return {
        "pages": pages,
        "skipped": skipped,
        "errors": errors,
    }


def _selection_payload_from_response(content: list[Any]) -> list[str]:
    tool_uses = [block for block in content if _get_block_value(block, "type") == "tool_use"]
    page_names: list[str] = []
    if tool_uses:
        for block in tool_uses:
            raw = _get_block_value(block, "input", {}).get("page_names", [])
            if not isinstance(raw, list):
                raw = [raw]
            page_names.extend(str(name) for name in raw)
        return page_names

    final_text = _response_text(content)
    data = _extract_json_payload(final_text)
    raw = data.get("page_names", [])
    if not isinstance(raw, list):
        raw = [raw]
    return [str(name) for name in raw]


def infer_model_provider(model: str | None) -> str:
    forced_provider = os.getenv("WIKI_LLM_PROVIDER") or os.getenv("LLM_PROVIDER")
    if forced_provider and forced_provider.strip().lower() in {"lmstudio", "lm-studio", "local"}:
        return "lmstudio"
    if not model:
        return "anthropic"
    normalized = model.lower().strip()
    if normalized.startswith("jev-"):
        return "typesafe"
    if (
        normalized.startswith("lmstudio:")
        or normalized.startswith("lm-studio:")
        or normalized.startswith("lmstudio/")
        or normalized.startswith("lm-studio/")
    ):
        return "lmstudio"
    if normalized.startswith("gemini") or "/gemini" in normalized:
        return "gemini"
    if (
        normalized.startswith("gpt")
        or normalized.startswith("o1")
        or normalized.startswith("o3")
        or normalized.startswith("o4")
        or normalized.startswith("o5")
    ):
        return "openai"
    return "anthropic"


def resolve_max_tokens(model: str, explicit: int | None, anthropic_default: int) -> int | None:
    """Only Anthropic Messages requires a budget when the caller provides none."""
    if explicit is None:
        if infer_model_provider(model) != "anthropic":
            return None
        raw = os.getenv("WIKI_ANTHROPIC_MAX_TOKENS")
        try:
            explicit = anthropic_default if raw is None else int(raw)
        except ValueError:
            raise ValueError("WIKI_ANTHROPIC_MAX_TOKENS must be a positive integer") from None
    if type(explicit) is not int or explicit < 1:
        raise ValueError("max_tokens must be a positive integer")
    return explicit


def _token_budget(value: int | None, key: str = "max_tokens") -> dict[str, int]:
    return {} if value is None else {key: value}


def _require_complete(reason: str | None, *, tool_use: bool = False) -> None:
    # A truncated response may still be syntactically valid JSON.
    if reason in ("end_turn", "stop", "STOP", "stop_sequence", "completed"):
        return
    if tool_use and reason in ("tool_use", "tool_calls"):
        return
    raise RuntimeError(f"Incomplete model response (stop_reason={reason!r}).")


def _lmstudio_api_model_name(model: str) -> str:
    for prefix in ("lmstudio:", "lm-studio:", "lmstudio/", "lm-studio/"):
        if model.lower().startswith(prefix):
            return model[len(prefix) :]
    return model


def _lmstudio_base_url() -> str:
    return (
        os.getenv("WIKI_LMSTUDIO_BASE_URL")
        or os.getenv("LMSTUDIO_BASE_URL")
        or "http://127.0.0.1:1234/v1"
    ).rstrip("/")


def _lmstudio_headers() -> dict[str, str]:
    api_key = os.getenv("WIKI_LMSTUDIO_API_KEY") or os.getenv("LMSTUDIO_API_KEY")
    if not api_key:
        return {}
    return {"Authorization": f"Bearer {api_key}"}


def _openai_tool_schema(tool: dict[str, Any]) -> dict[str, Any]:
    return {
        "type": "function",
        "function": {
            "name": tool["name"],
            "description": tool.get("description", ""),
            "parameters": tool.get("input_schema", {"type": "object", "properties": {}}),
        },
    }


def _openai_messages_from_anthropic(
    *,
    system: str | None,
    messages: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    converted: list[dict[str, Any]] = []
    if system:
        converted.append({"role": "system", "content": system})

    for message in messages:
        role = str(message.get("role", "user"))
        content = message.get("content", "")
        if isinstance(content, str):
            converted.append({"role": role, "content": content})
            continue

        if not isinstance(content, list):
            converted.append({"role": role, "content": str(content)})
            continue

        text_parts: list[str] = []
        tool_calls: list[dict[str, Any]] = []
        tool_results: list[dict[str, Any]] = []
        for block in content:
            block_type = _get_block_value(block, "type")
            if block_type == "text":
                text_parts.append(str(_get_block_value(block, "text", "")))
            elif block_type == "tool_use":
                tool_calls.append(
                    {
                        "id": str(_get_block_value(block, "id", "")),
                        "type": "function",
                        "function": {
                            "name": str(_get_block_value(block, "name", "")),
                            "arguments": json.dumps(
                                _get_block_value(block, "input", {}) or {},
                                ensure_ascii=False,
                            ),
                        },
                    }
                )
            elif block_type == "tool_result":
                tool_results.append(
                    {
                        "role": "tool",
                        "tool_call_id": str(_get_block_value(block, "tool_use_id", "")),
                        "content": str(_get_block_value(block, "content", "")),
                    }
                )

        if role == "assistant":
            assistant_message: dict[str, Any] = {
                "role": "assistant",
                "content": "\n".join(part for part in text_parts if part) or None,
            }
            if tool_calls:
                assistant_message["tool_calls"] = tool_calls
            converted.append(assistant_message)
        elif tool_results:
            if text_parts:
                converted.append({"role": "user", "content": "\n".join(text_parts)})
            converted.extend(tool_results)
        else:
            converted.append({"role": role, "content": "\n".join(text_parts)})

    return converted


class OpenAICompatibleMessagesClient:
    def __init__(self, *, base_url: str, headers: dict[str, str] | None = None):
        self.base_url = base_url.rstrip("/")
        self.headers = headers or {}
        self.messages = self

    def create(self, **kwargs: Any) -> dict[str, Any]:
        model = str(kwargs["model"])
        payload: dict[str, Any] = {
            "model": _lmstudio_api_model_name(model),
            "messages": _openai_messages_from_anthropic(
                system=kwargs.get("system"),
                messages=list(kwargs.get("messages", [])),
            ),
            **_token_budget(kwargs.get("max_tokens")),
        }
        reasoning_effort = kwargs.get("reasoning_effort")
        if reasoning_effort:
            payload["reasoning_effort"] = str(reasoning_effort)
        tools = kwargs.get("tools")
        if tools:
            payload["tools"] = [_openai_tool_schema(tool) for tool in tools]
            payload["tool_choice"] = "auto"

        data = _http_post_json(
            url=f"{self.base_url}/chat/completions",
            headers=self.headers,
            payload=payload,
        )
        choices = data.get("choices", []) if isinstance(data, dict) else []
        choice = choices[0] if choices and isinstance(choices[0], dict) else {}
        message = choice.get("message", {}) if isinstance(choice.get("message"), dict) else {}
        _require_complete(choice.get("finish_reason"), tool_use=bool(message.get("tool_calls")))
        content_blocks: list[dict[str, Any]] = []
        text = message.get("content")
        if isinstance(text, str) and text:
            content_blocks.append({"type": "text", "text": text})
        for tool_call in message.get("tool_calls", []) or []:
            if not isinstance(tool_call, dict):
                continue
            function = tool_call.get("function", {})
            raw_arguments = function.get("arguments", "{}") if isinstance(function, dict) else "{}"
            try:
                arguments = json.loads(raw_arguments or "{}")
            except json.JSONDecodeError:
                arguments = {}
            content_blocks.append(
                {
                    "type": "tool_use",
                    "id": str(tool_call.get("id", "")),
                    "name": str(function.get("name", "")) if isinstance(function, dict) else "",
                    "input": arguments,
                }
            )
        finish_reason = choice.get("finish_reason")
        stop_reason = "tool_use" if any(
            block.get("type") == "tool_use" for block in content_blocks
        ) else str(finish_reason or "stop")
        usage = data.get("usage", {}) if isinstance(data, dict) else {}
        return {
            "stop_reason": stop_reason,
            "content": content_blocks,
            "usage": {
                "input_tokens": int(usage.get("prompt_tokens", 0) or 0),
                "output_tokens": int(usage.get("completion_tokens", 0) or 0),
                "cache_creation_input_tokens": 0,
                "cache_read_input_tokens": 0,
            },
        }


def _http_post_json(
    *,
    url: str,
    headers: dict[str, str],
    payload: dict[str, Any],
    timeout: float = 180.0,
) -> dict[str, Any]:
    encoded_payload = json.dumps(payload).encode("utf-8")
    req = request.Request(
        url,
        data=encoded_payload,
        headers={"Content-Type": "application/json", **headers},
        method="POST",
    )
    context = ssl.create_default_context(cafile=certifi.where()) if certifi else None
    try:
        with request.urlopen(req, timeout=timeout, context=context) as response:
            body = response.read().decode("utf-8")
            return json.loads(body)
    except error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"LLM API error {exc.code}: {body}") from exc
    except error.URLError as exc:
        raise RuntimeError(f"LLM API connection error: {exc}") from exc


def _usage_from_counts(
    *,
    input_tokens: int,
    output_tokens: int,
    stop_reason: str | None,
    total_tokens: int | None = None,
) -> dict[str, int | str | None]:
    total = total_tokens if total_tokens is not None else input_tokens + output_tokens
    return {
        "stop_reason": stop_reason,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "cache_creation_input_tokens": 0,
        "cache_read_input_tokens": 0,
        "total_tracked_tokens": total,
    }


def _extract_openai_text(data: dict[str, Any]) -> str:
    if isinstance(data.get("output_text"), str):
        return str(data["output_text"]).strip()
    parts: list[str] = []
    for item in data.get("output", []):
        if not isinstance(item, dict):
            continue
        for block in item.get("content", []):
            if not isinstance(block, dict):
                continue
            if isinstance(block.get("text"), str):
                parts.append(block["text"])
    return "".join(parts).strip()


def _extract_gemini_text(data: dict[str, Any]) -> str:
    parts: list[str] = []
    for candidate in data.get("candidates", []):
        content = candidate.get("content", {}) if isinstance(candidate, dict) else {}
        for part in content.get("parts", []):
            if isinstance(part, dict) and isinstance(part.get("text"), str):
                parts.append(part["text"])
    return "".join(parts).strip()


def _create_json_completion(
    *,
    model: str,
    system: str,
    user_content: str,
    max_tokens: int | None,
    reasoning_effort: str | None = None,
) -> tuple[str, dict[str, int | str | None]]:
    provider = infer_model_provider(model)
    if provider == "openai":
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY is not set")
        payload: dict[str, Any] = {
            "model": model,
            "instructions": system,
            "input": [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "input_text",
                            "text": f"Return JSON only.\n\n{user_content}",
                        }
                    ],
                }
            ],
            **_token_budget(max_tokens, "max_output_tokens"),
            "text": {"format": {"type": "json_object"}},
        }
        if reasoning_effort:
            payload["reasoning"] = {"effort": reasoning_effort}
        data = _http_post_json(
            url="https://api.openai.com/v1/responses",
            headers={"Authorization": f"Bearer {api_key}"},
            payload=payload,
        )
        usage = data.get("usage", {}) if isinstance(data, dict) else {}
        _require_complete(data.get("status"))
        return _extract_openai_text(data), _usage_from_counts(
            input_tokens=int(usage.get("input_tokens", 0) or 0),
            output_tokens=int(usage.get("output_tokens", 0) or 0),
            total_tokens=int(usage.get("total_tokens", 0) or 0) or None,
            stop_reason=str(data.get("status", "")) or None,
        )
    if provider == "gemini":
        api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise RuntimeError("GEMINI_API_KEY or GOOGLE_API_KEY is not set")
        escaped_model = parse.quote(model, safe="")
        data = _http_post_json(
            url=(
                "https://generativelanguage.googleapis.com/v1beta/models/"
                f"{escaped_model}:generateContent"
            ),
            headers={"x-goog-api-key": api_key},
            payload={
                "systemInstruction": {"parts": [{"text": system}]},
                "contents": [
                    {
                        "role": "user",
                        "parts": [{"text": user_content}],
                    }
                ],
                "generationConfig": {
                    **_token_budget(max_tokens, "maxOutputTokens"),
                    "responseMimeType": "application/json",
                },
            },
        )
        usage = data.get("usageMetadata", {}) if isinstance(data, dict) else {}
        candidates = data.get("candidates", []) if isinstance(data, dict) else []
        stop_reason = None
        if candidates and isinstance(candidates[0], dict):
            stop_reason = candidates[0].get("finishReason")
        _require_complete(stop_reason)
        return _extract_gemini_text(data), _usage_from_counts(
            input_tokens=int(usage.get("promptTokenCount", 0) or 0),
            output_tokens=int(usage.get("candidatesTokenCount", 0) or 0),
            total_tokens=int(usage.get("totalTokenCount", 0) or 0) or None,
            stop_reason=str(stop_reason) if stop_reason else None,
        )
    if provider == "lmstudio":
        payload = {
            "model": _lmstudio_api_model_name(model),
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": f"Return JSON only.\n\n{user_content}"},
            ],
            **_token_budget(max_tokens),
            "response_format": {
                "type": "json_schema",
                "json_schema": {
                    "name": "wiki_response",
                    "strict": False,
                    "schema": {"type": "object", "additionalProperties": True},
                },
            },
        }
        if reasoning_effort:
            payload["reasoning_effort"] = reasoning_effort
        data = _http_post_json(
            url=f"{_lmstudio_base_url()}/chat/completions",
            headers=_lmstudio_headers(),
            payload=payload,
        )
        choices = data.get("choices", []) if isinstance(data, dict) else []
        choice = choices[0] if choices and isinstance(choices[0], dict) else {}
        message = choice.get("message", {}) if isinstance(choice.get("message"), dict) else {}
        usage = data.get("usage", {}) if isinstance(data, dict) else {}
        _require_complete(choice.get("finish_reason"))
        return str(message.get("content", "")).strip(), _usage_from_counts(
            input_tokens=int(usage.get("prompt_tokens", 0) or 0),
            output_tokens=int(usage.get("completion_tokens", 0) or 0),
            total_tokens=int(usage.get("total_tokens", 0) or 0) or None,
            stop_reason=str(choice.get("finish_reason") or "") or None,
        )
    raise RuntimeError(f"Unsupported non-Anthropic model provider for {model!r}")


def build_anthropic_client() -> AnthropicClientProtocol:
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise RuntimeError("ANTHROPIC_API_KEY is not set")
    return Anthropic(api_key=api_key)


def build_messages_client(model: str) -> AnthropicClientProtocol:
    provider = infer_model_provider(model)
    if provider == "anthropic":
        return build_anthropic_client()
    if provider == "lmstudio":
        return OpenAICompatibleMessagesClient(
            base_url=_lmstudio_base_url(),
            headers=_lmstudio_headers(),
        )
    raise RuntimeError(
        f"{provider!r} models are supported only by JSON completion helpers such as /wiki/ask; "
        "use Anthropic or LM Studio for tool-using wiki flows."
    )


def _resolve_model(*env_keys: str, default: str) -> str:
    if infer_model_provider(None) == "lmstudio":
        local_model = os.getenv("WIKI_LMSTUDIO_MODEL") or os.getenv("LMSTUDIO_MODEL")
        if local_model:
            return local_model
    for key in env_keys:
        value = os.getenv(key)
        if value:
            return value
    return default


def resolve_answerer_model(model: str | None = None) -> str:
    return model or _resolve_model(
        "WIKI_ANSWERER_MODEL",
        "WIKI_LIBRARIAN_MODEL",
        default="claude-sonnet-5-5",
    )


def resolve_selector_model(model: str | None = None) -> str:
    return model or _resolve_model(
        "WIKI_CONTEXT_MODEL",
        "WIKI_LIBRARIAN_MODEL",
        default=DEFAULT_SELECTOR_MODEL,
    )


def _env_bool(name: str, default: bool = False) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


def _anthropic_thinking_args(enabled: bool) -> dict[str, Any]:
    if not enabled:
        return {}
    return {"thinking": {"type": "adaptive"}}


class AnthropicWikiLibrarian:
    def __init__(
        self,
        *,
        store: WikiStore,
        client: AnthropicClientProtocol | None = None,
        model: str | None = None,
        max_pages: int | None = None,
        max_tokens: int | None = None,
    ):
        self.store = store
        self.model = model or _resolve_model(
            "WIKI_POLICY_MODEL",
            "WIKI_LIBRARIAN_MODEL",
            default="claude-sonnet-4-6",
        )
        self.client = client or build_messages_client(self.model)
        self.max_pages = max_pages
        self.max_tokens = resolve_max_tokens(self.model, max_tokens, 4000)

    def _batch_read_pages(
        self,
        requested_page_names: list[str],
        *,
        pages_read: list[str],
        tool_trace: list[dict[str, Any]],
    ) -> str:
        return json.dumps(
            _read_pages_payload(
                store=self.store,
                requested_page_names=requested_page_names,
                max_pages=self.max_pages,
                pages_read=pages_read,
                tool_trace=tool_trace,
            ),
            ensure_ascii=False,
        )

    def run(self, payload: dict[str, Any]) -> LibrarianResult:
        librarian_started = time.perf_counter()
        index_content = self.store.read_page("index.md").content
        messages: list[dict[str, Any]] = [
            {
                "role": "user",
                "content": json.dumps(
                    {
                        "case": payload,
                        "wiki_index": index_content,
                    },
                    ensure_ascii=False,
                ),
            }
        ]
        pages_read: list[str] = []
        tool_trace: list[dict[str, Any]] = []
        usage_trace: list[dict[str, int | str | None]] = []
        timing_trace: list[dict[str, Any]] = []

        system = POLICY_PACK_SYSTEM_PROMPT
        if self.max_pages is not None:
            system += f"\n- You may read at most {self.max_pages} wiki pages total, including index.md.\n"
        stalled = False
        while True:
            llm_started = time.perf_counter()
            _log_prompt(
                "policy_pack",
                model=self.model,
                system=system,
                messages=messages,
                max_tokens=self.max_tokens,
            )
            response = self.client.messages.create(
                model=self.model,
                **_token_budget(self.max_tokens),
                system=system,
                tools=TOOLS,
                messages=messages,
            )
            llm_duration_ms = int((time.perf_counter() - llm_started) * 1000)
            timing_trace.append(
                {
                    "call_number": len(timing_trace) + 1,
                    "duration_ms": llm_duration_ms,
                    "stop_reason": _get_block_value(response, "stop_reason"),
                }
            )
            usage_trace.append(
                _usage_dict(
                    _get_block_value(response, "usage"),
                    stop_reason=_get_block_value(response, "stop_reason"),
                )
            )
            content = _get_block_value(response, "content", [])
            tool_uses = [block for block in content if _get_block_value(block, "type") == "tool_use"]
            _require_complete(_get_block_value(response, "stop_reason"), tool_use=bool(tool_uses))
            if not tool_uses:
                final_text = _response_text(content)
                data = _extract_json_payload(final_text)
                normalized_pages = [self.store.normalize_page_name(name) for name in pages_read]
                data["pages_used"] = list(dict.fromkeys(["index.md", *normalized_pages]))
                return LibrarianResult(
                    data=data,
                    tool_trace=tool_trace,
                    token_summary=_aggregate_usage(usage_trace, self.model),
                    timing_summary={
                        **_aggregate_timing(timing_trace),
                        "librarian_wall_time_ms": int(
                            (time.perf_counter() - librarian_started) * 1000
                        ),
                    },
                )

            messages.append(
                {
                    "role": "assistant",
                    "content": _to_message_blocks(content),
                }
            )

            previous_count = len(pages_read)
            tool_results: list[dict[str, Any]] = []
            for block in tool_uses:
                page_names = _get_block_value(block, "input", {}).get("page_names", [])
                if not isinstance(page_names, list):
                    page_names = [page_names]
                tool_output = self._batch_read_pages(
                    [str(name) for name in page_names],
                    pages_read=pages_read,
                    tool_trace=tool_trace,
                )
                tool_results.append(
                    {
                        "type": "tool_result",
                        "tool_use_id": _get_block_value(block, "id"),
                        "content": tool_output,
                    }
                )

            # Feed back a failed or duplicate request once so the model can correct it.
            if stalled and len(pages_read) == previous_count:
                raise RuntimeError("The wiki librarian repeatedly requested no new readable pages.")
            stalled = len(pages_read) == previous_count
            messages.append({"role": "user", "content": tool_results})


class AnthropicWikiPageSelector:
    def __init__(
        self,
        *,
        store: WikiStore,
        client: AnthropicClientProtocol | None = None,
        model: str | None = None,
        max_pages: int | None = None,
        max_tokens: int | None = None,
        reasoning_effort: str | None = None,
        catalog_scope: str = "coding",
    ):
        self.store = store
        self.model = model or _resolve_model(
            "WIKI_CONTEXT_MODEL",
            "WIKI_LIBRARIAN_MODEL",
            default="claude-sonnet-5",
        )
        self.client = client or build_messages_client(self.model)
        self.max_pages = max_pages
        self.max_tokens = resolve_max_tokens(self.model, max_tokens, 1500)
        self.reasoning_effort = reasoning_effort
        self.catalog_scope = catalog_scope

    def run(self, payload: dict[str, Any]) -> PageSelectionResult:
        selector_started = time.perf_counter()
        include_index = self.catalog_scope != "ask"
        selection_system_prompt = build_selection_system_prompt_for_store(
            store=self.store,
            additional_page_limit=_additional_pages(self.max_pages, include_index),
        )
        if infer_model_provider(self.model) == "anthropic":
            user_content: str | list[dict[str, Any]] = (
                build_cached_anthropic_selection_content(
                    store=self.store,
                    payload=payload,
                    scope=self.catalog_scope,
                )
            )
        else:
            user_content = build_selection_user_content(
                store=self.store,
                payload=payload,
                scope=self.catalog_scope,
            )
        messages = [{"role": "user", "content": user_content}]
        llm_started = time.perf_counter()
        _log_prompt(
            "context_pack",
            model=self.model,
            system=selection_system_prompt,
            messages=messages,
            max_tokens=self.max_tokens,
        )
        create_kwargs: dict[str, Any] = {
            "model": self.model,
            **_token_budget(self.max_tokens),
            "system": selection_system_prompt,
            "tools": TOOLS,
            "messages": messages,
        }
        if self.reasoning_effort and infer_model_provider(self.model) == "lmstudio":
            create_kwargs["reasoning_effort"] = self.reasoning_effort
        response = self.client.messages.create(**create_kwargs)
        llm_duration_ms = int((time.perf_counter() - llm_started) * 1000)
        timing_trace = [
            {
                "call_number": 1,
                "duration_ms": llm_duration_ms,
                "stop_reason": _get_block_value(response, "stop_reason"),
            }
        ]
        usage_trace = [
            _usage_dict(
                _get_block_value(response, "usage"),
                stop_reason=_get_block_value(response, "stop_reason"),
            )
        ]
        content = _get_block_value(response, "content", [])
        _require_complete(
            _get_block_value(response, "stop_reason"),
            tool_use=any(_get_block_value(block, "type") == "tool_use" for block in content),
        )
        selected_page_names = _selection_payload_from_response(content)
        pages_read: list[str] = []
        tool_trace: list[dict[str, Any]] = []
        _read_pages_payload(
            store=self.store,
            requested_page_names=selected_page_names,
            max_pages=self.max_pages,
            pages_read=pages_read,
            tool_trace=tool_trace,
            include_index=include_index,
        )
        return PageSelectionResult(
            pages_used=list(
                dict.fromkeys(["index.md", *pages_read] if include_index else pages_read)
            ),
            tool_trace=tool_trace,
            token_summary=_aggregate_usage(usage_trace, self.model),
            timing_summary={
                **_aggregate_timing(timing_trace),
                "selector_wall_time_ms": int((time.perf_counter() - selector_started) * 1000),
            },
        )


class JsonWikiPageSelector:
    def __init__(
        self,
        *,
        store: WikiStore,
        model: str,
        max_pages: int | None = None,
        max_tokens: int | None = None,
        reasoning_effort: str | None = None,
        catalog_scope: str = "coding",
    ):
        self.store = store
        self.model = model
        self.max_pages = max_pages
        self.max_tokens = resolve_max_tokens(self.model, max_tokens, 1500)
        self.reasoning_effort = reasoning_effort
        self.catalog_scope = catalog_scope

    def run(self, payload: dict[str, Any]) -> PageSelectionResult:
        selector_started = time.perf_counter()
        include_index = self.catalog_scope != "ask"
        selection_system_prompt = build_selection_system_prompt_for_store(
            store=self.store,
            additional_page_limit=_additional_pages(self.max_pages, include_index),
        )
        user_content = build_selection_user_content(
            store=self.store, payload=payload, scope=self.catalog_scope
        )
        llm_started = time.perf_counter()
        _log_prompt(
            "context_pack",
            model=self.model,
            system=selection_system_prompt,
            messages=[{"role": "user", "content": user_content}],
            max_tokens=self.max_tokens,
        )
        final_text, usage = _create_json_completion(
            model=self.model,
            system=selection_system_prompt,
            user_content=user_content,
            max_tokens=self.max_tokens,
            reasoning_effort=self.reasoning_effort,
        )
        llm_duration_ms = int((time.perf_counter() - llm_started) * 1000)
        data = _extract_json_payload(final_text)
        raw_page_names = data.get("page_names", [])
        if not isinstance(raw_page_names, list):
            raw_page_names = [raw_page_names]
        pages_read: list[str] = []
        tool_trace: list[dict[str, Any]] = []
        _read_pages_payload(
            store=self.store,
            requested_page_names=[str(name) for name in raw_page_names],
            max_pages=self.max_pages,
            pages_read=pages_read,
            tool_trace=tool_trace,
            include_index=include_index,
        )
        return PageSelectionResult(
            pages_used=list(
                dict.fromkeys(["index.md", *pages_read] if include_index else pages_read)
            ),
            tool_trace=tool_trace,
            token_summary=_aggregate_usage([usage], self.model),
            timing_summary={
                **_aggregate_timing(
                    [
                        {
                            "call_number": 1,
                            "duration_ms": llm_duration_ms,
                            "stop_reason": usage.get("stop_reason"),
                        }
                    ]
                ),
                "selector_wall_time_ms": int((time.perf_counter() - selector_started) * 1000),
            },
        )


class AnthropicFoodEx2Solver:
    def __init__(
        self,
        *,
        client: AnthropicClientProtocol | None = None,
        model: str | None = None,
        max_tokens: int | None = None,
    ):
        self.model = model or _resolve_model(
            "WIKI_SOLVER_MODEL",
            "WIKI_LIBRARIAN_MODEL",
            default="claude-sonnet-4-6",
        )
        self.client = client or build_messages_client(self.model)
        self.max_tokens = resolve_max_tokens(self.model, max_tokens, 2500)

    def run(self, payload: dict[str, Any]) -> SolverResult:
        solver_started = time.perf_counter()
        llm_started = time.perf_counter()
        messages = [
            {
                "role": "user",
                "content": json.dumps(payload, ensure_ascii=False),
            }
        ]
        _log_prompt(
            "solve",
            model=self.model,
            system=SOLVER_SYSTEM_PROMPT,
            messages=messages,
            max_tokens=self.max_tokens,
        )
        response = self.client.messages.create(
            model=self.model,
            **_token_budget(self.max_tokens),
            system=SOLVER_SYSTEM_PROMPT,
            messages=messages,
        )
        llm_duration_ms = int((time.perf_counter() - llm_started) * 1000)
        timing_trace = [
            {
                "call_number": 1,
                "duration_ms": llm_duration_ms,
                "stop_reason": _get_block_value(response, "stop_reason"),
            }
        ]
        usage_trace = [
            _usage_dict(
                _get_block_value(response, "usage"),
                stop_reason=_get_block_value(response, "stop_reason"),
            )
        ]
        _require_complete(_get_block_value(response, "stop_reason"))
        final_text = _response_text(_get_block_value(response, "content", []))
        data = _extract_json_payload(final_text)
        return SolverResult(
            data=data,
            token_summary=_aggregate_usage(usage_trace, self.model),
            timing_summary={
                **_aggregate_timing(timing_trace),
                "solver_wall_time_ms": int((time.perf_counter() - solver_started) * 1000),
            },
        )


class AnthropicFoodEx2Answerer:
    def __init__(
        self,
        *,
        client: AnthropicClientProtocol | None = None,
        model: str | None = None,
        max_tokens: int | None = None,
        reasoning_effort: str | None = None,
    ):
        self.model = resolve_answerer_model(model)
        self.client = client or build_messages_client(self.model)
        self._sonnet55 = self.model == "claude-sonnet-5-5" and infer_model_provider(self.model) == "anthropic"
        # Adaptive thinking and the final JSON share the output allowance.
        self.max_tokens = resolve_max_tokens(self.model, max_tokens, 8192 if self._sonnet55 else 2500)
        self._retry_default = (
            self._sonnet55 and max_tokens is None and "WIKI_ANTHROPIC_MAX_TOKENS" not in os.environ
        )
        self.reasoning_effort = reasoning_effort

    def run(self, *, question: str, pages: list[dict[str, Any]]) -> AnswerResult:
        answerer_started = time.perf_counter()
        messages = [
            {
                "role": "user",
                "content": json.dumps(
                    {
                        "question": question,
                        "pages": pages,
                    },
                    ensure_ascii=False,
                ),
            }
        ]
        create_kwargs: dict[str, Any] = {
            "model": self.model,
            **_token_budget(self.max_tokens),
            "system": ANSWERER_SYSTEM_PROMPT,
            "messages": messages,
        }
        if infer_model_provider(self.model) == "anthropic":
            create_kwargs["output_config"] = {
                "format": {
                    "type": "json_schema",
                    "schema": ANSWERER_OUTPUT_SCHEMA,
                }
            }
            if self.reasoning_effort:
                create_kwargs["output_config"]["effort"] = self.reasoning_effort
        if self.reasoning_effort and infer_model_provider(self.model) == "lmstudio":
            create_kwargs["reasoning_effort"] = self.reasoning_effort
        usages, timings = [], []
        for attempt in range(2):
            _log_prompt(
                "ask", model=self.model, system=ANSWERER_SYSTEM_PROMPT,
                messages=messages, max_tokens=create_kwargs.get("max_tokens"),
            )
            llm_started = time.perf_counter()
            response = self.client.messages.create(**create_kwargs)
            stop_reason = _get_block_value(response, "stop_reason")
            usages.append(_usage_dict(_get_block_value(response, "usage"), stop_reason=stop_reason))
            timings.append({
                "call_number": attempt + 1,
                "duration_ms": int((time.perf_counter() - llm_started) * 1000),
                "stop_reason": stop_reason,
            })
            if stop_reason != "max_tokens":
                _require_complete(stop_reason)
                break
            if not self._retry_default or attempt:
                raise RuntimeError("The answer exceeded its output limit. No partial answer was returned.")
            # Retry once for the default thinking budget only. Never raise a caller's limit.
            create_kwargs["max_tokens"] *= 2
        final_text = _response_text(_get_block_value(response, "content", []))
        data = _extract_json_payload(final_text)
        citations = data.get("citations", [])
        if not isinstance(citations, list):
            citations = []
        return AnswerResult(
            answer=str(data.get("answer", "")).strip(),
            citations=[str(citation) for citation in citations],
            token_summary=_aggregate_usage(usages, self.model),
            timing_summary={
                **_aggregate_timing(timings),
                "answerer_wall_time_ms": int((time.perf_counter() - answerer_started) * 1000),
            },
        )


class JsonFoodEx2Answerer:
    def __init__(
        self,
        *,
        model: str,
        max_tokens: int | None = None,
        reasoning_effort: str | None = None,
    ):
        self.model = model
        self.max_tokens = resolve_max_tokens(self.model, max_tokens, 2500)
        self.reasoning_effort = reasoning_effort

    def run(self, *, question: str, pages: list[dict[str, Any]]) -> AnswerResult:
        answerer_started = time.perf_counter()
        user_content = json.dumps(
            {
                "question": question,
                "pages": pages,
            },
            ensure_ascii=False,
        )
        llm_started = time.perf_counter()
        _log_prompt(
            "ask",
            model=self.model,
            system=ANSWERER_SYSTEM_PROMPT,
            messages=[{"role": "user", "content": user_content}],
            max_tokens=self.max_tokens,
        )
        final_text, usage = _create_json_completion(
            model=self.model,
            system=ANSWERER_SYSTEM_PROMPT,
            user_content=user_content,
            max_tokens=self.max_tokens,
            reasoning_effort=self.reasoning_effort,
        )
        llm_duration_ms = int((time.perf_counter() - llm_started) * 1000)
        data = _extract_json_payload(final_text)
        citations = data.get("citations", [])
        if not isinstance(citations, list):
            citations = []
        return AnswerResult(
            answer=str(data.get("answer", "")).strip(),
            citations=[str(citation) for citation in citations],
            token_summary=_aggregate_usage([usage], self.model),
            timing_summary={
                **_aggregate_timing(
                    [
                        {
                            "call_number": 1,
                            "duration_ms": llm_duration_ms,
                            "stop_reason": usage.get("stop_reason"),
                        }
                    ]
                ),
                "answerer_wall_time_ms": int((time.perf_counter() - answerer_started) * 1000),
            },
        )
