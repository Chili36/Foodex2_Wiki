"""Verify fixed evidence independently of model selection."""
import json
from pathlib import Path

import pytest

from scripts.index_wiki_qdrant import _chunk_page
from wiki_api.wiki_store import WikiStore

ROOT = Path(__file__).resolve().parents[1]
CASES = json.loads((ROOT / "evals/processing-status/cases.json").read_text())
CODES = {case["id"]: case["expected_code"] for case in CASES}


def evidence(name, surface):
    store = WikiStore(ROOT)
    page = store.read_page(name)
    if surface == "ask":
        return [store.clean_content_for_model(page)]
    if surface == "context":
        text = store.prompt_content_for_context_pack(page)
        assert "## Worked Examples" in text
        return [text]
    return [chunk["chunk_text"] for chunk in _chunk_page(store=store, page=page, max_chars=2800)]


@pytest.mark.content
@pytest.mark.parametrize("surface", ["ask", "context", "rag"])
def test_normal_status_and_exceptions_reach_the_coder(surface):
    blocks = evidence("processing-status.md", surface)
    assert any(all(fragment in block for fragment in (
        "Wiki interpretation, not EFSA text:", "omit", "redundant", "normal state",
        "F28.A07HS", "F28.A0C0S", CODES["RAW-02"],
    )) for block in blocks)
    assert any(all(fragment in block for fragment in (
        "culinary herbs", CODES["HERB-01"], CODES["HERB-02"],
        CODES["SPICE-03"], "F10.A166Y",
    )) for block in blocks)
    assert "A00YH#F28.A0C0S" not in "\n".join(blocks)


@pytest.mark.content
@pytest.mark.parametrize("surface", ["ask", "context", "rag"])
def test_heat_status_is_independent_and_domain_severity_is_preserved(surface):
    blocks = evidence("processing-status.md", surface)
    assert any(all(fragment in block for fragment in (
        "F28.A07HS", "Grinding can coexist", "F28.A0C0S", "domain",
        CODES["RAW-05"], "CHEMON19 recommends", "warning",
    )) for block in blocks)
    assert any(CODES["SPICE-04"] in block for block in evidence("process-facets.md", surface))


@pytest.mark.content
def test_examples_match_the_proposed_outcomes_without_routing():
    text, = evidence("processing-status.md", "ask")
    for item in CASES:
        if item["id"] in {"HERB-01", "HERB-02", "SPICE-02", "SPICE-03"}:
            assert any(
                f'`{item["input"].lower()}`' in line and f'`{item["expected_code"]}`' in line
                for line in text.splitlines()
            ), item["id"]


def test_coding_contrasts_and_independent_facets():
    assert len(CASES) == len(CODES) == 15
    for case in CASES:
        assert type(case["reviewed"]) is bool and case["sources"] and case["rationale"]
        explicit = case["expected_code"].partition("#")[2].split("$")
        assert not set(explicit).intersection(case["forbidden_facets"])
    assert {CODES[f"RAW-0{i}"] for i in range(1, 5)} == {"A00QH"}
    assert CODES["RAW-05"] == CODES["RAW-01"] + "#F28.A07KQ"
    assert CODES["HERB-01"] == "A00YH" and CODES["HERB-02"] == "A017L"
    assert CODES["SPICE-01"] == CODES["SPICE-02"] == "A01AC"
    assert CODES["SPICE-03"] == CODES["SPICE-01"] + "#F28.A0C0S"
    assert CODES["SPICE-04"] == CODES["SPICE-01"] + "#F28.A07LA"
    assert CODES["STATUS-01"] == "A03CK#F28.A07HS"
    assert CODES["STATUS-02"] == "A03XG#F28.A07HS"
    assert CODES["STATUS-03"] == CODES["RAW-04"] + "#F28.A0C0S"
    assert CODES["STATUS-04"] == CODES["SPICE-04"] + "$F28.A07HS"
