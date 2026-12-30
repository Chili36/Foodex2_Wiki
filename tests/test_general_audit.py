"""Protect the audited distinctions in the evidence supplied to the model.

These tests inspect the wiki outputs. A model can still misapply a rule.
"""

from pathlib import Path

import pytest

from wiki_api.wiki_store import WikiStore

STORE = WikiStore(Path(__file__).resolve().parents[1])
INTERPRETATION = "Wiki interpretation, not EFSA text:"


@pytest.fixture(params=["ask", "context"])
def evidence(request):
    def get(page_name):
        page = STORE.read_page(f"{page_name}.md")
        if request.param == "ask":
            return STORE.clean_content_for_model(page)
        return STORE.prompt_content_for_context_pack(page)

    return get


def check_line(text, *parts):
    """The exception, condition and affected code must travel together."""
    assert any(all(part in line for part in parts) for line in text.splitlines()), parts


def test_mix_decision_precedes_priority(evidence):
    base = evidence("base-term-selection")
    check_line(base, "non-negligible minority", "composite", "clear majority", "F04")
    check_line(base, "product scope", "no main ingredient", "meat, fish")
    check_line(base, INTERPRETATION, "A03RF", "main ingredient", "A03RK", "uncertainty")
    ingredients = evidence("ingredient-facets")
    check_line(ingredients, "leafy vegetables", "F27")
    check_line(ingredients, "negligible garnish", "F27", "F04")
    check_line(ingredients, "substantial carrot", "Composite", "F04")
    check_line(ingredients, "A16GB", "A16GM", "no universal percentage")


def test_known_gap_and_unknown_detail_are_different(evidence):
    base = evidence("missing-terms-and-generic-fallback")
    check_line(base, "F26.A07XE", "only when none", "F01", "F27", "F04")
    check_line(base, "A04KS", "A04KT", "F27.A000R", "without", "F26.A07XE")
    check_line(base, INTERPRETATION, "A03QX", "A0CHT#F28.A07GX", "omit", "F26.A07XD")
    check_line(base, INTERPRETATION, "market is unknown", "avoid the assumption")
    check_line(
        evidence("anses-codification-guidance"), "Add Other only", "cannot specify"
    )


def test_interpretations_do_not_extend_a_source_silently(evidence):
    process = evidence("process-facets")
    check_line(process, "IDATA", "turmeric powder", "A01AC#F28.A07LA")
    check_line(
        process, INTERPRETATION, "another identified food", "no applicable derivative"
    )
    check_line(
        evidence("processing-status"),
        INTERPRETATION,
        "no implicit heat status",
        "A02LV#F28.A07HS",
        "A02LV#F28.A0C0S",
    )
    check_line(evidence("light-and-diet-products"), INTERPRETATION, "unchanged energy")
    anses = evidence("anses-codification-guidance")
    check_line(anses, INTERPRETATION, "A16BR", "A044C", "recipe")
    check_line(anses, INTERPRETATION, "goose or duck", "mixture")


def test_reporting_and_validation_boundaries(evidence):
    implicit = evidence("implicit-vs-explicit-facets")
    check_line(implicit, "fallback", "BR06", "BR07", "Never invent")
    check_line(implicit, "CHEMON12", "acrylamide", "F33.A0C1A", "F33.A169D")
    assert "CHEMMON12" not in implicit
    facets = evidence("facet-coding-rules")
    check_line(facets, "one", "F33", "per legislative sub-list", "across")
    check_line(facets, "F10.A07VP", "F24", "microbiology")
    check_line(facets, "F24", "F25", "technical applicability", "implicit intended use")
    check_line(facets, INTERPRETATION, "F25", "after cooking")


def test_changes_with_ordinary_coding_consequences(evidence):
    base = evidence("base-term-selection")
    status = evidence("processing-status")
    check_line(status, "A0DCH", "deprecated", "A015P", "A013T")
    check_line(status, "A16GV", "F27", "unavailable", "Exposure")
    check_line(base, "dismissed as bases", "F08.A046P", "F09.A0EXH")
    check_line(evidence("process-facets"), "F28.A18TD", "without immersion")
    check_line(
        evidence("facet-coding-rules"), "Grilling alone", "F17.A07MV", "F17.A07ND"
    )
    check_line(
        evidence("packaging-facets"), "all known layers", "F19.A07PN", "without metal"
    )
    check_line(
        evidence("ingredient-facets"), "F04.A034G", "bitter chocolate", "F04.A0EQD"
    )


def test_specialised_uses_remain_scoped(evidence):
    production = evidence("production-method-facets")
    check_line(production, "F21.A18YL", "F21.A18YM", "Trichinella", "Missing evidence")
    sampling = evidence("animal-sampling-facets")
    check_line(sampling, "SIGMA", "F31", "A18GA", "post-mortem")
    check_line(sampling, "sampled vector", "F34.A057E", "host")
    check_line(sampling, "F02.A0C71", "appropriate base")
    check_line(
        evidence("base-term-selection"),
        "A18XN",
        "A18XP",
        "species",
        "feed material name",
    )


@pytest.mark.parametrize(
    "name", ["ingredient-facets", "code-string-format", "process-facets"]
)
def test_chocolate_subtype_is_explicit_in_adapted_examples(name):
    check_line(
        STORE.read_page(f"{name}.md").body,
        "known bitter chocolate",
        "A01PS#F04.A034G$F27.A01QE$F28.A07HP",
    )


def test_mixed_source_pages_preserve_distinct_authorities_and_conditions():
    """Scope follows each statement even on a general-purpose page."""
    from wiki_api.rules import read_register

    rows = {r["id"]: r for r in read_register(STORE.root)[1]}
    reply = rows["PROC-021"]
    extension = rows["PROC-022"]
    assert reply["family"] == "clarification" and reply["kind"] == "example"
    assert extension["family"] == "wiki" and extension["kind"] == "interpretation"
    assert reply["id"] in extension["depends"].split(",")
    assert any(e["source"] == "idata" for e in extension["evidence"])

    # Two ChemMon checks on the same guidance page have distinct scopes.
    assert rows["FAC-025"]["family"] == "foodex2"
    assert rows["FAC-025"]["scope"] == "general"
    assert rows["FAC-026"]["scope"] == "vmpr"
    assert rows["FAC-026"]["severity"] == "warning"
    assert rows["FAC-042"]["scope"] == "contaminants"
    assert rows["FAC-042"]["severity"] == "error"
    assert rows["FAC-042"]["collection"] == rows["FAC-026"]["collection"] == "2026"
    assert rows["PKG-007"]["kind"] == "requirement"
    assert rows["PKG-019"]["kind"] == "recommendation"
    assert "severity" not in rows["PKG-019"]
    assert rows["PKG-008"]["family"] == "wiki"
    assert rows["AN-029"]["evidence"][0] == {"source": "m2020", "pages": "11"}
    assert rows["AN-033"]["family"] == "supporting"
    assert rows["AN-036"]["family"] == "foodex2"
