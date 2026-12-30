"""The token baseline measures what each endpoint sends, without a model call."""

from pathlib import Path
import json

import pytest

from wiki_api import token_baseline
from wiki_api.librarian import build_selection_system_prompt_for_store
from wiki_api.policy import build_policy_contract
from wiki_api.wiki_store import WikiStore

ROOT = Path(__file__).resolve().parents[1]
STORE = WikiStore(ROOT)


def case(*pages):
    return {"id": "T-1", "labels": {"must_have": list(pages)}}


def pack(name):
    return STORE.prompt_content_for_context_pack(STORE.read_page(name))


def test_context_pack_case_counts_runtime_rules_and_each_must_have_page_once():
    report = token_baseline.measure(
        STORE, selection_cases=[case("process-facets.md", "process-facets.md")], ask_cases=[]
    )
    expected = len(pack("RUNTIME_RULES.md")) + len(pack("process-facets.md"))
    packs = report["endpoints"]["context-pack"]["pack_chars"]
    assert packs == {"mean": expected, "median": expected, "max": expected}
    assert report["endpoints"]["context-pack"]["mean_pages"] == 2


def test_ask_case_counts_the_answerer_view_of_its_pages_only():
    report = token_baseline.measure(
        STORE, selection_cases=[], ask_cases=[case("maintenance-2024.md")]
    )
    page = STORE.read_page("maintenance-2024.md")
    expected = len(STORE.clean_content_for_model(page))
    assert report["endpoints"]["ask"]["pack_chars"]["max"] == expected
    assert report["endpoints"]["ask"]["mean_pages"] == 1


def test_fixed_cost_is_the_selector_prompt_and_the_policy_contract():
    report = token_baseline.measure(STORE, selection_cases=[], ask_cases=[])
    system = build_selection_system_prompt_for_store(store=STORE, additional_page_limit=None)
    endpoints = report["endpoints"]
    assert endpoints["context-pack"]["selector_fixed_chars"] == len(system) + len(
        STORE.selector_catalog("coding")
    )
    assert endpoints["ask"]["selector_fixed_chars"] == len(system) + len(
        STORE.selector_catalog("ask")
    )
    assert endpoints["context-pack"]["response_fixed_chars"] == len(
        json.dumps(build_policy_contract(), ensure_ascii=False)
    ) + len(json.dumps(STORE.guiding_principles(), ensure_ascii=False))


def test_label_share_is_the_part_of_a_pack_taken_by_rule_labels():
    report = token_baseline.measure(
        STORE, selection_cases=[case("policy-contract.md")], ask_cases=[]
    )
    share = report["endpoints"]["context-pack"]["label_share"]
    assert 0.05 < share < 0.4
    row = next(p for p in report["pages"] if p["page"] == "policy-contract.md")
    assert "[POL-033 ·" in pack("policy-contract.md")
    assert 0 < row["label_chars"] < row["context_pack_chars"]
    # A page written as prose carries no labels at all.
    prose = next(p for p in report["pages"] if p["page"] == "business-rules.md")
    assert prose["label_chars"] == 0


def test_pages_are_listed_largest_first_with_the_revision_they_were_read_at():
    report = token_baseline.measure(STORE, selection_cases=[], ask_cases=[])
    sizes = [p["ask_chars"] for p in report["pages"]]
    assert sizes == sorted(sizes, reverse=True)
    assert report["knowledge_revision"] == STORE.knowledge_revision()
    assert report["wiki"]["ask_chars"] == sum(sizes)


def test_a_case_that_names_a_missing_page_fails_instead_of_undercounting():
    with pytest.raises(ValueError, match="T-1.*no-such-page.md"):
        token_baseline.measure(STORE, selection_cases=[case("no-such-page.md")], ask_cases=[])


def test_command_prints_markdown_for_a_report_and_json_for_comparison(capsys):
    token_baseline.main(["--root", str(ROOT), "--format", "json"])
    data = json.loads(capsys.readouterr().out)
    assert data["endpoints"]["context-pack"]["cases"] == 40
    assert data["endpoints"]["ask"]["cases"] == 8
    token_baseline.main(["--root", str(ROOT)])
    text = capsys.readouterr().out
    assert "| context-pack |" in text and "| ask |" in text
    assert "estimated" in text
