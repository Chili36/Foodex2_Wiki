"""Measure what each endpoint sends to a model, offline and without a model call.

Sizes are exact character counts of the text the service builds today. Token
figures are estimated at four characters per token. A gold case counts its
must-have pages, so its pack size is a lower bound on a real request.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import statistics

from . import rules
from .librarian import build_selection_system_prompt_for_store
from .policy import build_policy_contract
from .wiki_store import WikiStore

RUNTIME_RULES = "RUNTIME_RULES.md"
CHARS_PER_TOKEN = 4
GOLD = {"context-pack": "evals/selection/gold_cases.json", "ask": "evals/ask/gold_cases.json"}


def _pages(store: WikiStore) -> dict[str, dict]:
    definitions = rules.sources(store.root)
    rows = {}
    for name in store.list_pages():
        page = store.read_page(name)
        pack = store.prompt_content_for_context_pack(page)
        rows[name] = {
            "page": name,
            "ask_chars": len(store.clean_content_for_model(page)),
            "context_pack_chars": len(pack) if pack is not None else None,
            # render() puts each label and one separator into the page text.
            "label_chars": sum(
                len(rules.label(rules.parse(line, definitions), definitions)) + 1
                for line in page.body.splitlines()
                if line.startswith("<!-- rule:")
            ),
        }
    return rows


def _packs(cases: list[dict], pages: dict[str, dict], field: str, always: list[str]) -> dict:
    sizes, counts, labels = [], [], 0
    for case in cases:
        names = list(dict.fromkeys([*always, *case["labels"]["must_have"]]))
        missing = [n for n in names if n not in pages or pages[n][field] is None]
        if missing:
            raise ValueError(f"{case['id']}: not served on this endpoint: {', '.join(missing)}")
        sizes.append(sum(pages[n][field] for n in names))
        counts.append(len(names))
        labels += sum(pages[n]["label_chars"] for n in names)
    if not sizes:
        return {"cases": 0, "mean_pages": 0, "pack_chars": None, "label_share": None}
    return {
        "cases": len(cases),
        "mean_pages": statistics.mean(counts),
        "pack_chars": {
            "mean": round(statistics.mean(sizes)),
            "median": round(statistics.median(sizes)),
            "max": max(sizes),
        },
        "label_share": labels / sum(sizes),
    }


def measure(store: WikiStore, *, selection_cases: list[dict], ask_cases: list[dict]) -> dict:
    pages = _pages(store)
    system = len(build_selection_system_prompt_for_store(store=store, additional_page_limit=None))
    ordered = sorted(pages.values(), key=lambda row: -row["ask_chars"])
    return {
        "knowledge_revision": store.knowledge_revision(),
        "chars_per_token": CHARS_PER_TOKEN,
        "wiki": {"pages": len(pages), "ask_chars": sum(row["ask_chars"] for row in ordered)},
        "endpoints": {
            "context-pack": {
                "selector_fixed_chars": system + len(store.selector_catalog("coding")),
                "response_fixed_chars": len(json.dumps(build_policy_contract(), ensure_ascii=False))
                + len(json.dumps(store.guiding_principles(), ensure_ascii=False)),
                **_packs(selection_cases, pages, "context_pack_chars", [RUNTIME_RULES]),
            },
            "ask": {
                "selector_fixed_chars": system + len(store.selector_catalog("ask")),
                "response_fixed_chars": 0,
                **_packs(ask_cases, pages, "ask_chars", []),
            },
        },
        "pages": ordered,
    }


def _tokens(chars: int) -> str:
    return f"{chars / CHARS_PER_TOKEN / 1000:.1f}k"


def render(report: dict) -> str:
    out = [
        "# Token baseline",
        "",
        f"Revision `{report['knowledge_revision']}`. Tokens are estimated at "
        f"{report['chars_per_token']} characters per token. Packs count the must-have pages of "
        "each gold case, a lower bound on a real request.",
        "",
        "| Endpoint | Cases | Pages per case | Selector prompt | Fixed in response | Mean pack | Median pack | Largest pack | Rule labels |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for name, row in report["endpoints"].items():
        packs = row["pack_chars"]
        cells = [_tokens(packs[k]) for k in ("mean", "median", "max")] if packs else ["-"] * 3
        share = f"{row['label_share']:.0%}" if packs else "-"
        out.append(
            f"| {name} | {row['cases']} | {row['mean_pages']:.1f} | "
            f"{_tokens(row['selector_fixed_chars'])} | {_tokens(row['response_fixed_chars'])} | "
            f"{' | '.join(cells)} | {share} |"
        )
    wiki = report["wiki"]
    out += [
        "",
        f"## Pages ({wiki['pages']}, {_tokens(wiki['ask_chars'])} tokens in total)",
        "",
        "| Page | Tokens | In context packs | Rule labels (chars) |",
        "|---|---|---|---|",
    ]
    for row in report["pages"]:
        served = "yes" if row["context_pack_chars"] is not None else "no"
        out.append(
            f"| `{row['page']}` | {_tokens(row['ask_chars'])} | {served} | {row['label_chars']} |"
        )
    return "\n".join(out)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--format", choices=("md", "json"), default="md")
    args = parser.parse_args(argv)
    cases = {
        name: json.loads((args.root / path).read_text(encoding="utf-8"))["cases"]
        for name, path in GOLD.items()
    }
    try:
        report = measure(
            WikiStore(args.root), selection_cases=cases["context-pack"], ask_cases=cases["ask"]
        )
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2, ensure_ascii=False) if args.format == "json" else render(report))


if __name__ == "__main__":
    main()
