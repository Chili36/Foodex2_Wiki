from __future__ import annotations

import asyncio
import json
from pathlib import Path
from types import SimpleNamespace

import pytest

from scripts.wiki_ragas_eval import (
    build_endpoint_payload,
    case_question,
    deterministic_scores,
    estimated_budget,
    load_cases,
    response_contexts,
    score_with_ragas,
    summarize,
)


REPO_ROOT = Path(__file__).resolve().parent.parent


def test_load_cases_validates_and_filters_reviewed(tmp_path) -> None:
    path = tmp_path / "cases.json"
    path.write_text(
        json.dumps(
            {
                "version": 1,
                "cases": [
                    {"id": "DMT-001", "reviewed": True, "question": "Question one?"},
                    {"id": "DMT-002", "reviewed": False, "question": "Question two?"},
                ],
            }
        )
    )

    assert [case["id"] for case in load_cases(path, only_reviewed=True)] == [
        "DMT-001"
    ]


def test_load_cases_rejects_duplicate_ids(tmp_path) -> None:
    path = tmp_path / "cases.json"
    path.write_text(
        json.dumps(
            {
                "cases": [
                    {"id": "DMT-001", "question": "One?"},
                    {"id": "DMT-001", "question": "Two?"},
                ]
            }
        )
    )

    with pytest.raises(ValueError, match="duplicate case id"):
        load_cases(path)


def test_ontology_exception_cases_are_reviewed_and_loadable() -> None:
    cases = load_cases(
        REPO_ROOT / "evals" / "wiki-rag" / "ontology_exception_cases.json",
        only_reviewed=True,
    )

    assert [case["id"] for case in cases] == [
        "ONTOLOGY-DRY-001",
        "ONTOLOGY-DRY-002",
        "ONTOLOGY-DRY-003",
        "ONTOLOGY-DRY-004",
    ]
    assert all(case.get("reference_answer") for case in cases)


def test_additives_collection_year_cases_are_reviewed_and_loadable() -> None:
    cases = load_cases(
        REPO_ROOT / "evals" / "wiki-rag" / "additives_collection_year_cases.json",
        only_reviewed=True,
    )

    assert [case["id"] for case in cases] == [
        "ADDITIVES-F03-2026-001",
        "ADDITIVES-F03-2026-002",
    ]
    assert all(case.get("reference_answer") for case in cases)


def test_process_applicability_cases_are_reviewed_and_loadable() -> None:
    cases = load_cases(
        REPO_ROOT / "evals" / "wiki-rag" / "process_applicability_cases.json",
        only_reviewed=True,
    )

    assert [case["id"] for case in cases] == [
        "PROCESS-DIRECT-RAW-001",
        "PROCESS-DIRECT-RAW-002",
        "PROCESS-DIRECT-RAW-003",
    ]
    assert all(case.get("reference_answer") for case in cases)


def test_intended_use_cases_are_reviewed_and_loadable() -> None:
    cases = load_cases(
        REPO_ROOT / "evals" / "wiki-rag" / "intended_use_cases.json",
        only_reviewed=True,
    )

    assert [case["id"] for case in cases] == [
        "FACET-F24-001",
        "FACET-F24-002",
    ]
    assert all(case.get("reference_answer") for case in cases)


def test_build_ask_payload_holds_selector_fixed() -> None:
    payload = build_endpoint_payload(
        endpoint="ask",
        case={"question": "How should this be coded?"},
        answerer_model="lmstudio:gpt-oss-120b",
        selector_model="claude-sonnet-5",
        max_pages=7,
        rag_limit=9,
        rag_strategy="diverse_pages",
        use_graph_expansion=True,
    )

    assert payload == {
        "question": "How should this be coded?",
        "answerer_model": "lmstudio:gpt-oss-120b",
        "include_page_content": True,
        "selector_model": "claude-sonnet-5",
        "max_pages": 7,
        "use_graph_expansion": True,
    }


def test_build_payload_uses_explicit_request_question() -> None:
    payload = build_endpoint_payload(
        endpoint="ask-rag",
        case={
            "question": "Anything I should think about when reporting grapes?",
            "request_question": (
                "Anything I should think about when reporting grapes? "
                "Reporting domain: pesticides."
            ),
        },
        answerer_model="model-a",
        selector_model="claude-sonnet-5",
        max_pages=7,
        rag_limit=7,
        rag_strategy="diverse_pages",
        use_graph_expansion=True,
    )

    assert payload["question"].endswith("Reporting domain: pesticides.")


def test_case_question_matches_endpoint_question() -> None:
    case = {
        "question": "Anything I should think about when reporting grapes?",
        "request_question": (
            "Anything I should think about when reporting grapes? "
            "Reporting domain: pesticides."
        ),
    }

    assert case_question(case) == case["request_question"]


def test_ragas_scores_the_exact_endpoint_question(monkeypatch) -> None:
    from ragas.metrics import collections

    calls: list[dict[str, object]] = []
    judge = object()

    class FakeFaithfulness:
        def __init__(self, *, llm: object) -> None:
            assert llm is judge

        async def ascore(self, **kwargs: object) -> SimpleNamespace:
            calls.append(kwargs)
            return SimpleNamespace(value=1.0, reason="grounded")

    monkeypatch.setattr(collections, "Faithfulness", FakeFaithfulness)
    case = {
        "question": "Anything I should think about when reporting grapes?",
        "request_question": (
            "Anything I should think about when reporting grapes? "
            "Reporting domain: pesticides."
        ),
    }
    response = {
        "answer": "Use the pesticides reporting overlay.",
        "pages": [{"page_name": "pesticides-foodex2.md", "content": "Evidence"}],
    }

    result = asyncio.run(
        score_with_ragas(
            case=case,
            response=response,
            metric_names=["faithfulness"],
            judge_llm=judge,
        )
    )

    assert result["faithfulness"]["score"] == 1.0
    assert calls[0]["user_input"] == case["request_question"]


def test_build_ask_rag_payload_uses_same_answerer() -> None:
    payload = build_endpoint_payload(
        endpoint="ask-rag",
        case={"question": "How should this be coded?"},
        answerer_model="lmstudio:gpt-oss-120b",
        selector_model="claude-sonnet-5",
        max_pages=7,
        rag_limit=9,
        rag_strategy="diverse_pages",
        use_graph_expansion=True,
    )

    assert payload == {
        "question": "How should this be coded?",
        "answerer_model": "lmstudio:gpt-oss-120b",
        "include_page_content": True,
        "retrieval_mode": "wiki",
        "retrieval_strategy": "diverse_pages",
        "limit": 9,
    }


def test_response_contexts_uses_content_then_summary() -> None:
    response = {
        "pages": [
            {"page_name": "one.md", "content": "Full content", "summary": "ignored"},
            {"page_name": "two.md", "content": None, "summary": "Summary only"},
            {"page_name": "three.md", "content": None, "summary": None},
        ]
    }

    assert response_contexts(response) == [
        "Page: one.md\nFull content",
        "Page: two.md\nSummary only",
    ]


def test_deterministic_scores_page_and_answer_assertions() -> None:
    case = {
        "reference_pages": ["base.md", "facets.md"],
        "must_not_pages": ["maintenance-*"],
        "required_answer_terms": ["minor ingredient"],
        "forbidden_answer_terms": ["always prohibited"],
    }
    response = {
        "pages_used": ["base.md", "maintenance-2024.md"],
        "answer": "F04 may describe a minor ingredient.",
    }

    scores = deterministic_scores(case, response)

    assert scores["reference_page_precision"] == 0.5
    assert scores["reference_page_recall"] == 0.5
    assert scores["missing_reference_pages"] == ["facets.md"]
    assert scores["prohibited_page_hits"] == ["maintenance-2024.md"]
    assert scores["deterministic_answer_pass"] is True
    assert scores["prohibited_page_pass"] is False


def test_deterministic_scores_do_not_auto_pass_unlabelled_case() -> None:
    scores = deterministic_scores(
        {
            "reference_pages": [],
            "must_not_pages": [],
            "required_answer_terms": [],
            "forbidden_answer_terms": [],
        },
        {"pages_used": ["anything.md"], "answer": "Anything"},
    )

    assert "deterministic_answer_pass" not in scores
    assert "prohibited_page_pass" not in scores


def test_estimated_budget_is_full_endpoint_model_matrix() -> None:
    assert estimated_budget(10, 2, 3, 2, 2) == {
        "cases": 10,
        "endpoint_variants": 2,
        "answerer_models": 3,
        "repeats": 2,
        "estimated_endpoint_calls": 120,
        "estimated_ragas_metric_invocations": 240,
    }


def test_summarize_keeps_endpoint_and_model_separate() -> None:
    rows = [
        {
            "endpoint": "ask",
            "answerer_model": "model-a",
            "status_code": 200,
            "elapsed_ms": 100,
            "deterministic": {
                "reference_page_recall": 1.0,
                "deterministic_answer_pass": True,
            },
            "ragas": {"faithfulness": {"score": 0.8}},
        },
        {
            "endpoint": "ask",
            "answerer_model": "model-a",
            "status_code": 500,
            "elapsed_ms": 10,
            "deterministic": {},
            "ragas": {},
        },
        {
            "endpoint": "ask-rag",
            "answerer_model": "model-a",
            "status_code": 200,
            "elapsed_ms": 200,
            "deterministic": {
                "reference_page_recall": 0.5,
                "deterministic_answer_pass": False,
            },
            "ragas": {"faithfulness": {"score": 1.0}},
        },
    ]

    summaries = summarize(rows)
    ask = next(item for item in summaries if item["endpoint"] == "ask")
    ask_rag = next(item for item in summaries if item["endpoint"] == "ask-rag")

    assert ask["success_rate"] == 0.5
    assert ask["mean_reference_page_recall"] == 1.0
    assert ask["mean_ragas_faithfulness"] == 0.8
    assert ask_rag["mean_reference_page_recall"] == 0.5
    assert ask_rag["mean_deterministic_answer_pass"] == 0.0


def test_noskeleton_variant_posts_to_ask_rag_with_skeleton_disabled() -> None:
    from scripts import wiki_ragas_eval as module

    payload = module.build_endpoint_payload(
        endpoint="ask-rag-noskeleton",
        case={"id": "X", "question": "Q?"},
        answerer_model="m",
        selector_model="s",
        max_pages=7,
        rag_limit=7,
        rag_strategy="legacy_topk",
        use_graph_expansion=False,
    )
    assert payload["apply_selection_skeleton"] is False
    assert payload["retrieval_strategy"] == "legacy_topk"
    assert module.endpoint_path("ask-rag-noskeleton") == "ask-rag"


def test_domain_variants_differ_only_in_overlay_hydration() -> None:
    from scripts import wiki_ragas_eval as module

    def payload(endpoint: str, domain: str) -> dict:
        return module.build_endpoint_payload(
            endpoint=endpoint,
            case={"id": "X", "question": "Q?", "domain": domain},
            answerer_model="m",
            selector_model="s",
            max_pages=7,
            rag_limit=7,
            rag_strategy="legacy_topk",
            use_graph_expansion=False,
        )

    domain, overlay = payload("ask-rag-domain", "additives"), payload("ask-rag-overlay", "additives")
    assert domain["reporting_domain"] == overlay["reporting_domain"] == "additives"
    assert overlay.pop("hydrate_domain_overlay") is True
    assert domain.pop("hydrate_domain_overlay") is False
    assert domain == overlay
    assert not any(key.startswith("_") for key in domain)
    # Cases labelled "none" name no reporting domain.
    assert "reporting_domain" not in payload("ask-rag-overlay", "none")
    assert module.endpoint_path("ask-rag-overlay") == "ask-rag"
