"""Verify the text actually sent for review, including the ends of long inputs."""

import json
from pathlib import Path
import re
from types import SimpleNamespace

import pytest

from wiki_api import source_intake as intake


class FakeAnthropicClient:
    def __init__(self, *, cut_short_at=None):
        self.messages = SimpleNamespace(create=self._reply)
        self.requests = []
        self.cut_short_at = cut_short_at

    def _reply(self, *, messages, **kwargs):
        self.requests.append(json.loads(messages[0]["content"]))
        number = len(self.requests)
        return {
            "stop_reason": "max_tokens" if number == self.cut_short_at else "end_turn",
            "content": [{"type": "text", "text": f"Finding from request {number}."}],
            "usage": {"input_tokens": 10, "output_tokens": 3},
        }

    def review(self, payload):
        return intake.AnthropicSourceIntakeReviewer(
            client=self, model="fake-intake", thinking_enabled=False
        ).run(payload)


@pytest.fixture
def wiki(tmp_path: Path, monkeypatch):
    for name in ("index.md", "log.md", "SCHEMA.md", "INGEST_WORKFLOW.md"):
        (tmp_path / name).write_text(f"# {name}\n", encoding="utf-8")
    (tmp_path / "raw/efsa-guidance").mkdir(parents=True)
    monkeypatch.setattr(
        intake, "run_doctor", lambda root: SimpleNamespace(as_dict=dict)
    )
    return tmp_path


def test_full_source_is_compared_with_every_selected_page_part(wiki):
    # The exception and the conflicting guidance both follow the old cutoffs.
    paper = (
        "".join(f"Section {i}: packaging.\n" for i in range(3200))
        + "Exclude paper wraps."
    )
    pages = {
        "packaging-facets.md": "".join(f"Example {i}\n" for i in range(1600))
        + "Include paper wraps.",
        "facet-coding-rules.md": "Check the material in contact with food.",
    }
    (wiki / "paper.md").write_text(paper, encoding="utf-8")
    for name, text in pages.items():
        (wiki / "raw/efsa-guidance" / name).write_text(text, encoding="utf-8")
    payload = intake.build_source_intake_payload(
        root=wiki,
        source_file="paper.md",
        page_names=list(pages),
        max_source_chars=40_000,
        max_page_chars=10_000,
    )
    assert payload["source"]["source_text"] == paper
    assert {
        p["page_name"]: p["content"] for p in payload["selected_existing_pages"]
    } == pages

    client = FakeAnthropicClient()
    result = client.review(payload)
    compared = {}
    count = len(client.requests)
    for number, request in enumerate(client.requests, 1):
        info = request["input_coverage"]
        assert (info["part"], info["parts"]) == (number, count)
        start, end = info["chars"]
        source = request["source"]["source_text"]
        assert 0 < len(source) <= 40_000
        assert source == paper[start:end]
        by_page = compared.setdefault((start, end), {})
        excerpts = request["selected_existing_pages"]
        assert 0 < sum(len(p["content"]) for p in excerpts) <= 10_000
        for page in excerpts:
            name = page["page_name"]
            a, b = page["chars"]
            assert page["content"] == pages[name][a:b]
            by_page.setdefault(name, []).append(page["content"])
    assert "".join(paper[start:end] for start, end in compared) == paper
    for by_page in compared.values():
        assert {name: "".join(parts) for name, parts in by_page.items()} == pages

    assert result.timing_summary["calls"] == count
    assert result.token_summary["total_tracked_tokens"] == 13 * count
    rendered = intake._render_report(result)
    assert "Input coverage" in rendered
    for number in range(1, count + 1):
        assert f"Finding from request {number}." in rendered


@pytest.mark.parametrize("kind", ["ocr", "latin-1"])
def test_alternate_text_extraction_preserves_every_character(wiki, kind):
    text = "Café\n" + "".join(f"Clause {i}.\n" for i in range(80)) + "Final exception."
    if kind == "ocr":
        source = wiki / "scan.pdf"
        source.write_bytes(b"%PDF-1.7")
        override = wiki / "ocr.txt"
        override.write_text(text, encoding="utf-8")
    else:
        source = wiki / "guide.txt"
        source.write_bytes(text.encode("latin-1"))
        override = None
    payload = intake.build_source_intake_payload(
        root=wiki,
        source_file=source,
        source_text_file=override,
        max_source_chars=200,
    )
    assert payload["source"]["source_text"] == text
    client = FakeAnthropicClient()
    client.review(payload)
    sent = [r["source"]["source_text"] for r in client.requests]
    assert all(0 < len(part) <= 200 for part in sent)
    assert "".join(sent) == text


def test_pdf_review_preserves_pages_and_reports_intervals(wiki, monkeypatch):
    pdf = wiki / "guide.pdf"
    pdf.write_bytes(b"%PDF-1.7")
    pages = [f"Page {n}\n" + str(n) * 800 + f" End {n}.\f" for n in range(1, 5)]
    extracted = "".join(pages)
    monkeypatch.setattr(
        intake.subprocess, "run", lambda *a, **kw: SimpleNamespace(stdout=extracted)
    )
    payload = intake.build_source_intake_payload(
        root=wiki,
        source_file=pdf,
        max_source_chars=1800,
    )
    assert payload["source"]["source_text"] == extracted
    client = FakeAnthropicClient()
    rendered = intake._render_report(client.review(payload))
    sent = [r["source"]["source_text"] for r in client.requests]
    assert sent == ["".join(pages[:2]), "".join(pages[2:])]
    assert "Input coverage" in rendered
    assert re.search(r"\b1\s*[-–]\s*2\b", rendered)
    assert re.search(r"\b3\s*[-–]\s*4\b", rendered)
    assert re.search(r"\b2 parts\b|\bpart 1\s*(?:/|of)\s*2\b", rendered, re.I)


def test_sparse_extraction_retains_late_text_and_warning(wiki, monkeypatch):
    pdf = wiki / "partial.pdf"
    pdf.write_bytes(b"%PDF-1.7")
    extracted = "Title\f\f" + "A" * 800 + " Last visible rule.\f"
    monkeypatch.setattr(
        intake.subprocess, "run", lambda *a, **kw: SimpleNamespace(stdout=extracted)
    )
    payload = intake.build_source_intake_payload(
        root=wiki,
        source_file=pdf,
        max_source_chars=300,
    )
    assert payload["source"]["extraction_warnings"]
    assert extracted in payload["source"]["source_text"]
    client = FakeAnthropicClient()
    result = client.review(payload)
    sent = [r["source"]["source_text"] for r in client.requests]
    assert all(0 < len(part) <= 300 for part in sent)
    assert extracted in "".join(sent)
    assert result.extraction_warnings


@pytest.mark.parametrize("cut_short_at", [1, 2])
def test_partial_report_at_token_limit_fails_the_whole_review(wiki, cut_short_at):
    (wiki / "guide.txt").write_text("First rule.\nSecond rule.", encoding="utf-8")
    payload = intake.build_source_intake_payload(
        root=wiki,
        source_file="guide.txt",
        max_source_chars=12,
    )
    client = FakeAnthropicClient(cut_short_at=cut_short_at)
    with pytest.raises(intake.SourceIntakeError, match="max_tokens"):
        client.review(payload)


def test_cli_late_failure_preserves_existing_report(wiki, monkeypatch):
    (wiki / "source.txt").write_text("First rule.\nSecond rule.", encoding="utf-8")
    existing = wiki / "previous.md"
    existing.write_text("Previous review", encoding="utf-8")
    client = FakeAnthropicClient(cut_short_at=2)
    monkeypatch.setattr(intake, "build_messages_client", lambda model: client)
    result = intake.main(
        [
            "--root",
            str(wiki),
            "--source-file",
            "source.txt",
            "--max-source-chars",
            "12",
            "--output",
            str(existing),
        ]
    )
    assert result == 1
    assert len(client.requests) == 2
    assert existing.read_text(encoding="utf-8") == "Previous review"


@pytest.mark.parametrize("filename,data", [("empty.txt", b"  "), ("guide.xlsx", b"PK")])
def test_unusable_input_needs_extraction(wiki, filename, data):
    (wiki / filename).write_bytes(data)
    with pytest.raises(intake.SourceIntakeError):
        intake.build_source_intake_payload(root=wiki, source_file=filename)


def test_dry_run_shows_calls_and_never_opens_client(wiki, monkeypatch, capsys):
    (wiki / "guide.txt").write_text("First rule.\nSecond rule.", encoding="utf-8")
    monkeypatch.setattr(
        intake, "build_messages_client", lambda _: pytest.fail("live call")
    )
    assert (
        intake.main(
            [
                "--root",
                str(wiki),
                "--source-file",
                "guide.txt",
                "--max-source-chars",
                "12",
                "--max-tokens",
                "26000",
                "--dry-run",
            ]
        )
        == 0
    )
    result = json.loads(capsys.readouterr().out)
    assert len(result["review_plan"]) == result["settings"]["calls"] == 2
    assert result["settings"]["max_output_tokens_per_call"] == 26000
    assert result["source"]["source_text"].endswith("Second rule.")


def test_log_is_opt_in_and_batched_once_per_source_part(wiki, capsys):
    text = "First rule.\nSecond rule."
    log = "History\n" * 2500 + "Final exception."
    (wiki / "guide.txt").write_text(text, encoding="utf-8")
    (wiki / "log.md").write_text(log, encoding="utf-8")
    (wiki / "raw/efsa-guidance/process-facets.md").write_text("A" * 15000, encoding="utf-8")

    args = [
        "--root", str(wiki), "--dry-run", "--source-file", "guide.txt",
        "--page", "process-facets.md", "--max-source-chars", "12",
        "--max-page-chars", "5000",
    ]
    assert intake.main(args) == 0
    default = json.loads(capsys.readouterr().out)
    assert "recent_log_excerpt" not in default
    assert [p["page_name"] for p in default["selected_existing_pages"]] == ["process-facets.md"]

    for options in (["--include-log"], ["--page", "log.md"], ["--page", "log.md", "--include-log"]):
        assert intake.main(args + options) == 0
        payload = json.loads(capsys.readouterr().out)
        assert [p["page_name"] for p in payload["selected_existing_pages"]] == [
            "process-facets.md", "log.md"
        ]
        client = FakeAnthropicClient()
        plan = payload.pop("review_plan")
        result = client.review(payload)
        assert len(client.requests) == len(plan)
        assert "log.md" in result.coverage[-1]
        logs = {}
        for call in client.requests:
            assert "recent_log_excerpt" not in call
            part = tuple(call["input_coverage"]["chars"])
            for p in call["selected_existing_pages"]:
                if p["page_name"] == "log.md":
                    logs.setdefault(part, []).append(p["content"])
        assert len(logs) == 2
        for fragments in logs.values():
            assert "".join(fragments) == log
