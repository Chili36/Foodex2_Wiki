"""Publications are untrusted evidence. All discovery tests are offline."""

import json
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from wiki_api import publication_monitor as monitor
from wiki_api import publication_sources as sources


ROOT = Path(__file__).resolve().parents[1]
DOI = "10.2903/sp.efsa.2025.en-9414"
NEW_DOI = "10.2903/sp.efsa.2026.en-10069"
FIRST = b"%PDF-1.6 First\n%%EOF"
SECOND = b"%PDF-1.6 Second\n%%EOF"


def sample_work(doi, **fields):
    return json.dumps(
        {
            "message": {
                "DOI": doi,
                "title": ["FoodEx2 maintenance"],
                "abstract": "Notes on the F01 source.",
                "deposited": {"date-time": "2025-01-02"},
                **fields,
            }
        }
    ).encode()


def publication(doi, year):
    return dict(
        doi=doi,
        family="maintenance",
        edition=str(year),
        title=f"FoodEx2 maintenance {year}",
        url=f"https://doi.org/{doi}",
    )


@pytest.fixture()
def scenario(tmp_path, monkeypatch):
    docs = tmp_path / "foodex2_docs"
    docs.mkdir()
    (docs / "old.pdf").write_bytes(FIRST)
    wiki = tmp_path / "raw/efsa-guidance"
    wiki.mkdir(parents=True)
    (wiki / "vmpr-foodex2.md").write_text(
        "Source old.pdf\nProcessed VMPR products require F01."
    )
    (tmp_path / "RUNTIME_RULES.md").write_text("Keep implicit sources.")
    existing = publication(DOI, 2024)
    baseline = [
        dict(
            doi=DOI,
            family="maintenance",
            edition="2024",
            listing_title=existing["title"],
            path="foodex2_docs/old.pdf",
            sha256=sources.digest(FIRST),
            metadata=sources.metadata(DOI, lambda _: sample_work(DOI)),
        )
    ]
    listings = {DOI: existing}
    monkeypatch.setattr(monitor, "scan_indexes", lambda fetch, save: (listings, []))
    monkeypatch.setattr(
        monitor,
        "_pages",
        lambda path: [
            "Source F01 is recommended."
            if path.read_bytes() == FIRST
            else "Source F01 is mandatory."
        ],
    )

    def scan(pdf=FIRST, **meta):
        def read(url):
            if "crossref.org" in url:
                return sample_work(url.partition("/works/")[2], **meta)
            return pdf

        job = monitor.Review(tmp_path, tmp_path / "local")
        job.scan(baseline, read)
        job.finish("scan")
        assert (docs / "old.pdf").read_bytes() == FIRST
        assert (wiki / "vmpr-foodex2.md").read_text().endswith("require F01.")
        return job

    return listings, baseline, scan


def test_register_matches_all_current_pdfs_and_no_terminology():
    register = json.loads(monitor.REGISTER.read_text())
    assert len({sources.identity(r) for r in register}) == len(register)
    assert {r["path"] for r in register} == {
        p.relative_to(ROOT).as_posix() for p in (ROOT / "foodex2_docs").glob("*.pdf")
    }
    for item in register:
        assert sources.digest((ROOT / item["path"]).read_bytes()) == item["sha256"]
        assert item["family"] in monitor.FAMILIES


def test_new_report_is_assessed_and_prior_evidence_preserved(scenario):
    listings, baseline, scan = scenario
    listings[NEW_DOI] = publication(NEW_DOI, 2025)
    job = scan(SECOND)
    row = job.rows[1]
    assert row["status"] == "review"
    assert row["against"] == baseline[0]["path"]
    assert row["citing_pages"] == ["vmpr-foodex2.md"]
    evidence = job.state / "evidence"
    assert (evidence / (row["baseline_sha256"] + ".pdf")).read_bytes() == FIRST
    assert (evidence / (row["candidate_sha256"] + ".pdf")).read_bytes() == SECOND
    detail = json.loads((evidence / row["assessment"]).read_text())
    assert detail["mode"] == "cumulative"
    assert detail["summary"]["prior_only"] == 1
    assert row["assessment"] in (job.state / "latest.md").read_text()
    assert baseline[0]["sha256"] == sources.digest(FIRST)


def test_same_doi_replacement_and_no_automatic_acceptance(scenario):
    _, _, scan = scenario
    unchanged = scan()
    assert unchanged.rows[0]["status"] == "unchanged"
    assert "assessment" not in unchanged.rows[0]
    change = scan(SECOND)
    assert change.rows[0]["signals"] == ["PDF bytes changed"]
    again = scan(SECOND)
    assert again.rows[0]["assessment"] == change.rows[0]["assessment"]
    assert len(list((again.state / "runs").iterdir())) == 3


def test_blocked_new_pdf_stays_pending_even_if_listing_disappears(
    scenario, monkeypatch
):
    listings, _, scan = scenario
    listings[NEW_DOI] = publication(NEW_DOI, 2025)
    blocked = scan(b"<html>not a PDF</html>")
    assert blocked.rows[0]["access"] == "metadata only"
    assert blocked.rows[1]["status"] == "pending"
    assert blocked.rows[1]["abstract_evidence"]
    assert "assessment" not in blocked.rows[1]
    assert blocked.issues
    listings.pop(NEW_DOI)
    incoming = blocked.state / "inbox" / blocked.rows[1]["inbox"]
    incoming.parent.mkdir()
    incoming.write_bytes(SECOND)
    monkeypatch.setattr(
        monitor, "_pages", lambda p: [DOI if p.read_bytes() == FIRST else NEW_DOI]
    )
    done = scan(b"<html>not a PDF</html>")
    assert done.rows[1]["status"] == "review"
    assert done.rows[1]["access"] == "local inbox"
    assert not done.issues


def test_correction_flagged_despite_unchanged_file_and_index_noise_ignored(scenario):
    _, _, scan = scenario
    assert scan(indexed="tomorrow").rows[0]["signals"] == []
    change = scan(**{"updated-by": [{"DOI": "correction"}]})
    assert change.rows[0]["status"] == "notice"
    assert "Crossref notices changed" in change.rows[0]["signals"]
    assert change.rows[0]["previous_metadata"]["notices"] == {}


def test_missing_index_or_bad_layout_cannot_look_current():
    def fetch(url):
        if url == sources.FEEDS["foodex2"]:
            raise OSError("offline")
        return b"<html>Moved</html>"

    pubs, errors = sources.scan_indexes(fetch, lambda *_: None)
    assert not pubs and len(errors) == 2


def test_missing_original_is_not_implicitly_rebaselined(scenario):
    _, baseline, scan = scenario
    baseline[0]["sha256"] = "0" * 64
    job = scan()
    assert job.issues and job.rows[0]["status"] == "pending"
    assert "No change detected" not in (job.state / "latest.md").read_text()


@pytest.mark.parametrize(
    "url",
    [
        "http://www.efsa.europa.eu/file",
        "file:///etc/hosts",
        "https://doi.org@localhost/",
        "https://efsa.europa.eu.example.org/file",
    ],
)
def test_unapproved_hosts_and_redirects_blocked(url):
    with pytest.raises(ValueError):
        sources.validate_url(url)
    reader = sources.PublicReader()
    reader._download = Mock(return_value=(301, url, b""))
    with pytest.raises(ValueError):
        reader("https://www.efsa.europa.eu/guide")
    reader._download.assert_called_once()


def test_incomplete_or_blank_extractions_are_rejected(monkeypatch, tmp_path):
    run = Mock(
        side_effect=[
            SimpleNamespace(stdout=s)
            for s in (
                "Pages: 2",
                "one page\f",
                "Pages: 1",
                "\f",
                "Pages: 3",
                "one\f\fthree\f",
            )
        ]
    )
    monkeypatch.setattr(monitor.subprocess, "run", run)
    for _ in range(2):
        with pytest.raises(ValueError, match="incomplete"):
            monitor._pages(tmp_path / "test.pdf")
    assert monitor._pages(tmp_path / "test.pdf") == ["one", "", "three"]


def test_mismatched_metadata_is_not_evidence():
    with pytest.raises(ValueError, match="mismatched"):
        sources.metadata(DOI, lambda _: sample_work(NEW_DOI))
    with pytest.raises(ValueError, match="Zenodo"):
        sources.zenodo_release(
            {"latest": "https://zenodo.org/", "concept": "1"},
            lambda _: b'{"conceptrecid":"2"}',
        )


def test_no_network_for_offline_comparisons(scenario, monkeypatch, tmp_path):
    monkeypatch.setattr(
        monitor, "PublicReader", lambda: pytest.fail("unexpected network")
    )
    candidate = tmp_path / "updated.pdf"
    candidate.write_bytes(SECOND)
    status = monitor.main(
        [
            "--candidate",
            str(candidate),
            "--against",
            str(tmp_path / "foodex2_docs/old.pdf"),
            "--family",
            "chemmon",
            "--root",
            str(tmp_path),
            "--state-dir",
            str(tmp_path / "local"),
        ]
    )
    assert status == 0
    assert (tmp_path / "local/candidate.md").is_file()
    assert not (tmp_path / "local/latest.json").exists()


def test_mismatched_cover_is_held_for_review(scenario, monkeypatch):
    _, _, scan = scenario
    monkeypatch.setattr(monitor, "_pages", lambda _: [NEW_DOI])
    job = scan(SECOND)
    assert job.rows[0]["status"] == "pending"
    assert "assessment" not in job.rows[0]
    assert NEW_DOI in job.issues[0]


def test_zenodo_new_version_and_tampered_content(scenario):
    import hashlib

    _, baseline, scan = scenario
    root = scan().root
    row = {
        **baseline[0],
        "concept": "42",
        "latest": "https://zenodo.org/api/records/12/versions/latest",
        "url": "https://doi.org/10.5281/zenodo.42",
        "metadata": {"version": "v1"},
    }
    row.pop("doi")
    row.pop("listing_title")
    file = {
        "key": "guide.pdf",
        "size": len(SECOND),
        "links": {"self": "https://zenodo.org/files/guide.pdf"},
        "checksum": "md5:" + hashlib.md5(SECOND, usedforsecurity=False).hexdigest(),
    }
    data = {
        "status": "published",
        "conceptrecid": "42",
        "id": 13,
        "files": [file],
        "metadata": {"version": "v2", "access_right": "open"},
    }
    for contents, status in [(SECOND, "review"), (FIRST, "pending")]:
        review = monitor.Review(root, root / "example")
        record = {
            "status": "unchanged",
            "signals": [],
            "family": "training",
            "title": "guide.pdf",
        }

        def fetch(url):
            return json.dumps(data).encode() if url == row["latest"] else contents

        review._check(row, row, [row], fetch, record)
        assert record["status"] == status


def test_access_denial_stops_other_attempts_at_same_host():
    reader = sources.PublicReader()
    reader._download = Mock(return_value=(403, "", b""))
    for name in ("a", "b"):
        with pytest.raises(OSError):
            reader(f"https://www.efsa.europa.eu/{name}")
    reader._download.assert_called_once()


def test_against_same_edition_before_later_document():
    older = publication("earlier", "2024")
    later = publication("later", "2026")
    candidate = publication("new", "2025")
    assert monitor.predecessor(candidate, [later, older]) is older
    assert monitor.predecessor(candidate, [later]) is None
