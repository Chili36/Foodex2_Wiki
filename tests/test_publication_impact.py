"""Offline publication review examples. No catalogue or model is needed."""

import pytest

from wiki_api.publication_impact import assess


def test_changed_obligation_points_to_evidence_even_beyond_old_intake_limits():
    old = "CHEMON12 F33 reporting for acrylamide is recommended."
    new = "CHEMON12 F33 reporting for acrylamide is mandatory."
    prefix = "A repeated statement about food.\n\n" * 1400
    wiki = {
        "domain.md": "---\ntitle: CHEMON12\n---\n" + "Old material.\n" * 1200 + old,
        "contaminants.md": old,
        "index.md": "<!-- CHEMON12 F33 acrylamide -->",
    }
    result = assess([prefix, old], [prefix, "", new], wiki, "chemmon")
    (finding,) = result["findings"]
    assert finding["priority"] == "P1"
    assert finding["kind"] == "obligation"
    assert finding["confidence"] == "high"
    assert finding["old"] == {"page": 2, "end_page": 2, "text": old}
    assert finding["new"] == {"page": 3, "end_page": 3, "text": new}
    assert {(m["page"], m["line"], m["text"]) for m in finding["wiki"]} == {
        ("domain.md", 1204, old),
        ("contaminants.md", 1, old),
    }
    assert result["changes"][0]["id"] == finding["id"]


@pytest.mark.parametrize(
    "qualifier",
    [
        "Except for products from a single source.",
        "Unless the source is already implicit.",
        "This rule applies only to processed imports.",
        "Exemptions cover products of plant origin.",
    ],
)
def test_appended_exception_can_cross_a_page_break(qualifier):
    original = "For processed foods F01 is mandatory."
    result = assess([original], [original, qualifier], {}, "foodex2")
    (finding,) = result["findings"]
    assert finding["change"] == "changed"
    assert finding["new"]["text"] == original + " " + qualifier
    assert (finding["new"]["page"], finding["new"]["end_page"]) == (1, 2)
    assert finding["wiki"] == []
    assert finding["confidence"] == "low"


def test_repeated_code_does_not_hide_reversed_obligation():
    old = "A02PS#F33.A1ANY must be used."
    new = "A02PS#F33.A1ANY must not be used."
    (finding,) = assess([old], [new], {}, "chemmon")["findings"]
    assert finding["priority"] == "P1"
    assert finding["old"]["text"] == old
    assert finding["new"]["text"] == new


def test_reordered_facets_are_equivalent_but_duplicates_still_matter():
    first = "A03ZN#F04.A00VV$F28.A07LA"
    reordered = "A03ZN#F28.A07LA$F04.A00VV"
    assert not assess([first], [reordered], {}, "foodex2")["findings"]
    assert assess([first], [reordered + "$F04.A00VV"], {}, "foodex2")["findings"]


def test_split_table_rows_distinguish_current_warning_from_future_severity():
    def row(*fields):
        return "".join(f"{field:<32}" for field in fields).rstrip()

    header = row(
        "Business", "Description", "Error Message", "Type of", "Status", "Comment"
    )
    values = ("Copper F20 or F28", "Preparation missing", "Warning", "Active")
    old = [
        "2025 data collection",
        header + "\n" + row("CHEMON90_a", *values, "It becomes an error in 2026."),
    ]
    new = [
        "2026 data collection",
        header + "\n" + row("CHEMON90_", *values, "It becomes an error"),
        header + "\n" + row("a", "", "", "", "", "in 2027."),
    ]
    wiki = {"contaminants.md": "CHEMON90_a applies to copper."}
    (finding,) = assess(old, new, wiki, "chemmon")["findings"]
    assert finding["kind"] == "forecast"
    assert finding["priority"] == "P1"
    assert "2026" in finding["action"] and "2027" in finding["action"]
    assert "Warning | Active" in finding["new"]["text"]
    assert finding["new"]["page"] == 2 and finding["new"]["end_page"] == 3
    assert finding["wiki"][0]["page"] == "contaminants.md"


def test_missing_rule_is_reviewable_in_a_revision_and_historical_in_an_annual_report():
    old = ["The F23 facet is required for feed."]
    new = ["Closed meeting minutes."]
    annual = assess(old, new, {}, "maintenance")
    assert annual["mode"] == "cumulative"
    assert annual["summary"]["prior_only"] == 1
    assert annual["summary"]["removed"] == 0
    assert not annual["findings"]
    assert any(item["change"] == "prior_only" for item in annual["changes"])
    revision = assess(old, new, {}, "foodex2")
    (removed,) = revision["findings"]
    assert removed["change"] == "removed"
    assert removed["new"] is None
    assert removed["old"]["text"] == old[0]


def test_vmpr_replay_is_scoped_to_the_plan_and_finds_both_products():
    pages = [
        "Plan 3.\nWhey protein <sampMatCode>A02PS#F33.A1ANY</sampMatCode>",
        "Egg powder <sampMatCode>A031X#F33.A1ANZ</sampMatCode>\n"
        "Food additives and food flavourings samples coding\n"
        "Wine sample <sampMatCode>A03MX#F33.A0C4E</sampMatCode>",
    ]
    wiki = {
        "vmpr-foodex2.md": "Processed products require explicit F01.",
        "domain.md": "For VMPR processed products F01 is mandatory.",
        "unrelated.md": "Processed products need F01.",
    }
    result = assess(pages, pages, wiki, "chemmon")
    assert result["changes"] == []
    assert [f["new"]["page"] for f in result["findings"]] == [1, 2]
    for finding in result["findings"]:
        assert finding["change"] == "unchanged"
        assert finding["priority"] == "P1"
        assert {loc["page"] for loc in finding["wiki"]} == {
            "domain.md",
            "vmpr-foodex2.md",
        }


@pytest.mark.parametrize(
    ("evidence", "statement", "topic"),
    [
        (
            "A substantial minority can change the composite food.",
            "Check for balanced mixed ingredients.",
            "Mixed foods",
        ),
        ("P is a non-specific term.", "n is non-specific.", "Term type"),
        (
            "Solid carrot A00QH#F03.A0CEA",
            "Solid carrot A00QH#F03.A0C2M",
            "Worked example",
        ),
    ],
)
def test_replay_priorities_are_distinct_from_publication_changes(
    evidence, statement, topic
):
    result = assess([evidence], [evidence], {"guide.md": statement}, "foodex2")
    assert result["changes"] == []
    (finding,) = result["findings"]
    assert topic in finding["topic"]
    assert finding["wiki"][0]["text"] == statement
    assert finding["change"] == "unchanged"
    assert not assess([evidence], [evidence], {}, "foodex2")["findings"]


def test_complete_delta_retains_non_coding_material_and_submission_advice_ranks_lower():
    text = "A meeting was held.\n\nsampMatText must explain Other.\n\nF01 is mandatory."
    result = assess([], [text], {}, "chemmon")
    assert result["mode"] == "standalone"
    assert result["summary"]["added"] == len(result["changes"]) == 3
    assert [f["priority"] for f in result["findings"]] == ["P1", "P3"]


def test_normalization_ignores_reflow_and_preserves_meaningful_letter_case():
    same = assess(["F33 is mandatory."], ["F33 is", "mandatory."], {}, "foodex2")
    assert not same["changes"]
    changed = assess(["P is a detail level."], ["p is a detail level."], {}, "foodex2")
    assert changed["changes"][0]["change"] == "changed"
