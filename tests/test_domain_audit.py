"""Regression cases for collection-specific guidance and its visible evidence."""

import csv
from pathlib import Path

import pytest

from wiki_api.wiki_store import WikiStore

ROOT = Path(__file__).resolve().parents[1]
STORE = WikiStore(ROOT)


def guidance(name):
    page = STORE.read_page(name + ".md")
    text = STORE.prompt_content_for_context_pack(page)
    assert text
    return text


def has_line(text, *parts):
    return any(all(p in line for p in parts) for line in text.splitlines())


@pytest.mark.content
@pytest.mark.parametrize(
    "published,condition",
    [
        ("A031X#F33.A1ANZ", "A031X#F01.A057Z$F33.A1ANZ"),
        ("A02PS#F33.A1ANY", "BR06"),
        ("A02ZH#F27.A02LV$F27.A02MC$F33.A1ANY", "BR07"),
        ("A025K#F04.A01RG$F04.A01VA$F04.A01XJ$F33.A1ANS", "no explicit F01 or F27"),
    ],
)
def test_plan_three_separates_published_examples_from_structural_constraints(
    published, condition
):
    text = guidance("vmpr-foodex2")
    assert has_line(text, "Plan 3", "A1ANN", "CHEMON91", "warning")
    examples = text.split("### Published Plan 3", 1)[1]
    assert has_line(examples, "EFSA gives", published)
    follow_up = examples.split(published, 1)[1].split("EFSA gives", 1)[0]
    assert has_line(follow_up, "Wiki interpretation, not EFSA text", condition)
    assert has_line(text, "A01YM", "implicit or explicit")
    assert has_line(text, "A02PJ#F01.A057E", "ChemMon 2026 p33")
    assert "explicit `F01` mandatory, because" not in guidance(
        "domain-specific-validation"
    )


@pytest.mark.content
def test_vmpr_feed_blood_and_non_food_conditions():
    text = guidance("vmpr-foodex2")
    assert has_line(text, "A07TV", "A07TX", "multi-species")
    assert has_line(text, "F23.A07VF", "explicit child", "Do not guess")
    assert has_line(text, "Wiki interpretation", "whole blood", "edible blood")
    assert has_line(text, "A18LV", "A18LX", "2021 maintenance p7-8")
    page = STORE.read_page("domain-specific-validation.md").body
    assert "A0C60#F02.A0C63" not in page
    assert has_line(page, "A0C60#F02.A0ESP", "A0C60#F02.A0ESP$F01.A057E")


@pytest.mark.content
def test_submission_fields_and_event_checks_retain_their_scope():
    text = guidance("domain-specific-validation")
    assert has_line(
        text, "F26.A07XE", "sampMatCode", "sampMatText", "anMatCode", "anMatText"
    )
    assert has_line(text, "250-character", "sampMatCode", "anMatCode", "CompoundType")
    assert has_line(text, "CHEMON27", "warn", "VMPR", "pesticides")
    assert has_line(text, "CHEMON76", "sampEventId", "F01")
    assert has_line(text, "CHEMON92", "both", "VetDrugRes")
    assert has_line(text, "N371A", "A03PV", "CHEMON63", "A03PZ")
    assert has_line(text, "N317A", "origCountry", "sampMatCode")


@pytest.mark.content
def test_mycotoxin_matrix_field_and_grain_detail_have_different_status():
    text = guidance("contaminants-foodex2")
    assert has_line(text, "mycotoxins", "E.02", "mandatory", "important", "p94")
    assert "detailed grain classification is mandatory" not in text
    assert has_line(text, "Mycotoxins", "F21", "when known", "CHEMON17")


@pytest.mark.content
@pytest.mark.parametrize(
    "name", ["contaminants-foodex2", "domain-specific-validation", "packaging-facets"]
)
def test_phthalate_advice_is_separate_from_bisphenol_error(name):
    text = guidance(name).lower()
    assert has_line(text, "bisphenol", "f19", "chemon14", "error")
    assert has_line(text, "phthalates", "f19", "crucial", "recommend", "f18")
    assert has_line(text, "phthalates", "recommend", "f10.a18px")
    assert not has_line(text, "phthalates", "chemon14")


@pytest.mark.content
def test_pesticide_processing_does_not_override_identity():
    text = guidance("pesticides-foodex2")
    assert has_line(text, "F27", "composite", "BR04", "F04")
    assert has_line(text, "A03PV", "processed", "N028A", "N318A", "N027A")
    assert has_line(text, "A015P", "deprecated", "A0DCH")
    assert has_line(text, "CHEMON103", "unknown", "A07SE", "A0C6Y")


@pytest.mark.content
def test_separate_current_requirements_from_earlier_examples_and_forecasts():
    text = guidance("additives-flavourings-foodex2")
    assert has_line(text, "CHEMON39_b", "warning", "2025")
    assert has_line(text, "CHEMON39", "error", "2026")
    assert has_line(text, "CHEMON89", "category 13", "warning")
    assert has_line(text, "CHEMON86", "2027", "12.5", "14.1.5")
    assert has_line(text, "A02RH#F03.A06JA", "Wiki interpretation")
    text = guidance("contaminants-foodex2")
    assert has_line(text, "CHEMON90_a", "warning", "2026", "2027", "confirmation")
    assert has_line(text, "CHEMON90_b", "error", "resType=VAL")
    assert has_line(text, "CHEMON19", "RF-1078-001-PPP", "children")
    assert has_line(text, "CHEMON12", "A011L#F33.A169D", "A0C1A")
    assert not any(
        "CHEMMON12" in page.body
        for page in STORE.catalog()
        if STORE.page_category(page.name) == "domain_overlay"
    )


@pytest.mark.content
def test_all_scallop_rows_preserve_the_lookup_and_text_condition():
    text = guidance("domoic-acid-scallops")
    with (ROOT / "foodex2_docs/domoic_acid_scallops_mtx.csv").open(
        encoding="utf-8"
    ) as file:
        expected = [
            (
                r["scientific_name"],
                r["part_of_scallops"],
                r["sampMatCode"],
                r["sampMatText"],
            )
            for r in csv.DictReader(file)
        ]
    actual = [
        tuple(part.strip().strip("`") for part in line.split("|")[1:5])
        for line in text.splitlines()
        if line.startswith("| ") and "| `A" in line
    ]
    assert actual == expected
    assert sum("F26.A07XE" in row[2] for row in actual) == 6
    assert has_line(text, "strongly recommends", "sampMatText")
    assert has_line(text, "GBR15", "F26.A07XE", "requires")
    assert has_line(text, "Wiki interpretation", "Unknown identity")
