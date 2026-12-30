"""Verify that the EFSA corrections reach the coder and that each has both kinds of case."""
import json
from pathlib import Path

import pytest

from wiki_api.wiki_store import WikiStore

ROOT = Path(__file__).resolve().parents[1]
CASES = json.loads((ROOT / "evals/efsa-corrections/cases.json").read_text())
LABEL = "Wiki interpretation, not EFSA text:"

RULES = [
    ("light-and-diet-products.md", ["F10.A0CRG", "F10.A077L", "should not be reported"]),
    ("production-method-facets.md", ["F21.A07RY", "A01TF", "game meat", "farmed"]),
    ("production-method-facets.md", ["F21.A0C6Y", "F21.A18FG", "non-organic"]),
    ("process-facets.md", ["A00ZT#F28.A07GL", "A00ZT#F28.A07GX", "A011P", "dismissed"]),
    ("processing-status.md", ["dry pulses", "A013M", "raw commodities"]),
    ("base-term-selection.md", ["A03RX", "dismissed", "A03GB", "A03SJ"]),
    ("packaging-facets.md", ["F10.A18PX", "CHEMON83", "Do not combine"]),
    ("packaging-facets.md", ["bisphenols", "mandatory", "CHEMON14"]),
    ("contaminants-foodex2.md", ["RF-0102-001-PPP", "CHEMON90_a", "2027"]),
    ("pesticides-foodex2.md", ["RF-0102-001-PPP", "F20.A07QE", "F20.A0F4V"]),
    ("chemical-monitoring-foodex2.md", ["not yet declared", "report it as food"]),
]


def context_text(name):
    store = WikiStore(ROOT)
    return store.prompt_content_for_context_pack(store.read_page(name))


@pytest.mark.content
@pytest.mark.parametrize("page,fragments", RULES)
def test_each_efsa_rule_reaches_the_coder_and_is_labelled(page, fragments):
    lines = [line for line in context_text(page).splitlines() if "EFSA rule:" in line]
    assert any(all(f in line for f in fragments) and LABEL not in line for line in lines)


@pytest.mark.content
@pytest.mark.parametrize("page,fragment", [
    ("light-and-diet-products.md", "lactose free"),
    ("light-and-diet-products.md", "naturally low in fat"),
    ("light-and-diet-products.md", "even when the source does not say"),
    ("production-method-facets.md", "game species name alone"),
    ("packaging-facets.md", "Do not invent a packaging material"),
    ("packaging-facets.md", "Missing packaging information"),
    ("contaminants-foodex2.md", "records what was done to the sample"),
])
def test_conclusions_beyond_efsa_are_labelled(page, fragment):
    assert any(LABEL in line and fragment in line for line in context_text(page).splitlines())


def test_every_correction_has_a_positive_and_a_negative_case():
    kinds = {}
    for case in CASES:
        kinds.setdefault(case["change"], set()).add(case["kind"])
        assert case["reviewed"] is False or case["reviewed"] is True
        assert case["sources"] and case["rationale"]
        for code in [case["expected_code"], *case.get("also_accepted", [])]:
            assert not set(code.partition("#")[2].split("$")) & set(case["forbidden_facets"])
    assert len(kinds) == 9
    assert all(value == {"positive", "negative"} for value in kinds.values())
