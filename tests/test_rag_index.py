from wiki_samples import first_table
from pathlib import Path

import pytest

from scripts import index_wiki_qdrant as writer
from wiki_api.rag_index import (
    DEFAULT_WIKI_CHUNK_MAX_CHARS,
    _split_long_text,
    build_wiki_rag_chunks,
)
from wiki_api.wiki_store import WikiStore


def test_overlong_rule_keeps_code_conditions_and_attribution_together():
    rule = (
        "Whey powder `A02PS#F33.A1ANY` [DOM-029 · ChemMon 2026 p52 · vmpr · example]\n"
        "  Check F27 before adding F01 to a derivative."
    )
    assert _split_long_text("Start\n\n" + rule + "\n\nEnd", max_chars=16) == [
        "Start",
        rule,
        "End",
    ]


def test_header_and_source_follow_each_oversized_row():
    heading = "[ABC-001 · Source p3 · general · mapping]\n\n| Part | Code |\n| :--- | ---: |\n"
    rows = [
        "| Adductor muscle | `A02HN#F01.A0B28` |",
        "| Gonads | `A16FR#F01.A0B28$F20.A18FK` |",
    ]
    table = heading + "\n".join(rows)
    assert _split_long_text("Intro\n\n" + table, max_chars=24) == [
        "Intro",
        *(heading + row for row in rows),
    ]


def test_source_rows_are_whole_even_when_one_exceeds_the_target():
    rows = [
        "Species | Part | Code",
        "Pecten jacobaeus | Entire | A02HN#F01.A117Y$F26.A07XE",
    ]
    assert writer._split_long_text("\n".join(rows), max_chars=20) == rows


def test_live_table_chunks_and_writer_preserve_every_row_and_its_header():
    store = WikiStore(Path(__file__).resolve().parents[1])
    expected = build_wiki_rag_chunks(store=store)
    for name in ("domoic-acid-scallops.md", "facet-coding-rules.md"):
        page = store.read_page(name)
        chunks = writer._chunk_page(
            store=store, page=page, max_chars=DEFAULT_WIKI_CHUNK_MAX_CHARS
        )
        assert chunks == [
            chunk for chunk in expected.chunks if chunk["page_name"] == name
        ]
        text = store.clean_content_for_model(page)
        # The first table of the page, whatever its columns are called.
        title = first_table(text)[0]
        before, table = text.split("\n\n" + title, 1)
        label = before.split("\n\n")[-1]
        header, divider, *rows = (title + table.split("\n\n", 1)[0]).splitlines()
        if label.startswith("["):
            # A tagged page: the statement label travels with every part of the table.
            assert " · " in label
            prefix = label + "\n\n" + header + "\n" + divider + "\n"
            parts = [
                chunk["chunk_text"] for chunk in chunks if label in chunk["chunk_text"]
            ]
        else:
            # A prose page: every part of the table still starts with its header.
            prefix = header + "\n" + divider + "\n"
            parts = [
                chunk["chunk_text"] for chunk in chunks if prefix in chunk["chunk_text"]
            ]
        assert len(parts) > 1
        assert all(prefix in part for part in parts)
        assembled = [
            row
            for part in parts
            for row in part.split(prefix, 1)[1].split("\n\n", 1)[0].splitlines()
        ]
        assert assembled == rows


def test_rejects_nonpositive_target():
    with pytest.raises(ValueError, match="max_chars"):
        _split_long_text("text", max_chars=0)
