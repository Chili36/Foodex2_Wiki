from __future__ import annotations

import pytest

import re
import shutil
from pathlib import Path

from wiki_api.doctor import _check_log_chronology, run_doctor
from wiki_api.rag_index import build_wiki_rag_chunks
from wiki_api.wiki_store import WikiStore


REPO_ROOT = Path(__file__).resolve().parent.parent

# The subset of the real wiki root that WikiStore actually reads. Copying just
# this (rather than the whole repo, which includes .venv/foodex2_docs PDFs
# etc.) keeps the corruption tests fast while still exercising a real wiki.
_WIKI_ROOT_DOCS = (
    "README.md",
    "PROJECT_CONTEXT.md",
    "KNOWLEDGE_ARCHITECTURE.md",
    "WIKI_ARCHITECTURE_FOR_MODELS.md",
    "INGEST_WORKFLOW.md",
    "MAINTENANCE_WORKFLOW.md",
    "SCHEMA.md",
    "RUNTIME_RULES.md",
    "index.md",
    "log.md",
)


def _copy_wiki_root(tmp_path: Path) -> Path:
    """Copy the real wiki's pages into tmp_path so a test can corrupt one page
    in isolation without mutating the repo."""
    for name in _WIKI_ROOT_DOCS:
        shutil.copy2(REPO_ROOT / name, tmp_path / name)
    shutil.copytree(
        REPO_ROOT / "raw" / "efsa-guidance",
        tmp_path / "raw" / "efsa-guidance",
    )
    shutil.copytree(REPO_ROOT / "docs", tmp_path / "docs", ignore=shutil.ignore_patterns("source-coverage.json", "superpowers"))
    return tmp_path


def test_wiki_doctor_passes_with_no_errors() -> None:
    report = run_doctor(REPO_ROOT)

    assert report.errors == []


def test_doctor_checks_source_coverage_by_default(tmp_path: Path) -> None:
    root = _copy_wiki_root(tmp_path)
    sources = root / "foodex2_docs"
    sources.mkdir()
    (sources / "new-source.md").write_text("A source not yet ingested.")

    report = run_doctor(root)

    assert report.source_coverage["source_count"] == 1
    assert report.source_coverage["audit_status"] == "not_run"
    assert not any(issue.check == "source_coverage" for issue in report.warnings)


@pytest.mark.content
def test_raw_facet_guidance_preserves_f01_and_f04_exceptions() -> None:
    constraints = (
        REPO_ROOT / "raw" / "efsa-guidance" / "term-type-facet-constraints.md"
    ).read_text(encoding="utf-8")

    assert "No `F01` or `F04`" not in constraints
    assert "`F01` when narrowing a generic implicit source" in constraints
    assert "`F04` is only for minor added ingredients (`BR12`)" in constraints


@pytest.mark.content
def test_br26_guidance_cannot_be_used_to_drop_a_stated_process() -> None:
    process_rules = (
        REPO_ROOT / "raw" / "efsa-guidance" / "process-validation-rules.md"
    ).read_text(encoding="utf-8")

    assert "Preserve every process stated by the sample" in process_rules
    assert "BR26 is inactive in the observed ICT call path" in process_rules
    assert "must apply BR26" not in process_rules


def test_maintenance_workflow_is_registered_as_orientation() -> None:
    store = WikiStore(REPO_ROOT)
    page = store.read_page("MAINTENANCE_WORKFLOW.md")

    assert store.page_category(page.name) == "orientation"
    assert page.summary.startswith("Deterministic and LLM-assisted maintenance workflow")


def test_log_chronology_check_flags_out_of_order_entries(tmp_path: Path) -> None:
    (tmp_path / "log.md").write_text(
        """---
title: "Wiki Log"
---

# Log

## [2026-06-10] maintenance | Older entry

- Older.

## [2026-06-12] ingest | Newer entry

- Newer.
""",
        encoding="utf-8",
    )

    issues = list(_check_log_chronology(WikiStore(tmp_path)))

    assert len(issues) == 1
    assert issues[0].check == "log_chronology"


def test_doctor_flags_corrupted_selection_policy(tmp_path):
    root = _copy_wiki_root(tmp_path)
    policy_path = root / "raw" / "efsa-guidance" / "selection-policy.md"
    policy_path.write_text(
        "---\ntitle: \"Selection Skeleton Policy\"\nlast_updated: \"2026-07-05\"\n"
        "source_tier: \"local_policy\"\n---\n\n# Selection Skeleton Policy\n\nNo block.\n"
    )
    report = run_doctor(root)
    checks = {issue.check for issue in report.errors}
    assert "selection_policy" in checks


def test_doctor_passes_selection_policy_on_real_wiki():
    report = run_doctor(".")
    assert "selection_policy" not in {issue.check for issue in report.errors}


def test_doctor_flags_missing_select_when(tmp_path):
    root = _copy_wiki_root(tmp_path)
    page_path = root / "raw" / "efsa-guidance" / "base-term-selection.md"
    original = page_path.read_text(encoding="utf-8")
    stripped = re.sub(
        r"\nselect_when: >-\n(?:  .*\n)+",
        "\n",
        original,
        count=1,
    )
    assert stripped != original, "select_when frontmatter block was not found/stripped"
    page_path.write_text(stripped, encoding="utf-8")

    report = run_doctor(root)
    matching = [
        issue
        for issue in report.errors
        if issue.check == "selection_metadata" and issue.location == "base-term-selection.md"
    ]
    assert matching, report.errors


def test_doctor_passes_selection_metadata_on_real_wiki():
    report = run_doctor(".")
    assert "selection_metadata" not in {issue.check for issue in report.errors}


def test_doctor_flags_missing_selector_guidance(tmp_path):
    root = _copy_wiki_root(tmp_path)
    policy_path = root / "raw" / "efsa-guidance" / "selection-policy.md"
    policy_path.write_text(
        "---\ntitle: \"Selection Skeleton Policy\"\nlast_updated: \"2026-07-05\"\n"
        "source_tier: \"local_policy\"\n---\n\n# Selection Skeleton Policy\n\n"
        "## Policy Block\n\n"
        "```yaml\n"
        "skeleton_version: 1\n"
        "required_roles:\n"
        "  base_term:\n"
        "    members:\n"
        "      - base-term-selection.md\n"
        "    default: base-term-selection.md\n"
        "drop_pages:\n"
        "  - \"maintenance-*\"\n"
        "```\n"
    )
    report = run_doctor(root)
    checks = {issue.check for issue in report.errors}
    assert "selection_policy" in checks
