from __future__ import annotations

import json
from pathlib import Path
from unittest.mock import Mock

import pytest

from wiki_api import llm_lint
from wiki_api.wiki_store import WikiStore


REPO_ROOT = Path(__file__).resolve().parents[1]


def test_all_pages_reach_the_linter_intact() -> None:
    store = WikiStore(REPO_ROOT)
    expected = {
        name: store.read_page(name).content for name in store.allowed_page_names()
    }
    client = Mock()
    client.messages.create.return_value = {
        "stop_reason": "end_turn",
        "content": [{"type": "text", "text": "## Verdict\n\nNo findings."}],
        "usage": {},
    }

    payload = llm_lint.build_lint_payload(root=REPO_ROOT, all_pages=True)
    llm_lint.AnthropicWikiLinter(client=client, model="fake").run(payload)

    client.messages.create.assert_called_once()
    message = client.messages.create.call_args.kwargs["messages"][0]
    sent = json.loads(message["content"])
    pages = {page["page_name"]: page["raw_content"] for page in sent["pages"]}
    assert pages == expected
    assert "recent_log" not in sent
    assert sum(page["page_name"] == "log.md" for page in sent["pages"]) == 1


def test_log_opt_in_preserves_default_pages_and_deduplicates(capsys):
    args = ["--root", str(REPO_ROOT), "--dry-run", "--max-tokens", "24000"]
    log = WikiStore(REPO_ROOT).read_page("log.md").content
    assert llm_lint.main(args) == 0
    default = json.loads(capsys.readouterr().out)
    assert default["settings"]["max_output_tokens_per_call"] == 24000
    assert default["settings"]["calls"] == 1
    assert "recent_log" not in default
    assert "log.md" not in default["selected_pages"]

    for selection in ([], ["--page", "log.md"], ["--all-pages"]):
        assert llm_lint.main(args + selection + ["--include-log"]) == 0
        payload = json.loads(capsys.readouterr().out)
        if not selection:
            assert payload["selected_pages"] == [*default["selected_pages"], "log.md"]
        assert [p["raw_content"] for p in payload["pages"] if p["page_name"] == "log.md"] == [log]
        assert "recent_log" not in payload


def test_cli_default_and_exact_limit_keep_full_page(
    capsys: pytest.CaptureFixture[str],
) -> None:
    page = WikiStore(REPO_ROOT).read_page("facet-coding-rules.md")
    args = ["--root", str(REPO_ROOT), "--page", page.name, "--dry-run"]
    for limit in ([], ["--max-page-chars", str(len(page.content))]):
        assert llm_lint.main(args + limit) == 0
        payload = json.loads(capsys.readouterr().out)
        assert payload["pages"][0]["raw_content"] == page.content


def test_explicit_limit_blocks_call_before_any_page_is_sent(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    page = WikiStore(REPO_ROOT).read_page("log.md")
    client_factory = Mock(
        side_effect=AssertionError("Unexpected client initialization")
    )
    monkeypatch.setattr(llm_lint, "build_messages_client", client_factory)
    args = [
        "--root",
        str(REPO_ROOT),
        "--page",
        "index.md",
        "--page",
        page.name,
        "--max-page-chars",
        str(len(page.content) - 1),
    ]
    assert llm_lint.main(args) == 1
    client_factory.assert_not_called()
    out, err = capsys.readouterr()
    assert not out
    assert page.name in err
    assert str(len(page.content)) in err
    assert "--max-page-chars" in err


@pytest.mark.parametrize(
    "reason", ["max_tokens", "model_context_window_exceeded", "refusal"]
)
def test_linter_rejects_partial_report_even_when_it_has_text(reason: str) -> None:
    client = Mock()
    client.messages.create.return_value = {
        "stop_reason": reason,
        "content": [{"type": "text", "text": "## Findings\n\n1. A page is missing"}],
        "usage": {},
    }
    with pytest.raises(llm_lint.WikiLintError, match=reason):
        llm_lint.AnthropicWikiLinter(client=client, model="fake").run({})
