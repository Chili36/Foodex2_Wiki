"""Whatever a page says must reach the reader on every surface.

These checks take what to expect from the page as it is written today, so
rewording a page cannot fail them. Only a change in the delivery code can.
"""

import pytest

from wiki_api.rag_index import build_wiki_rag_chunks

from wiki_samples import STORE, citations, codes, headings, passages, table_lines

PAGES = [page.name for page in STORE.catalog()]
CHUNKS = build_wiki_rag_chunks(store=STORE).chunks


def surfaces(name):
    page = STORE.read_page(name)
    rag = "\n".join(c["chunk_text"] for c in CHUNKS if c["page_name"] == name)
    return {
        "ask": STORE.clean_content_for_model(page),
        "context": STORE.prompt_content_for_context_pack(page),
        "rag": rag or None,
    }


@pytest.mark.parametrize("name", PAGES)
def test_every_surface_keeps_the_codes_sources_and_tables_of_a_page(name):
    text = STORE.read_page(name).body
    expected = {c for c in codes(text) | citations(text) if "<!--" not in c}
    for surface, delivered in surfaces(name).items():
        if delivered is None:
            continue
        missing = sorted(item for item in expected if item not in delivered)
        assert not missing, f"{surface} dropped {missing[:5]}"
        assert "<!--" not in delivered
        if surface != "rag":
            assert [h for h in headings(text) if h not in delivered] == []
            assert [r for r in table_lines(text) if "[[" not in r and r not in delivered] == []


@pytest.mark.parametrize("name", [n for n in PAGES if n.startswith(("base-", "process", "vmpr-"))])
def test_every_surface_keeps_plain_sentences_as_written(name):
    for surface, delivered in surfaces(name).items():
        if delivered is not None:
            for sentence in passages(STORE.read_page(name).body):
                assert sentence in delivered, surface
