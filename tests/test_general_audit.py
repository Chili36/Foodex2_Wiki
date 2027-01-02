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


@pytest.mark.content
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


@pytest.mark.content
def test_known_gap_and_unknown_detail_are_different(evidence):
    base = evidence("missing-terms-and-generic-fallback")
    check_line(base, "F26.A07XE", "only when none", "F01", "F27", "F04")
    check_line(base, "A04KS", "A04KT", "F27.A000R", "without", "F26.A07XE")
    check_line(base, INTERPRETATION, "A03QX", "A0CHT#F28.A07GX", "omit", "F26.A07XD")
    check_line(
        evidence("anses-codification-guidance"), "Add Other only", "cannot specify"
    )


@pytest.mark.content
def test_index_distinguishes_market_knowledge_from_marketing_claims():
    principles = "\n".join(STORE.guiding_principles())
    check_line(
        principles,
        "stated facts",
        "marketing",
        "detail is missing",
        "overwhelmingly normal",
        "state the assumption",
    )
    assert "rather than by local commercial assumptions" not in principles


@pytest.mark.content
def test_market_default_is_used_and_disclosed_before_generic_fallback(evidence):
    guidance = evidence("missing-terms-and-generic-fallback")
    check_line(
        guidance,
        INTERPRETATION,
        "overwhelmingly the normal one",
        "code that option",
        "detail was assumed",
    )
    check_line(
        guidance,
        "generic term with `F26.A07XD` only when the market has no such default",
        "text points to another option",
    )
    # An unnamed market alone must not veto an otherwise reliable default (#94).
    assert not any(
        "market is unknown" in line and "avoid the assumption" in line
        for line in guidance.splitlines()
    )


@pytest.mark.content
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


@pytest.mark.content
def test_alternatives_are_an_anses_convention_and_mixtures_are_distinct(evidence):
    anses = evidence("anses-codification-guidance")
    check_line(anses, "ANSES", "goose or duck confit", "F27", "ANSES guidance p58")
    check_line(anses, "EFSA", "F27", "mixtures", "EFSA guidance p36")
    check_line(anses, INTERPRETATION, "goose or duck", "mixture")
    assert "unless the reporting context adopts this convention" not in anses


@pytest.mark.content
def test_packaging_layers_and_separate_parts_have_different_guidance(evidence):
    packaging = evidence("packaging-facets")
    check_line(packaging, "all known layers", "F19.A07PN", "without metal")
    check_line(packaging, "F19", "repeatable", "one descriptor", "EFSA guidance p36")
    check_line(packaging, "A0B98", "separate parts", "metal can", "plastic")


@pytest.mark.content
def test_derivative_source_exception_and_local_validation_are_distinct(evidence):
    for name in ("RUNTIME_RULES", "term-type-facet-constraints"):
        page = evidence(name)
        check_line(page, "normally", "F27", "F01", "fallback", "p49")
        check_line(page, "local validator", "exactly one", "implicit or explicit", "BR06")


@pytest.mark.content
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


@pytest.mark.content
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
        evidence("ingredient-facets"), "F04.A034G", "bitter chocolate", "F04.A0EQD"
    )


@pytest.mark.content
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


@pytest.mark.content
@pytest.mark.parametrize(
    "name", ["ingredient-facets", "code-string-format", "process-facets"]
)
def test_chocolate_subtype_is_explicit_in_adapted_examples(name):
    check_line(
        STORE.read_page(f"{name}.md").body,
        "known bitter chocolate",
        "A01PS#F04.A034G$F27.A01QE$F28.A07HP",
    )


@pytest.mark.content
def test_mixed_source_pages_preserve_distinct_authorities_and_conditions(evidence):
    """A source, a wiki interpretation and a domain condition stay distinguishable in the text."""
    process = evidence("process-facets")
    check_line(process, "EFSA IDATA", "A01AC#F28.A07LA")
    check_line(process, INTERPRETATION, "extend the turmeric example", "spray-dried extract")
    assert not any(
        INTERPRETATION in line and "IDATA clarification for turmeric powder is" in line
        for line in process.splitlines()
    )
    facets = evidence("facet-coding-rules")
    check_line(facets, "CHEMON91", "single VMPR class", "ChemMon 2026 p137")
    check_line(facets, "CHEMON12", "acrylamide", "ChemMon 2026 p42, p91, p117")
    packaging = evidence("packaging-facets")
    check_line(packaging, "EFSA rule:", "bisphenols", "mandatory", "CHEMON14")
    check_line(packaging, "PAH", "recommends", "CHEMON15", "does not require")
    check_line(packaging, INTERPRETATION, "Do not invent a packaging material")
    anses = evidence("anses-codification-guidance")
    check_line(anses, "Add Other only", "2020 maintenance p11")
    check_line(anses, "ANSES suggests", "harmonisation convention")
    check_line(anses, "EFSA extends", "non-negligible minority", "EFSA guidance p50")
