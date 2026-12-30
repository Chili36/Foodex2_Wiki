"""Read-only end-to-end checks for the same Markdown on every surface."""

from pathlib import Path
import json

import pytest

from wiki_api import rules
from wiki_api.policy import build_policy_contract
from wiki_api.publication_impact import assess
from wiki_api.publication_monitor import Review
from wiki_api.rule_register import main
from wiki_api.wiki_store import WikiStore

ROOT = Path(__file__).resolve().parents[1]
DEFS, RECORDS = rules.read_register(ROOT)
STORE = WikiStore(ROOT)


def test_all_accepted_sources_and_rule_locations_match():
    rules.check_files(ROOT, DEFS)
    assert {v["family"] for v in DEFS.values()} == rules.FAMILIES
    assert {v["family"] for v in RECORDS} <= rules.FAMILIES
    assert len({r["id"] for r in RECORDS}) == len(RECORDS)
    assert DEFS["m2025"]["published"] == 2026
    assert DEFS["m2025"]["edition"] == "2025"
    assert DEFS["cm2025"]["family"] != DEFS["m2025"]["family"]
    pages = {p.name: p for p in STORE.catalog()}
    for row in RECORDS:
        page = pages[row["page"]]
        assert page.source_tier
        assert (
            "\n".join(page.content.splitlines()[row["line"] - 1 : row["end"]])
            == row["text"]
        )
        for ref in row["evidence"]:
            doc = DEFS[ref["source"]]
            if "path" in doc:
                assert Path(doc["path"]).name in [
                    Path(src).name for src in page.sources
                ]


def test_a_prose_page_keeps_its_sources_and_a_tagged_page_its_labels():
    page = STORE.read_page("chemical-monitoring-foodex2.md")
    for content in [
        STORE.clean_content_for_model(page),
        STORE.prompt_content_for_context_pack(page),
    ]:
        line = next(s for s in content.splitlines() if "not yet declared" in s)
        assert "ChemMon 2025 p33; ChemMon 2026 p32" in line
        assert "<!--" not in content and " · " not in content
    page = STORE.read_page("contaminants-foodex2.md")
    content = STORE.prompt_content_for_context_pack(page)
    warning = next(s for s in content.splitlines() if "CHEMON90_a is a warning" in s)
    assert "2026" in warning and "ChemMon 2026 p41, p137" in warning
    assert "Historical forecast for CHEMON90_a in the 2025 edition" in content
    assert "awaits confirmation" in content
    assert "Wiki interpretation, not EFSA text" in content
    # A page that still carries tags shows them as short labels.
    page = STORE.read_page("domain-specific-validation.md")
    content = STORE.prompt_content_for_context_pack(page)
    assert (
        "DOM-023 · ChemMon 2026 p41,137 · chemmon · check · warning · review 2027"
        in content
    )
    assert "<!--" not in content


@pytest.mark.parametrize(
    "bad",
    [
        "X-1 invented:41 general guidance",
        "X-1 cm2026:159 chemmon requirement",
        "X-1 core:9-7 general guidance",
        "X-1 core general guidance",
        "X-1 cm2026:41 general requirement",
        "X-1 cm2026:41 chemmon requirement collection=2025",
        "X-1 cm2026:41 chemmon forecast review=2027",
        "X-1 cm2026:41 chemmon forecast status=pending",
        "X-1 cm2026:41 chemmon check severity=maybe",
        "X-1 wiki general requirement",
        "X-1 observed validation requirement",
        "X-1 core:1-999999999 general definition",
        "X-1 anses:12 general requirement",
        "X-1 core:24 general interpretation",
        "X-1 wiki arbitrary guidance",
        "X-1 core:24 general guidance status=superseded status=active",
    ],
)
def test_bad_provenance_fails_closed(bad):
    with pytest.raises(ValueError):
        rules.parse(f"<!-- rule: {bad} -->", DEFS)


@pytest.mark.parametrize(
    "extra",
    [
        "- A new obligation with no evidence.",
        "<!-- rule: T1 core:47 general guidance -->\n- Duplicate.",
        "<!-- rule: T2 core:47 general guidance depends=TT -->\n- Missing.",
        "<!-- rule: T2 core:47 general guidance replaces=T1 -->\n- Active.",
        "<!-- rule: T2 wiki general policy -->\n- EFSA rule: do this.",
        "<!-- rule: T2 core:47 general guidance -->\n- Wiki interpretation, not EFSA text: do that.",
        "<!-- rule: T2 wiki general policy -->",
    ],
)
def test_register_rejects_missing_duplicate_or_misattributed_units(extra):
    text = "## Checks\n<!-- rule: T1 core:46 general guidance -->\n- A rule.\n"
    with pytest.raises(ValueError):
        rules.register({"demo.md": text + extra}, DEFS)


def test_active_superseded_and_forecast_are_searchable_separately():
    page = (
        "## Copper\n"
        "<!-- rule: OCC-022 cm2026:41,137 chemmon check severity=warning"
        " collection=2026 topic=copper review=2027 replaces=OCC-023 -->\n"
        "- EFSA rule: CHEMON90_a is a warning in 2026. (ChemMon 2026 p41, p137)\n"
        "<!-- rule: OCC-023 cm2025:129+cm2026:137 chemmon forecast status=superseded"
        " collection=2025 review=2026 topic=copper -->\n"
        "- Historical forecast for CHEMON90_a in the 2025 edition. (ChemMon 2025 p129)\n"
        "<!-- rule: OCC-024 cm2026:137 chemmon forecast status=pending"
        " collection=2026 review=2027 topic=copper depends=OCC-022 -->\n"
        "- The proposed CHEMON90_a change awaits confirmation. (ChemMon 2026 p137)\n"
    )
    records = rules.register({"demo.md": page}, DEFS)
    rows = list(rules.select(records, "CHEMON90_a", scope="chemmon"))
    assert any(
        r["id"] == "OCC-022"
        and r["severity"] == "warning"
        and r["collection"] == "2026"
        and r["replaces"] == "OCC-023"
        for r in rows
    )
    assert any(r["id"] == "OCC-023" and r["status"] == "superseded" for r in rows)
    (pending,) = rules.select(rows, status="pending", review="2027")
    assert pending["kind"] == "forecast" and "severity" not in pending
    assert not list(rules.select(rows, collection="2027", status="active"))


def test_structured_policy_references_real_authored_text():
    policy = build_policy_contract()
    for items in (
        policy["binding_rules"],
        policy["constitution"],
        policy["decision_procedure"],
        policy["tie_break_rules"],
        policy["anti_patterns"],
    ):
        for item in items:
            key = item["provenance"].split(" ")[0].lstrip("[")
            (row,) = rules.select(RECORDS, id=key)
            assert (item.get("id") or item["name"]) in row["text"]
            assert row["family"] == "wiki"


def test_publication_links_by_checksum_number_and_dependency(tmp_path):
    job = Review(ROOT, tmp_path)
    old = "CHEMON90_a F20 or F28 will become an error in 2026."
    new = "CHEMON90_a F20 or F28 will become an error in 2027."
    assessment = assess([old], [new], job.wiki, "chemmon")
    job.dependencies.trace(assessment, None, "unknown")
    links = assessment["changes"][0]["rule_links"]
    assert "CHEMON90_a" in links["DOM-023"]
    assessment = assess(["BR10 applies."], ["BR10 no longer applies."], job.wiki, "validation")
    job.dependencies.trace(assessment, None, "unknown")
    assert "depends on BR-017" in assessment["changes"][0]["rule_links"]["BR-018"]
    # No rule number or matching words. Only the exact cited PDF may establish this edge.
    data = assess(
        [""] * 136 + ["A completely different sentence."], ["Revision."], {}, "chemmon"
    )
    sha = next(k for k, v in job.dependencies.by_digest.items() if v == "cm2026")
    job.dependencies.trace(data, sha, "unknown")
    assert any("DOM-023" in c["rule_links"] for c in data["changes"])
    job.dependencies.trace(data, "unknown", "unknown")
    assert not data["affected_rules"]


def test_draft_rule_locations_never_substitute_for_live_lines(tmp_path):
    raw = tmp_path / "raw/efsa-guidance"
    raw.mkdir(parents=True)
    (raw / "earlier.md").write_text("Guidance.")
    (tmp_path / "RUNTIME_RULES.md").write_text("Earlier policy.")
    review = Review(tmp_path, tmp_path / "out", ROOT)
    assert review.rule_context["checkout"] == "separate proposal"
    assert not review.dependencies.by_line
    assert (
        Review(ROOT, tmp_path / "out", tmp_path).rule_context["checkout"]
        == "inspected wiki"
    )


def test_command_exports_both_source_and_status(capsys):
    main(["--root", str(ROOT), "--format", "json", "--id", "DOM-023"])
    result = json.loads(capsys.readouterr().out)
    assert result["sources"]["cm2026"]["family"] == "reporting"
    assert result["rules"][0]["scope"] == "chemmon"
    main(["--root", str(ROOT), "--format", "html", "--source", "idata"])
    html = capsys.readouterr().out
    assert "TYPE-008" in html and "{{DATA}}" not in html and "DOM-023" not in html


def test_every_rule_on_a_selected_coding_page_is_kept_in_context():
    for page in STORE.catalog():
        text = STORE.prompt_content_for_context_pack(page)
        if text is not None:
            for rule in rules.select(RECORDS, page=page.name):
                assert rules.label(rule, DEFS) in text, rule["id"]


def test_doctor_surfaces_review_queue_separately_from_earlier_findings():
    from wiki_api.doctor import run_doctor, _render_text

    report = run_doctor(ROOT)
    summary = report.source_coverage["rule_register"]
    assert summary["entries"] == len(RECORDS)
    assert "DOM-007" in summary["conflicts"]
    assert "active conflicts" in _render_text(report)


def test_a_page_written_as_plain_prose_needs_no_tags():
    prose = "# Page\n\n## Section\n\nA paragraph a person wrote. (EFSA guidance p20)\n\nAnother one.\n"
    assert rules.register({"prose.md": prose}, DEFS) == []


def test_a_tagged_page_still_reports_an_untagged_statement():
    text = "## Checks\n<!-- rule: T1 core:46 general guidance -->\n- A rule.\n\n- Untagged.\n"
    with pytest.raises(ValueError):
        rules.register({"demo.md": text}, DEFS)
