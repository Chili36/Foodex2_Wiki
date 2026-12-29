from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime
import json
from pathlib import Path
import sys
import time
from typing import Any

from .doctor import run_doctor
from .librarian import (
    AnthropicClientProtocol,
    _aggregate_timing,
    _aggregate_usage,
    _anthropic_thinking_args,
    _env_bool,
    _get_block_value,
    _resolve_model,
    _response_text,
    _token_budget,
    _usage_dict,
    build_messages_client,
    resolve_max_tokens,
)
from .wiki_store import (
    PROMPT_CONTEXT_PAGE_CATEGORIES,
    WikiPage,
    WikiStore,
)


DEFAULT_LINT_PAGES = [
    "index.md",
    "RUNTIME_RULES.md",
    "policy-contract.md",
    "SCHEMA.md",
    "MAINTENANCE_WORKFLOW.md",
]

# Anthropic Messages requires a positive output allowance. Optional providers
# choose their own unless the caller explicitly requests a budget.
DEFAULT_LINT_MAX_TOKENS = 4000
DEFAULT_LINT_MAX_TOKENS_WITH_THINKING = 8000


class WikiLintError(RuntimeError):
    """Raised when the lint pass cannot produce a usable report."""


LLM_LINT_SYSTEM_PROMPT = """You are the FoodEx2 wiki lint reviewer.

Your job is to review the provided wiki context for semantic and maintenance risks. This is a supervised maintenance pass: produce a report only. Do not rewrite pages, do not invent source claims, and do not make final FoodEx2 coding decisions.

Focus on:
- contradictions between pages
- stale or misleading index summaries
- missing routing signals for domain overlays
- pages that are too broad or too narrow for reliable retrieval
- claims that read like binding rules but are only examples
- examples that may be overgeneralized by a downstream model
- missing source traceability or weak citations
- prompt-context risks, especially where runtime projection omits or includes sections
- places where the deterministic wiki doctor cannot judge semantic correctness

Prioritize findings by severity:
- P1: likely to cause wrong FoodEx2 coding or invalid reporting
- P2: likely to cause retrieval mistakes, confusing prompt context, or brittle maintenance
- P3: cleanup, clarity, or traceability improvement

Return Markdown only with these sections:
1. Verdict
2. Findings
3. Suggested Follow-ups
4. Notes On Non-Issues

Every finding must name the page and quote or paraphrase the smallest relevant text. If there are no material findings, say so clearly.
"""


@dataclass(frozen=True)
class WikiLintResult:
    report: str
    pages_linted: list[str]
    token_summary: dict[str, Any]
    timing_summary: dict[str, Any]
    output_path: Path | None = None


def _resolve_pages(store: WikiStore, page_names: list[str], *, all_pages: bool) -> list[str]:
    if all_pages:
        return sorted(store.allowed_page_names())
    selected = page_names or DEFAULT_LINT_PAGES
    resolved: list[str] = []
    for page_name in selected:
        normalized = store.resolve_page_reference(page_name)
        if normalized is None:
            raise FileNotFoundError(f"Unknown wiki page for LLM lint: {page_name}")
        if normalized not in resolved:
            resolved.append(normalized)
    return resolved


def _page_lint_payload(store: WikiStore, page: WikiPage) -> dict[str, Any]:
    category = store.page_category(page.name)
    return {
        "page_name": page.name,
        "title": page.title,
        "category": category,
        "summary": page.summary,
        "sources": page.sources,
        "related": page.related,
        "backlinks": store.page_backlinks(page.name)["backlinks"],
        "prompt_facing": category in PROMPT_CONTEXT_PAGE_CATEGORIES,
        "prompt_projection": store.prompt_content_for_context_pack(page),
        "raw_content": page.content,
    }


def build_lint_payload(
    *,
    root: Path | str = ".",
    page_names: list[str] | None = None,
    all_pages: bool = False,
    include_log: bool = False,
    focus: str | None = None,
    max_page_chars: int | None = None,
) -> dict[str, Any]:
    store = WikiStore(root)
    selected_pages = _resolve_pages(store, page_names or [], all_pages=all_pages)
    if include_log and "log.md" not in selected_pages:
        selected_pages.append("log.md")
    pages = [store.read_page(name) for name in selected_pages]
    if max_page_chars is not None:
        for page in pages:
            if len(page.content) > max_page_chars:
                raise WikiLintError(
                    f"{page.name} has {len(page.content)} characters, exceeding "
                    f"--max-page-chars {max_page_chars}. Raise or omit the limit "
                    "to review the full page."
                )
    doctor_report = run_doctor(root)
    graph = store.graph_data()

    return {
        "focus": focus or "",
        "doctor_report": doctor_report.as_dict(),
        "selected_pages": selected_pages,
        "prompt_projection_policy": {
            "prompt_facing_categories": sorted(PROMPT_CONTEXT_PAGE_CATEGORIES),
            "omitted_sections": [],
        },
        "graph_summary": graph["summary"],
        "wiki_index": store.read_page("index.md").content,
        "pages": [_page_lint_payload(store, page) for page in pages],
    }


class AnthropicWikiLinter:
    def __init__(
        self,
        *,
        client: AnthropicClientProtocol | None = None,
        model: str | None = None,
        max_tokens: int | None = None,
        thinking_enabled: bool | None = None,
    ):
        self.model = model or _resolve_model(
            "WIKI_LINT_MODEL",
            "WIKI_LIBRARIAN_MODEL",
            default="claude-sonnet-4-6",
        )
        self.client = client
        self.thinking_enabled = (
            _env_bool("WIKI_LINT_THINKING", default=False)
            if thinking_enabled is None
            else thinking_enabled
        )
        try:
            self.max_tokens = resolve_max_tokens(
                self.model,
                max_tokens,
                DEFAULT_LINT_MAX_TOKENS_WITH_THINKING
                if self.thinking_enabled
                else DEFAULT_LINT_MAX_TOKENS,
            )
        except ValueError as exc:
            raise WikiLintError(str(exc)) from exc

    def run(self, payload: dict[str, Any]) -> WikiLintResult:
        client = self.client or build_messages_client(self.model)
        started = time.perf_counter()
        message = {
            "role": "user",
            "content": json.dumps(payload, ensure_ascii=False),
        }
        llm_started = time.perf_counter()
        response = client.messages.create(
            model=self.model,
            **_token_budget(self.max_tokens),
            system=LLM_LINT_SYSTEM_PROMPT,
            messages=[message],
            **_anthropic_thinking_args(self.thinking_enabled),
        )
        stop_reason = _get_block_value(response, "stop_reason")
        report = _response_text(_get_block_value(response, "content", []))
        if not report:
            raise WikiLintError(self._empty_report_message(stop_reason))
        if stop_reason not in ("end_turn", "stop"):
            message = f"LLM lint returned an incomplete report (stop_reason={stop_reason!r})."
            if stop_reason in ("max_tokens", "length"):
                message += " Raise --max-tokens or select fewer pages and retry."
            elif stop_reason == "model_context_window_exceeded":
                message += " Select fewer pages and retry."
            raise WikiLintError(message)
        timing = [
            {
                "call_number": 1,
                "duration_ms": int((time.perf_counter() - llm_started) * 1000),
                "stop_reason": stop_reason,
            }
        ]
        token_summary = _aggregate_usage(
            [
                _usage_dict(
                    _get_block_value(response, "usage"),
                    stop_reason=stop_reason,
                )
            ],
            self.model,
        )
        token_summary["thinking_enabled"] = self.thinking_enabled
        token_summary["max_output_tokens_per_call"] = self.max_tokens
        return WikiLintResult(
            report=report,
            pages_linted=list(payload.get("selected_pages", [])),
            token_summary=token_summary,
            timing_summary={
                **_aggregate_timing(timing),
                "lint_wall_time_ms": int((time.perf_counter() - started) * 1000),
            },
        )

    def _empty_report_message(self, stop_reason: Any) -> str:
        base = (
            "LLM lint produced no report text "
            f"(stop_reason={stop_reason!r}, max_tokens={self.max_tokens})."
        )
        if stop_reason in ("max_tokens", "length"):
            if self.thinking_enabled:
                return (
                    base
                    + " The output budget was likely consumed entirely by thinking"
                    " before any report text was emitted. Raise --max-tokens"
                    " or pass --no-thinking (or set WIKI_LINT_THINKING=0)"
                    " and retry."
                )
            return base + " Raise --max-tokens and retry."
        return base


def _default_output_path(root: Path) -> Path:
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    return root / "reports" / f"wiki-lint-{timestamp}.md"


def _render_report(result: WikiLintResult) -> str:
    metadata = [
        "---",
        f'generated_at: "{datetime.now().isoformat(timespec="seconds")}"',
        f'model: "{result.token_summary.get("model", "")}"',
        "pages_linted:",
        *[f"  - {page_name}" for page_name in result.pages_linted],
        "---",
        "",
    ]
    return "\n".join(metadata) + result.report.strip() + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run a supervised LLM lint pass over wiki pages.")
    parser.add_argument("--root", default=".", help="Repository root. Defaults to current directory.")
    parser.add_argument(
        "--page",
        action="append",
        default=[],
        help="Wiki page to lint. May be repeated. Defaults to core control pages.",
    )
    parser.add_argument(
        "--all-pages",
        action="store_true",
        help="Lint all served wiki pages. This can use significantly more tokens.",
    )
    parser.add_argument(
        "--include-log",
        action="store_true",
        help="Add the complete log.md to the chosen pages. Already included by --all-pages.",
    )
    parser.add_argument("--focus", default="", help="Optional review focus, e.g. 'F09 examples'.")
    parser.add_argument("--model", default=None, help="Override model. Defaults to WIKI_LINT_MODEL.")
    parser.add_argument(
        "--max-tokens",
        type=int,
        default=None,
        help=(
            "Optional positive output token budget per call. Anthropic requires one "
            "and defaults to WIKI_ANTHROPIC_MAX_TOKENS or "
            f"{DEFAULT_LINT_MAX_TOKENS_WITH_THINKING} when thinking is enabled, "
            f"otherwise {DEFAULT_LINT_MAX_TOKENS}."
        ),
    )
    parser.add_argument(
        "--max-page-chars",
        type=int,
        help=(
            "Fail before calling the model if any selected page exceeds this length. "
            "By default, review full pages without a character limit."
        ),
    )
    parser.add_argument(
        "--thinking",
        action=argparse.BooleanOptionalAction,
        default=None,
        help="Enable Anthropic adaptive thinking. Defaults to WIKI_LINT_THINKING, or off.",
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Report path. Defaults to reports/wiki-lint-<timestamp>.md.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Build and print the lint payload without calling the LLM.",
    )
    args = parser.parse_args(argv)

    root = Path(args.root)
    try:
        payload = build_lint_payload(
            root=root,
            page_names=args.page,
            all_pages=args.all_pages,
            include_log=args.include_log,
            focus=args.focus,
            max_page_chars=args.max_page_chars,
        )
        linter = AnthropicWikiLinter(
            model=args.model,
            max_tokens=args.max_tokens,
            thinking_enabled=args.thinking,
        )
        settings = {
            "calls": 1,
            "model": linter.model,
            "max_output_tokens_per_call": linter.max_tokens,
        }
        if args.dry_run:
            print(json.dumps({**payload, "settings": settings}, indent=2, ensure_ascii=False))
            return 0
        print("Planned wiki lint", json.dumps(settings), file=sys.stderr)
        result = linter.run(payload)
    except WikiLintError as exc:
        print(f"LLM lint failed: {exc}", file=sys.stderr)
        return 1
    output_path = Path(args.output) if args.output else _default_output_path(root)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(_render_report(result), encoding="utf-8")
    print(f"Wrote wiki lint report: {output_path}")
    print(
        json.dumps(
            {
                "pages_linted": result.pages_linted,
                "token_summary": result.token_summary,
                "timing_summary": result.timing_summary,
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
