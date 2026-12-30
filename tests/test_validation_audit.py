"""Guard observed validator behaviour, coding policy and their different sources."""

import pytest
from pathlib import Path

from wiki_api.policy import build_policy_contract
from wiki_api.rules import read_register
from wiki_api.selection_policy import load_selector_guidance
from wiki_api.wiki_store import WikiStore


ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.content
def test_candidate_type_and_detail_are_separate_for_selector_and_coder():
    store = WikiStore(ROOT)
    for guidance in (
        load_selector_guidance(store),
        store.prompt_content_for_context_pack(store.read_page("RUNTIME_RULES.md")),
        store.prompt_content_for_context_pack(
            store.read_page("term-type-facet-constraints.md")
        ),
    ):
        for expected in (
            "`n`",
            "natural source",
            "`g`",
            "broad or mixed",
            "`P`",
            "non-specific",
        ):
            assert expected in guidance
        assert "`n` non-specific" not in guidance
        assert "`h` hierarchy" not in guidance


def test_machine_readable_policy_keeps_source_boundaries():
    contract = build_policy_contract()
    rules = {rule["id"]: rule for rule in contract["binding_rules"]}
    origin = rules["R-ORIGIN-001"]["must"]
    assert (
        "Supplementary `F01` requires exactly one `F27`, implicit or explicit" in origin
    )
    assert "missing source" in rules["R-ORIGIN-004"]["may"]
    assert "minority" in rules["R-MIX-001"]["must"]
    assert "Generic detail level alone" in rules["R-F26-001"]["must"]
    assert "ChemMon 2026" in rules["R-F33-001"]["must"]
    assert "per sublist" in rules["R-F33-001"]["must"]
    assert "Wiki interpretation, not EFSA text:" in rules["R-F03-001"]["must_not"]
    assert "receiving field" in rules["R-LENGTH-001"]["must"]
    assert "256" not in rules["R-LENGTH-001"]["must"]
    assert all(rule["derived_from"] for rule in rules.values())


@pytest.mark.content
def test_validator_evidence_keeps_version_scope_and_disagreements():
    rules_page = WikiStore(ROOT).read_page("business-rules.md").body
    br10 = rules_page.split("## BR10", 1)[1].split("\n## ", 1)[0]
    assert "Corex `P` means non-specific" in br10 and "EFSA guidance p24-25" in br10
    assert "EFSA Catalogue Browser at `a02ab25`" in br10 and "`NONE`" in br10
    assert "Local discrepancy at `d363f6b`" in br10
    br19 = rules_page.split("## BR19", 1)[1].split("\n## ", 1)[0]
    assert "returns `LOW` for BR19 and BR19+ by default" in br19
    assert "With `STRICT_ICT_PARITY=1` the bundled BR19 level is `ERROR`" in br19
    br26 = rules_page.split("## BR26", 1)[1].split("\n## ", 1)[0]
    assert "Historical definition" in br26
    # Prose pages say in the sentence who the statement comes from.
    store = WikiStore(ROOT)
    types = store.read_page("term-type-facet-constraints.md").body
    reply = next(line for line in types.splitlines() if "A01AC#F28.A07LA" in line)
    assert "EFSA's IDATA reply supports grinding for turmeric powder" in reply
    assert "Wiki interpretation, not EFSA text:" in reply.split("A01AC#F28.A07LA", 1)[1]
    structure = store.read_page("structural-validation.md").body
    acrylamide = next(line for line in structure.splitlines() if "A011L#F33.A169D" in line)
    assert "For ChemMon 2026 acrylamide monitoring" in acrylamide
    assert "CHEMON12" in acrylamide


@pytest.mark.content
def test_validator_examples_isolate_the_intended_failures():
    # These are controls checked with d363f6b / MTX 17.2 in both hierarchies.
    # Keep the test offline and independent of a validator checkout.
    store = WikiStore(ROOT)
    pages = [
        store.read_page(name).body
        for name in (
            "validation-rules.md",
            "term-type-facet-constraints.md",
            "business-rules.md",
            "structural-validation.md",
        )
    ]
    evidence = "\n".join(pages)
    for code, result in (
        ("A03ZN#F01.A057E", "BR03"),
        ("A03ZN#F27.A00VV", "BR04"),
        ("A03ZN#F27.A00VV", "A03ZN#F04.A00VV"),
        ("A00QH#F28.A07KQ$F28.A07KQ", "VBA-DUPLICATE"),
        ("A00QH#F28`", "VBA-FORMAT"),
        ("A00QH#F99.A07KQ", "VBA-GROUP"),
        ("F03.A0CEA", "Solid"),
        ("F03.A06JL", "Liquid"),
    ):
        assert any(code in line and result in line for line in evidence.splitlines())
    for wrong in (
        "F03.A0C2M",
        "F03.A0C3M",
        "A0B9Z",
        "A000J#F01.A0F6E",
        "A02LS#F27.A0EZJ",
    ):
        assert wrong not in evidence


@pytest.mark.content
def test_dataset_screening_is_available_as_advice():
    store = WikiStore(ROOT)
    text = store.prompt_content_for_context_pack(store.read_page("validation-rules.md"))
    assert "generic processing first on grains and then on all raw commodities" in text
    assert "Sample unflagged records at random" in text
    assert "Table 26 is a review list" in text
    assert "Decode the entire code" in text
