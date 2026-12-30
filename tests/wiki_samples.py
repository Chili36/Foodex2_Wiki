"""Take expectations from the live page, so a reworded page cannot fail a software test."""

from __future__ import annotations

import re
from pathlib import Path

from wiki_api.wiki_store import WikiStore

ROOT = Path(__file__).resolve().parents[1]
STORE = WikiStore(ROOT)


def body(name: str) -> str:
    return STORE.read_page(name).body


def codes(text: str) -> set[str]:
    """Backticked spans: codes, field names and identifiers."""
    return set(re.findall(r"`[^`\n]+`", text))


def citations(text: str) -> set[str]:
    """Parenthesised source references that name a page."""
    return set(re.findall(r"\([^()\n]*\bp\d[^()\n]*\)", text))


def headings(text: str) -> list[str]:
    return [line for line in text.splitlines() if line.startswith("## ")]


def table_lines(text: str) -> list[str]:
    return [line for line in text.splitlines() if line.startswith("| ")]


def first_table(text: str) -> list[str]:
    """Header, divider and rows of the first table in the text."""
    lines = text.splitlines()
    start = next(
        i for i, line in enumerate(lines[:-1])
        if line.startswith("|") and re.match(r"\|\s*-", lines[i + 1])
    )
    end = start
    while end < len(lines) and lines[end].startswith("|"):
        end += 1
    return lines[start:end]


def passages(text: str, count: int = 3) -> list[str]:
    """Plain sentences as written: no links, tables, headings or comments."""
    found = []
    for line in text.splitlines():
        line = re.sub(r"^(?:[-*]|\d+\.)\s+", "", line.strip())
        if (
            len(line) >= 60
            and not line.startswith(("#", "|", "<!--", ">"))
            and "[[" not in line
            and "](" not in line
        ):
            found.append(line)
    assert found, "page has no plain sentence to sample"
    step = max(1, len(found) // count)
    return found[::step][:count]
