"""Offline anchor examples from the two EFSA indexes and possible future editions."""

import pytest

from wiki_api.publication_discovery import discover


SITE = "https://www.efsa.europa.eu"
FOOD = SITE + "/en/data/data-standardisation"
CHEM = SITE + "/en/resources/data-collection-chemicals"
WILEY = "https://efsa.onlinelibrary.wiley.com/doi"


def test_real_link_patterns_and_reporting_years():
    html = f"""
        <a href="{WILEY}/epdf/10.2903/sp.efsa.2015.EN-804">
          The food classification and description system FoodEx2 (revision 2)</a>
        <a href="{WILEY}/abs/10.2903/sp.efsa.2026.EN-10069">FoodEx2 maintenance 2025</a>
        <a href="{WILEY}/10.2903/sp.efsa.2019.EN-1584">FoodEx2 maintenance 2016‐2018</a>
        <a href="{WILEY}/10.2903/sp.efsa.2018.EN-1437">Training on FoodEx2</a>
        <a href="/sites/default/files/FoodEx2-presentation-1-180926.pdf">FoodEx2 1st webinar slides</a>
        <a href="/sites/default/files/FoodEx2-presentation-2-181003.pdf">FoodEx2 2nd webinar slides</a>
    """
    rows = discover(html, FOOD)
    assert [(row["family"], row["edition"]) for row in rows] == [
        ("foodex2", "revision-2"),
        ("maintenance", "2025"),
        ("maintenance", "2016-2018"),
        ("training", ""),
        ("training", ""),
        ("training", ""),
    ]
    assert rows[1] == {
        "family": "maintenance",
        "edition": "2025",
        "title": "FoodEx2 maintenance 2025",
        "url": f"{WILEY}/abs/10.2903/sp.efsa.2026.EN-10069",
        "doi": "10.2903/sp.efsa.2026.en-10069",
    }
    assert (
        rows[-1]["url"]
        == SITE + "/sites/default/files/FoodEx2-presentation-2-181003.pdf"
    )
    assert rows[-1]["doi"] == ""


def test_chemical_monitoring_guidance_among_other_annual_reports():
    html = f"""
        <a href="{WILEY}/10.2903/sp.efsa.2026.EN-9911">Chemical monitoring guidance: 2026 data collection</a>
        <a href="/en/supporting/pub/en-9245">Chemical monitoring reporting guidance: 2025 data collection</a>
        <a href="/older" aria-label="Guidance for reporting chemical monitoring data (2024)">2024</a>
        <a href="/ssd">Standard Description ver. 2.0</a>
        <a href="/exchange">Guidance on Data Exchange version 2.0</a>
        <a href="/excel">MS Excel based tools used for reporting chemical monitoring data</a>
        <a href="/other" title="Annual report on veterinary medicinal product residues">2024</a>
    """
    assert [(r["family"], r["edition"]) for r in discover(html, CHEM)] == [
        ("chemmon", "2026"),
        ("chemmon", "2025"),
        ("chemmon", "2024"),
    ]


def test_new_editions_are_not_limited_to_known_titles_or_ids():
    html = """
        <a href="next">FoodEx 2&nbsp;<b>annual update</b> 2027</a>
        <a href="/new" title="FoodEx2 (revision 3.1)">Download</a>
        <a href="/other">New coding recommendations for FoodEx2</a>
        <a href="/newest"><img alt="ChemMon reporting guidelines 2028"></a>
    """
    rows = discover(html, FOOD)
    assert [r["edition"] for r in rows] == ["2027", "revision-3.1", "", "2028"]
    assert [r["family"] for r in rows] == [
        "maintenance",
        "foodex2",
        "foodex2",
        "chemmon",
    ]
    assert rows[0]["url"] == SITE + "/en/data/next"
    assert rows[0]["title"] == "FoodEx 2 annual update 2027"


def test_distinct_documents_in_one_year_survive_duplicate_links():
    html = f"""
        <a href="{WILEY}/epdf/10.2903/sp.efsa.2027.EN-12345?download=1">FoodEx2 maintenance 2026</a>
        <a href="https://doi.org/10.2903%2Fsp.efsa.2027.en-12345">FoodEx2 annual maintenance 2026</a>
        <a href="{WILEY}/10.2903/sp.efsa.2027.EN-12346">FoodEx2 maintenance 2026, corrected</a>
        <a href="/slides.pdf#page=1">FoodEx2 webinar slides 2026</a>
        <a href="/slides.pdf#page=2">FoodEx2 webinar slides 2026</a>
    """
    rows = discover(html, FOOD)
    assert [r["doi"] for r in rows] == [
        "10.2903/sp.efsa.2027.en-12345",
        "10.2903/sp.efsa.2027.en-12346",
        "",
    ]
    assert rows[0]["url"].endswith("EN-12345?download=1")


def test_tools_and_non_publication_content_are_excluded():
    html = """
        <a href="/catalogue" title="FoodEx2">FoodEx2 Catalogue Browser User Guide</a>
        <a href="/terms" title="FoodEx2 terminology">FoodEx2</a>
        <a href="/app">EFSA FoodEx2 Smart Coding Application User Guide</a>
        <a href="/ict">EFSA FoodEx2 Interpreting and Checking Tool user guide</a>
        <script>const text = '<a href="/file">FoodEx2 maintenance 2025</a>';</script>
        <!-- <a href="/removed">FoodEx2 maintenance 2025</a> -->
    """
    assert discover(html, FOOD) == []


def test_index_navigation_does_not_hide_new_guidance_or_release_notes():
    html = f"""
        <a href="{FOOD}#documents">FoodEx2</a>
        <a href="/guide">Guidance on the application of FoodEx2 (rev. 3)</a>
        <a href="/notes">2027 FoodEx2 release notes</a>
    """
    assert [(r["family"], r["edition"]) for r in discover(html, FOOD)] == [
        ("foodex2", "revision-3"),
        ("maintenance", "2027"),
    ]


def test_doi_year_does_not_supply_an_unknown_edition():
    html = f'<a href="{WILEY}/10.2903/sp.efsa.2028.EN-12345">FoodEx2 maintenance</a>'
    assert discover(html, FOOD)[0]["edition"] == ""


@pytest.mark.parametrize(
    "href",
    [
        "",
        "#section",
        "javascript:void(0)",
        "file:///local",
        "data:text/html,test",
        "http://www.efsa.europa.eu/publication",
        "//other.example/report.pdf",
        "https://www.efsa.europa.eu.other.example/report",
        "https://doi.org@other.example/",
        "https://name@doi.org/path",
        "https://doi.org:444/path",
        "https://[bad/report",
        "https://doi.org\\@other.example/",
        "https://do&#9;i.org/document",
    ],
)
def test_untrusted_or_malformed_links_are_ignored(href):
    assert discover(f'<a href="{href}">FoodEx2 maintenance 2027</a>', FOOD) == []
