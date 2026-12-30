from __future__ import annotations

import pytest

import csv
import json
import re
from pathlib import Path

import wiki_api.librarian as librarian_module
from wiki_api.librarian import (
    ANSWERER_OUTPUT_SCHEMA,
    AnthropicFoodEx2Answerer,
    AnthropicFoodEx2Solver,
    AnthropicWikiLibrarian,
    AnthropicWikiPageSelector,
    JsonWikiPageSelector,
    OpenAICompatibleMessagesClient,
    build_cached_anthropic_selection_content,
    build_selection_system_prompt,
    build_selection_user_content,
    infer_model_provider,
    resolve_answerer_model,
)
from wiki_api.selection_policy import load_selector_guidance
from wiki_api.wiki_store import WikiStore

REPO_ROOT = Path(__file__).resolve().parent.parent
WIKILINK_RE = re.compile(r"\[\[([^\]]+)\]\]")


def _response(*, stop_reason: str, content: list[dict[str, object]], input_tokens: int, output_tokens: int):
    return {
        "stop_reason": stop_reason,
        "content": content,
        "usage": {
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "cache_creation_input_tokens": 0,
            "cache_read_input_tokens": 0,
        },
    }


class FakeMessages:
    def __init__(self, responses: list[dict[str, object]]) -> None:
        self._responses = responses
        self.calls: list[dict[str, object]] = []

    def create(self, **kwargs: object) -> dict[str, object]:
        self.calls.append(kwargs)
        return self._responses[len(self.calls) - 1]


class FakeAnthropicClient:
    def __init__(self, responses: list[dict[str, object]]) -> None:
        self.messages = FakeMessages(responses)


def _store() -> WikiStore:
    return WikiStore(REPO_ROOT)


def test_infer_model_provider_for_ask_overrides() -> None:
    assert infer_model_provider("claude-haiku-4-5") == "anthropic"
    assert infer_model_provider("gemini-3.5-flash") == "gemini"
    assert infer_model_provider("gpt-5.4-mini") == "openai"
    assert infer_model_provider("lmstudio:qwen2.5") == "lmstudio"
    assert infer_model_provider(None) == "anthropic"


def test_answerer_builtin_default_is_sonnet_55(monkeypatch) -> None:
    monkeypatch.delenv("WIKI_ANSWERER_MODEL", raising=False)
    monkeypatch.delenv("WIKI_LIBRARIAN_MODEL", raising=False)
    monkeypatch.delenv("WIKI_LLM_PROVIDER", raising=False)
    monkeypatch.delenv("WIKI_LMSTUDIO_MODEL", raising=False)
    monkeypatch.delenv("LMSTUDIO_MODEL", raising=False)

    assert resolve_answerer_model() == "claude-sonnet-5-5"


def test_anthropic_answerer_enforces_structured_output() -> None:
    client = FakeAnthropicClient(
        [
            _response(
                stop_reason="end_turn",
                content=[
                    {
                        "type": "text",
                        "text": json.dumps(
                            {
                                "answer": "Use the evidence.",
                                "citations": ["base-term-selection.md"],
                            }
                        ),
                    }
                ],
                input_tokens=100,
                output_tokens=25,
            )
        ]
    )
    answerer = AnthropicFoodEx2Answerer(
        client=client,
        model="claude-sonnet-5",
    )

    result = answerer.run(
        question="What should I consider?",
        pages=[
            {
                "page_name": "base-term-selection.md",
                "content": "Choose the food type first.",
            }
        ],
    )

    assert result.answer == "Use the evidence."
    assert client.messages.calls[0]["output_config"] == {
        "format": {
            "type": "json_schema",
            "schema": ANSWERER_OUTPUT_SCHEMA,
        }
    }


def test_global_lmstudio_provider_overrides_model_inference(monkeypatch) -> None:
    monkeypatch.setenv("WIKI_LLM_PROVIDER", "lmstudio")

    assert infer_model_provider("claude-sonnet-4-6") == "lmstudio"
    assert infer_model_provider(None) == "lmstudio"


def test_librarian_batches_page_reads() -> None:
    final_payload = {
        "pages_used": ["ignored-by-wrapper"],
        "query_classification": {
            "food_type": "composite",
            "domain": "general_food",
            "signals": ["packaging"],
        },
        "candidate_focus": {"promising_codes": ["A044C"], "rejected_patterns": []},
        "policy_pack": {
            "base_term_rules": ["Use a composite base term."],
            "facet_rules": ["Use packaging facets when explicit."],
            "validation_rules": [],
            "domain_rules": [],
            "construction_rules": [],
            "open_questions": [],
            "wiki_gaps": [],
        },
    }
    client = FakeAnthropicClient(
        [
            _response(
                stop_reason="tool_use",
                content=[
                    {
                        "type": "tool_use",
                        "id": "tool_1",
                        "name": "read_wiki_pages",
                        "input": {
                            "page_names": [
                                "base-term-selection.md",
                                "packaging-facets.md",
                            ]
                        },
                    }
                ],
                input_tokens=100,
                output_tokens=25,
            ),
            _response(
                stop_reason="end_turn",
                content=[{"type": "text", "text": json.dumps(final_payload)}],
                input_tokens=150,
                output_tokens=75,
            ),
        ]
    )

    librarian = AnthropicWikiLibrarian(store=_store(), client=client, model="fake-model", max_pages=6)
    result = librarian.run(
        {
            "search_term": "Tomato basil and garlic sauce in a glass jar",
            "deconstructed_query": {},
            "candidates": [],
            "context": {},
        }
    )

    assert result.data["pages_used"] == [
        "index.md",
        "base-term-selection.md",
        "packaging-facets.md",
    ]
    assert len(result.tool_trace) == 2
    assert result.token_summary["calls"] == 2

    first_call_content = client.messages.calls[0]["messages"][0]["content"]
    assert isinstance(first_call_content, str)
    first_call_payload = json.loads(first_call_content)
    assert "wiki_index" in first_call_payload
    assert "case" in first_call_payload

    second_call_tool_result = client.messages.calls[1]["messages"][-1]["content"][0]["content"]
    tool_result_payload = json.loads(second_call_tool_result)
    assert [page["page_name"] for page in tool_result_payload["pages"]] == [
        "base-term-selection.md",
        "packaging-facets.md",
    ]
    assert tool_result_payload["skipped"] == []
    assert tool_result_payload["errors"] == []


def test_librarian_respects_total_page_cap_with_preloaded_index() -> None:
    final_payload = {
        "pages_used": [],
        "query_classification": {
            "food_type": "composite",
            "domain": "general_food",
            "signals": [],
        },
        "candidate_focus": {"promising_codes": [], "rejected_patterns": []},
        "policy_pack": {
            "base_term_rules": [],
            "facet_rules": [],
            "validation_rules": [],
            "domain_rules": [],
            "construction_rules": [],
            "open_questions": [],
            "wiki_gaps": [],
        },
    }
    client = FakeAnthropicClient(
        [
            _response(
                stop_reason="tool_use",
                content=[
                    {
                        "type": "tool_use",
                        "id": "tool_1",
                        "name": "read_wiki_pages",
                        "input": {
                            "page_names": [
                                "base-term-selection.md",
                                "packaging-facets.md",
                            ]
                        },
                    }
                ],
                input_tokens=100,
                output_tokens=25,
            ),
            _response(
                stop_reason="end_turn",
                content=[{"type": "text", "text": json.dumps(final_payload)}],
                input_tokens=150,
                output_tokens=75,
            ),
        ]
    )

    librarian = AnthropicWikiLibrarian(store=_store(), client=client, model="fake-model", max_pages=2)
    result = librarian.run(
        {
            "search_term": "test",
            "deconstructed_query": {},
            "candidates": [],
            "context": {},
        }
    )

    assert result.data["pages_used"] == ["index.md", "base-term-selection.md"]

    second_call_tool_result = client.messages.calls[1]["messages"][-1]["content"][0]["content"]
    tool_result_payload = json.loads(second_call_tool_result)
    assert [page["page_name"] for page in tool_result_payload["pages"]] == [
        "base-term-selection.md"
    ]
    assert tool_result_payload["skipped"] == [
        {
            "page_name": "packaging-facets.md",
            "reason": "page_limit_exceeded",
            "limit": 2,
        }
    ]


def test_page_selector_returns_pages_without_policy_synthesis_turn() -> None:
    client = FakeAnthropicClient(
        [
            _response(
                stop_reason="tool_use",
                content=[
                    {
                        "type": "tool_use",
                        "id": "tool_1",
                        "name": "read_wiki_pages",
                        "input": {
                            "page_names": [
                                "base-term-selection.md",
                                "packaging-facets.md",
                            ]
                        },
                    }
                ],
                input_tokens=100,
                output_tokens=25,
            )
        ]
    )

    selector = AnthropicWikiPageSelector(store=_store(), client=client, model="fake-model", max_pages=6)
    result = selector.run(
        {
            "search_term": "Tomato basil and garlic sauce in a glass jar",
            "deconstructed_query": {},
            "candidates": [],
            "context": {},
        }
    )

    assert result.pages_used == [
        "index.md",
        "base-term-selection.md",
        "packaging-facets.md",
    ]
    assert len(result.tool_trace) == 2
    assert result.token_summary["calls"] == 1
    assert len(client.messages.calls) == 1


def test_page_selector_accepts_direct_json_page_names_without_tool() -> None:
    client = FakeAnthropicClient(
        [
            _response(
                stop_reason="end_turn",
                content=[
                    {
                        "type": "text",
                        "text": json.dumps(
                            {"page_names": ["base-term-selection.md", "packaging-facets.md"]}
                        ),
                    }
                ],
                input_tokens=100,
                output_tokens=25,
            )
        ]
    )

    selector = AnthropicWikiPageSelector(store=_store(), client=client, model="fake-model", max_pages=6)
    result = selector.run(
        {
            "search_term": "test",
            "deconstructed_query": {},
            "candidates": [],
            "context": {},
        }
    )

    assert result.pages_used == [
        "index.md",
        "base-term-selection.md",
        "packaging-facets.md",
    ]
    assert result.token_summary["calls"] == 1


def test_page_selector_ask_scope_uses_full_budget_without_index() -> None:
    client = FakeAnthropicClient(
        [
            _response(
                stop_reason="tool_use",
                content=[
                    {
                        "type": "tool_use",
                        "id": "tool_1",
                        "name": "read_wiki_pages",
                        "input": {
                            "page_names": [
                                "base-term-selection.md",
                                "packaging-facets.md",
                            ]
                        },
                    }
                ],
                input_tokens=100,
                output_tokens=25,
            )
        ]
    )
    selector = AnthropicWikiPageSelector(
        store=_store(),
        client=client,
        model="fake-model",
        max_pages=2,
        catalog_scope="ask",
    )

    result = selector.run(
        {
            "search_term": "test",
            "deconstructed_query": {},
            "candidates": [],
            "context": {},
        }
    )

    assert result.pages_used == [
        "base-term-selection.md",
        "packaging-facets.md",
    ]
    assert "at most 2 additional wiki pages" in client.messages.calls[0]["system"]


def test_build_selection_system_prompt_embeds_selector_guidance() -> None:
    store = _store()
    guidance = load_selector_guidance(store)

    system_prompt = build_selection_system_prompt(
        additional_page_limit=6, selector_guidance=guidance
    )

    assert "Reading The Candidate List" in system_prompt
    assert "Completeness Rubric" in system_prompt
    assert guidance in system_prompt


def test_build_selection_user_content_uses_selector_catalog_not_wiki_index() -> None:
    store = _store()
    payload = {
        "search_term": "test",
        "deconstructed_query": {},
        "candidates": [],
        "context": {},
    }

    user_content = build_selection_user_content(store=store, payload=payload)
    data = json.loads(user_content)

    assert "wiki_index" not in data
    assert data["case"] == payload
    assert "- base-term-selection.md — " in data["selector_catalog"]


def test_build_selection_user_content_default_scope_is_coding() -> None:
    store = _store()
    payload = {"search_term": "test", "deconstructed_query": {}, "candidates": [], "context": {}}

    default_content = build_selection_user_content(store=store, payload=payload)
    coding_content = build_selection_user_content(store=store, payload=payload, scope="coding")

    assert default_content == coding_content


def test_build_selection_user_content_ask_scope_includes_maintenance() -> None:
    store = _store()
    payload = {"search_term": "test", "deconstructed_query": {}, "candidates": [], "context": {}}

    user_content = build_selection_user_content(store=store, payload=payload, scope="ask")
    data = json.loads(user_content)

    assert "maintenance-2024.md" in data["selector_catalog"]


def test_build_selection_user_content_coding_scope_excludes_maintenance_and_runtime_rules() -> None:
    store = _store()
    payload = {"search_term": "test", "deconstructed_query": {}, "candidates": [], "context": {}}

    user_content = build_selection_user_content(store=store, payload=payload, scope="coding")
    data = json.loads(user_content)

    assert "maintenance-2024.md" not in data["selector_catalog"]
    assert "RUNTIME_RULES.md" not in data["selector_catalog"]


def test_cached_anthropic_selection_content_keeps_case_after_cache_breakpoint() -> None:
    payload = {
        "search_term": "test",
        "deconstructed_query": {},
        "candidates": [],
        "context": {},
    }

    content = build_cached_anthropic_selection_content(
        store=_store(), payload=payload
    )

    assert len(content) == 2
    assert content[0]["cache_control"] == {"type": "ephemeral"}
    assert json.loads(content[0]["text"])["selector_catalog"]
    assert json.loads(content[1]["text"]) == {"case": payload}
    assert "cache_control" not in content[1]


def test_anthropic_selector_prompt_carries_guidance_and_catalog() -> None:
    client = FakeAnthropicClient(
        [
            _response(
                stop_reason="end_turn",
                content=[{"type": "text", "text": json.dumps({"page_names": []})}],
                input_tokens=100,
                output_tokens=25,
            )
        ]
    )

    selector = AnthropicWikiPageSelector(store=_store(), client=client, model="fake-model", max_pages=6)
    selector.run(
        {
            "search_term": "test",
            "deconstructed_query": {},
            "candidates": [],
            "context": {},
        }
    )

    call = client.messages.calls[0]
    assert "Reading The Candidate List" in call["system"]

    user_content = call["messages"][0]["content"]
    assert isinstance(user_content, list)
    catalog_payload = json.loads(user_content[0]["text"])
    case_payload = json.loads(user_content[1]["text"])
    assert user_content[0]["cache_control"] == {"type": "ephemeral"}
    assert "wiki_index" not in catalog_payload
    assert "- base-term-selection.md — " in catalog_payload["selector_catalog"]
    assert case_payload["case"]["search_term"] == "test"


def test_anthropic_selector_ask_scope_includes_maintenance_pages() -> None:
    client = FakeAnthropicClient(
        [
            _response(
                stop_reason="end_turn",
                content=[{"type": "text", "text": json.dumps({"page_names": []})}],
                input_tokens=100,
                output_tokens=25,
            )
        ]
    )

    selector = AnthropicWikiPageSelector(
        store=_store(),
        client=client,
        model="fake-model",
        max_pages=6,
        catalog_scope="ask",
    )
    selector.run(
        {
            "search_term": "test",
            "deconstructed_query": {},
            "candidates": [],
            "context": {},
        }
    )

    user_content = client.messages.calls[0]["messages"][0]["content"]
    catalog_payload = json.loads(user_content[0]["text"])
    assert "maintenance-2024.md" in catalog_payload["selector_catalog"]
    assert "RUNTIME_RULES.md" in catalog_payload["selector_catalog"]


def test_anthropic_selector_default_catalog_scope_is_coding() -> None:
    client = FakeAnthropicClient(
        [
            _response(
                stop_reason="end_turn",
                content=[{"type": "text", "text": json.dumps({"page_names": []})}],
                input_tokens=100,
                output_tokens=25,
            )
        ]
    )

    selector = AnthropicWikiPageSelector(store=_store(), client=client, model="fake-model", max_pages=6)
    assert selector.catalog_scope == "coding"
    selector.run(
        {
            "search_term": "test",
            "deconstructed_query": {},
            "candidates": [],
            "context": {},
        }
    )

    user_content = client.messages.calls[0]["messages"][0]["content"]
    catalog_payload = json.loads(user_content[0]["text"])
    assert "maintenance-2024.md" not in catalog_payload["selector_catalog"]
    assert "RUNTIME_RULES.md" not in catalog_payload["selector_catalog"]


def test_json_selector_prompt_carries_guidance_and_catalog(monkeypatch) -> None:
    captured: dict[str, object] = {}

    def fake_create_json_completion(
        *, model, system, user_content, max_tokens, reasoning_effort=None
    ):
        captured["system"] = system
        captured["user_content"] = user_content
        return json.dumps({"page_names": []}), {
            "stop_reason": "end_turn",
            "input_tokens": 10,
            "output_tokens": 5,
            "cache_creation_input_tokens": 0,
            "cache_read_input_tokens": 0,
            "total_tracked_tokens": 15,
        }

    monkeypatch.setattr(
        librarian_module, "_create_json_completion", fake_create_json_completion
    )

    selector = JsonWikiPageSelector(store=_store(), model="fake-model", max_pages=6)
    selector.run(
        {
            "search_term": "test",
            "deconstructed_query": {},
            "candidates": [],
            "context": {},
        }
    )

    assert "Reading The Candidate List" in captured["system"]
    user_payload = json.loads(captured["user_content"])
    assert "wiki_index" not in user_payload
    assert "- base-term-selection.md — " in user_payload["selector_catalog"]


def test_json_selector_ask_scope_includes_maintenance_pages(monkeypatch) -> None:
    captured: dict[str, object] = {}

    def fake_create_json_completion(
        *, model, system, user_content, max_tokens, reasoning_effort=None
    ):
        captured["system"] = system
        captured["user_content"] = user_content
        return json.dumps(
            {"page_names": ["base-term-selection.md", "packaging-facets.md"]}
        ), {
            "stop_reason": "end_turn",
            "input_tokens": 10,
            "output_tokens": 5,
            "cache_creation_input_tokens": 0,
            "cache_read_input_tokens": 0,
            "total_tracked_tokens": 15,
        }

    monkeypatch.setattr(
        librarian_module, "_create_json_completion", fake_create_json_completion
    )

    selector = JsonWikiPageSelector(
        store=_store(), model="fake-model", max_pages=2, catalog_scope="ask"
    )
    result = selector.run(
        {
            "search_term": "test",
            "deconstructed_query": {},
            "candidates": [],
            "context": {},
        }
    )

    user_payload = json.loads(captured["user_content"])
    assert "maintenance-2024.md" in user_payload["selector_catalog"]
    assert "RUNTIME_RULES.md" in user_payload["selector_catalog"]
    assert "at most 2 additional wiki pages" in captured["system"]
    assert result.pages_used == [
        "base-term-selection.md",
        "packaging-facets.md",
    ]


def test_librarian_prefers_policy_model_env(monkeypatch) -> None:
    monkeypatch.setenv("WIKI_LIBRARIAN_MODEL", "shared-model")
    monkeypatch.setenv("WIKI_POLICY_MODEL", "policy-model")
    client = FakeAnthropicClient([])

    librarian = AnthropicWikiLibrarian(store=_store(), client=client)

    assert librarian.model == "policy-model"


def test_selector_falls_back_to_shared_model_env(monkeypatch) -> None:
    monkeypatch.delenv("WIKI_CONTEXT_MODEL", raising=False)
    monkeypatch.setenv("WIKI_LIBRARIAN_MODEL", "shared-model")
    client = FakeAnthropicClient([])

    selector = AnthropicWikiPageSelector(store=_store(), client=client)

    assert selector.model == "shared-model"


def test_lmstudio_global_model_is_used_for_runtime_components(monkeypatch) -> None:
    monkeypatch.setenv("WIKI_LLM_PROVIDER", "lmstudio")
    monkeypatch.setenv("WIKI_LMSTUDIO_MODEL", "local-foodex-model")
    monkeypatch.setenv("WIKI_LIBRARIAN_MODEL", "claude-sonnet-4-6")
    client = FakeAnthropicClient([])

    selector = AnthropicWikiPageSelector(store=_store(), client=client)

    assert selector.model == "local-foodex-model"


def test_lmstudio_openai_compatible_client_maps_tool_calls(monkeypatch) -> None:
    calls: list[dict[str, object]] = []

    def fake_http_post_json(**kwargs: object) -> dict[str, object]:
        calls.append(kwargs)
        return {
            "choices": [
                {
                    "finish_reason": "tool_calls",
                    "message": {
                        "tool_calls": [
                            {
                                "id": "call_1",
                                "type": "function",
                                "function": {
                                    "name": "read_wiki_pages",
                                    "arguments": json.dumps(
                                        {"page_names": ["base-term-selection.md"]}
                                    ),
                                },
                            }
                        ]
                    },
                }
            ],
            "usage": {"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15},
        }

    monkeypatch.setattr(librarian_module, "_http_post_json", fake_http_post_json)
    client = OpenAICompatibleMessagesClient(base_url="http://127.0.0.1:1234/v1")

    response = client.messages.create(
        model="lmstudio:local-model",
        max_tokens=100,
        reasoning_effort="high",
        system="system text",
        tools=[
            {
                "name": "read_wiki_pages",
                "description": "Read pages.",
                "input_schema": {"type": "object", "properties": {}},
            }
        ],
        messages=[{"role": "user", "content": "Pick pages."}],
    )

    assert calls[0]["url"] == "http://127.0.0.1:1234/v1/chat/completions"
    payload = calls[0]["payload"]
    assert payload["model"] == "local-model"
    assert payload["reasoning_effort"] == "high"
    assert payload["messages"][0] == {"role": "system", "content": "system text"}
    assert payload["tools"][0]["function"]["name"] == "read_wiki_pages"
    assert response["stop_reason"] == "tool_use"
    assert response["content"][0]["input"] == {"page_names": ["base-term-selection.md"]}


def test_runtime_components_use_role_specific_defaults(monkeypatch) -> None:
    for name in (
        "WIKI_CONTEXT_MODEL",
        "WIKI_ANSWERER_MODEL",
        "WIKI_LIBRARIAN_MODEL",
    ):
        monkeypatch.delenv(name, raising=False)
    client = FakeAnthropicClient([])

    selector = AnthropicWikiPageSelector(store=_store(), client=client)
    answerer = AnthropicFoodEx2Answerer(client=client)

    assert selector.model == "claude-sonnet-5"
    assert answerer.model == "claude-sonnet-5-5"


def test_store_extracts_guiding_principles_from_index() -> None:
    principles = _store().guiding_principles()

    assert len(principles) >= 4
    assert any("top-down" in principle for principle in principles)


@pytest.mark.content
def test_store_cleans_page_content_for_model() -> None:
    store = _store()
    page = store.read_page("base-term-selection.md")
    cleaned = store.clean_content_for_model(page)

    assert cleaned.startswith("# Base Term Selection")
    assert "<!-- Source:" not in cleaned
    assert "(EFSA guidance p42; Training p5)" in cleaned

    vmpr_page = store.read_page("vmpr-legislative-mapping.md")
    vmpr_cleaned = store.clean_content_for_model(vmpr_page)
    assert "(VMPR mapping p3-6)" in vmpr_cleaned
    assert "(VMPR mapping p4)" in vmpr_cleaned


def test_store_catalog_pages_have_summaries_and_categories() -> None:
    store = _store()
    pages = store.catalog()

    assert [page.name for page in pages if not page.summary] == []
    assert [page.name for page in pages if store.page_category(page.name) == "unknown"] == []


def test_served_wikilinks_are_extensionless() -> None:
    store = _store()
    offenders: list[str] = []
    for page in store.catalog():
        references = [*page.related, *WIKILINK_RE.findall(page.body)]
        for reference in references:
            target = reference.strip()
            if target.startswith("[[") and target.endswith("]]"):
                target = target[2:-2]
            target = target.split("|", 1)[0].split("#", 1)[0].strip()
            if target.endswith(".md"):
                offenders.append(f"{page.name}: {target}")

    assert offenders == []


def test_store_projects_context_pack_content_for_runtime_prompts() -> None:
    store = _store()
    page = store.read_page("RUNTIME_RULES.md")
    projected = store.prompt_content_for_context_pack(page)

    assert projected is not None
    assert "## Core Decision Order" in projected
    assert "# Runtime Rules" in projected
    assert "compact prompt-facing rules file" in projected
    assert "Use it as the always-on runtime layer" in projected
    assert "## Supporting Pages By Signal" in projected


@pytest.mark.content
def test_context_pack_projection_preserves_examples_and_large_reference_catalogs() -> None:
    store = _store()
    process_page = store.read_page("process-facets.md")
    projected_process = store.prompt_content_for_context_pack(process_page)

    assert projected_process is not None
    assert "## Rule Of Use" in projected_process
    assert "## Worked Examples" in projected_process
    projected_reference = store.prompt_content_for_context_pack(
        store.read_page("process-descriptor-reference.md")
    )
    assert "## Appendix A2 Codes" in projected_reference
    assert "A07KT portioning" in projected_reference

    base_page = store.read_page("base-term-selection.md")
    projected_base = store.prompt_content_for_context_pack(base_page)
    assert projected_base is not None
    assert "## Worked Examples" in projected_base
    assert "mixed vegetable salad" in projected_base
    projected_status = store.prompt_content_for_context_pack(
        store.read_page("processing-status.md")
    )
    assert "## Marketed-Dry Plant Exception" in projected_status
    assert "spices and herbal infusion materials remain raw commodities" in projected_status
    assert "`A04KK` is scoped to *Camellia sinensis*" in projected_status
    projected_missing = store.prompt_content_for_context_pack(
        store.read_page("missing-terms-and-generic-fallback.md")
    )
    assert "kangaroo fresh fat tissue" in projected_missing

    facet_page = store.read_page("facet-coding-rules.md")
    projected_facet = store.prompt_content_for_context_pack(facet_page)
    assert projected_facet is not None
    assert "## Facet Category Reference" in projected_facet
    assert "`F21` | Production method or growing condition" in projected_facet
    assert "under-glass growing" in projected_facet
    assert "## Worked Examples" in projected_facet


@pytest.mark.content
def test_domoic_acid_scallops_lookup_is_prompt_ready() -> None:
    store = _store()
    page = store.read_page("domoic-acid-scallops.md")
    projected = store.prompt_content_for_context_pack(page)

    assert store.page_category(page.name) == "domain_overlay"
    assert projected is not None
    assert "## Reporting Rule" in projected
    assert "origFishAreaCode" in projected
    assert "`A16FR#F01.A055P$F20.A18FH`" in projected
    assert "Pecten maximus, Hepatopancreas" in projected
    assert "Do not invent a scallop species" in projected

    with (REPO_ROOT / "foodex2_docs" / "domoic_acid_scallops_mtx.csv").open(
        encoding="utf-8", newline=""
    ) as handle:
        rows = list(csv.DictReader(handle))

    assert len(rows) == 60
    assert {
        "scientific_name": "Pecten maximus",
        "part_of_scallops": "Hepatopancreas",
        "sampMatCode": "A16FR#F01.A055P$F20.A18FH",
        "sampMatText": "Pecten maximus, Hepatopancreas",
    }.items() <= rows[34].items()


def test_solver_prefers_solver_model_env(monkeypatch) -> None:
    monkeypatch.setenv("WIKI_LIBRARIAN_MODEL", "shared-model")
    monkeypatch.setenv("WIKI_POLICY_MODEL", "policy-model")
    monkeypatch.setenv("WIKI_SOLVER_MODEL", "solver-model")
    client = FakeAnthropicClient([])

    solver = AnthropicFoodEx2Solver(client=client)

    assert solver.model == "solver-model"


def test_solver_does_not_inherit_policy_model_env(monkeypatch) -> None:
    monkeypatch.setenv("WIKI_LIBRARIAN_MODEL", "shared-model")
    monkeypatch.setenv("WIKI_POLICY_MODEL", "policy-model")
    monkeypatch.delenv("WIKI_SOLVER_MODEL", raising=False)
    client = FakeAnthropicClient([])

    solver = AnthropicFoodEx2Solver(client=client)

    assert solver.model == "shared-model"


def test_unbudgeted_selector_keeps_all_requested_pages() -> None:
    store = _store()
    names = [line.removeprefix("- ").split(" — ", 1)[0]
             for line in store.selector_catalog("coding").splitlines()]
    client = FakeAnthropicClient([_response(
        stop_reason="end_turn", input_tokens=1, output_tokens=1,
        content=[{"type": "text", "text": json.dumps({"page_names": names})}],
    )])
    result = AnthropicWikiPageSelector(store=store, client=client).run({})
    assert result.pages_used == ["index.md", *names]
    assert "Request at most" not in client.messages.calls[0]["system"]


def test_repeated_unreadable_pages_cannot_cause_unbounded_policy_calls() -> None:
    import pytest

    tool = _response(
        stop_reason="tool_use", input_tokens=1, output_tokens=1,
        content=[{"type": "tool_use", "id": "test", "input": {"page_names": ["index.md"]}}],
    )
    client = FakeAnthropicClient([tool, tool])
    with pytest.raises(RuntimeError, match="no new readable pages"):
        AnthropicWikiLibrarian(store=_store(), client=client, max_pages=17).run({})
    assert len(client.messages.calls) == 2
    assert "at most 17 wiki pages" in client.messages.calls[0]["system"]


def test_unfinished_tool_calls_and_solver_responses_are_rejected() -> None:
    import pytest

    unfinished = _response(
        stop_reason="max_tokens", input_tokens=1, output_tokens=1,
        content=[{"type": "tool_use", "id": "test", "input": {"page_names": ["index.md"]}}],
    )
    for cls in (AnthropicWikiLibrarian, AnthropicWikiPageSelector):
        client = FakeAnthropicClient([unfinished])
        with pytest.raises(RuntimeError, match="Incomplete model response"):
            cls(store=_store(), client=client).run({})
    unfinished["content"] = [{"type": "text", "text": "{}"}]
    with pytest.raises(RuntimeError, match="Incomplete model response"):
        AnthropicFoodEx2Solver(client=FakeAnthropicClient([unfinished])).run({})
