# Page-Selection Gold Set

Ground truth for measuring the `/wiki/context-pack` page selector. Each case is a
real context-pack request plus three-tier page labels. The scorer
(`wiki_api/selection_scoring.py`) compares the pages a run selected against these
labels to produce recall, precision, and leak metrics.

`gold_cases.json` shape: `{"version": 1, "cases": [ ... ]}`.

Each case carries a `"reviewed"` flag: `false` means a machine-drafted label awaiting
David's sign-off, `true` means human-reviewed ground truth. All 15 seed cases were
reviewed on 2026-07-05 (with corrections to SEL-0012 and SEL-0015). The labels of SEL-0006,
SEL-0011, SEL-0017, SEL-0026 and SEL-0040 were revised and signed off again on 2026-12-30
after the #107 split: four gained a new page in `must_have`, and SEL-0006 gained one as
acceptable only. A split does not by itself make the new page compulsory; rule 5 of the
rubric decides. New cases start
as `"reviewed": false` until signed off. The runner exposes `--only-reviewed` to
score only the trusted subset; the committed baseline and phase1 evals use it.

## Case Schema

```json
{
  "id": "SEL-0001",
  "source": "wiki_ask_10_tests_2026-06-19:EFSA-TD-0001",   // or "synthetic"
  "reviewed": false,
  "request": {
    "search_term": "Bordsdruvor – färsk frukt (table grapes, fresh fruit)",
    "deconstructed_query": {"food": "table grapes", "state": "fresh"},
    "context": {"reporting_domain": "pesticides"},          // {} when no domain signal
    "candidate_hints": [],                                   // objects {code, name, termType}
    "max_pages": 7
  },
  "labels": {
    "must_have":  ["base-term-selection.md", "pesticides-foodex2.md", "term-type-facet-constraints.md"],
    "acceptable": ["facet-coding-rules.md", "implicit-vs-explicit-facets.md", "..."],
    "must_not":   ["contaminants-foodex2.md", "vmpr-foodex2.md", "maintenance-*", "README.md"],
    "notes": "Justification citing the rubric rule(s) below."
  }
}
```

Conventions:

- `index.md` and `RUNTIME_RULES.md` are selector/control pages and are excluded
  from scoring — do **not** label them. `RUNTIME_RULES.md` is always returned;
  `index.md` may be trimmed from the response when the strict final page cap is full.
- `must_not` entries support `fnmatch` globs (e.g. `maintenance-*`).
- A selected page that appears in no tier is counted as `unlabeled` (a label gap to
  triage), not an automatic error.
- `candidate_hints` `termType` follows the FoodEx2 term-type codes verified in
  `term-type-facet-constraints.md`: `r` raw commodity, `d` derivative, `c` composite,
  `s` simple composite, `f` facet term, `g` broad or mixed, `n` natural source.
  Assess detail (`H` hierarchy, `M` generic, `P` non-specific) and target-hierarchy
  reportability separately. A type of `g` or `n` alone cannot disqualify a base.
  Historical case SEL-0037 uses a deprecated milk group and a descriptor outside
  F27. Retain its selection labels for comparisons and use the pizza and basil
  example in `term-type-facet-constraints.md` to isolate BR04.

## Labeling Rubric

Labels are derived from category policy plus case facts — you do not need to be a
FoodEx2 sage to label a case.

1. **Code-construction case** (the downstream caller will build a code — true for all
   DMT context-pack calls): `must_have` includes `base-term-selection.md`, at least one
   facet page (`facet-coding-rules.md` or `implicit-vs-explicit-facets.md`), and at least
   one validation page (`term-type-facet-constraints.md` by default;
   `process-validation-rules.md` when the food is processed).
2. **Domain overlays:** the overlay page for the case's explicit domain is `must_have`;
   every *other* overlay page is `must_not`. If no domain signal exists, *all* overlay
   pages are `must_not` (all-domain default). The exclusivity-bound overlay set is
   `pesticides-foodex2.md`, `contaminants-foodex2.md`, `vmpr-foodex2.md`,
   `vmpr-legislative-mapping.md`, and `additives-flavourings-foodex2.md` (per
   `WIKI_ARCHITECTURE_FOR_MODELS.md`'s Domain Overlay Pages list), plus
   `domoic-acid-scallops.md`, which `README.md`/`SCHEMA.md` classify as a niche overlay.
   `chemical-monitoring-foodex2.md` (the routing entry page) and
   `domain-specific-validation.md` (treated as a validation page, not exclusivity-bound)
   are deliberately not subject to this exclusivity rule: `chemical-monitoring-foodex2.md`
   is `acceptable` in domain cases but `must_not` when there is no domain signal.
3. **Maintenance pages:** `must_not` (glob `maintenance-*`) unless the question is
   explicitly about annual changes.
4. **Orientation pages:** always `must_not` in context-pack cases (`README.md`,
   `PROJECT_CONTEXT.md`, `KNOWLEDGE_ARCHITECTURE.md`, `WIKI_ARCHITECTURE_FOR_MODELS.md`,
   `INGEST_WORKFLOW.md`, `MAINTENANCE_WORKFLOW.md`, `SCHEMA.md`, `log.md`).
5. **Case-fact adjustments:** packaging mentioned → `packaging-facets.md` must-have;
   mixed/composite food → `ingredient-facets.md` must-have; processing/treatment mentioned
   → `process-facets.md` must-have (and `process-validation-rules.md` as the validation
   page); derivative needing a source facet → `implicit-vs-explicit-facets.md` must-have;
   and so on. For the topic pages split out in #107, the page is `must_have` when the
   rule the case turns on lives there, and `acceptable` when it is only on-topic:
   a missing detailed term or generic fallback → `missing-terms-and-generic-fallback.md`;
   a light, diet or reduced product → `light-and-diet-products.md`; a stated raw, fresh
   or normally-dry state → `processing-status.md`; wild, hunted or farmed production →
   `production-method-facets.md`; an animal-health sample → `animal-sampling-facets.md`.
   `process-descriptor-reference.md` is a historical list and is `acceptable` wherever
   `process-facets.md` is labelled, never `must_have`.
6. **The tier-decision question:** when unsure between `must_have` and `acceptable`, ask:
   *would a competent coder produce a wrong or incomplete code without this page?* Yes →
   `must_have`. No, but it is on-topic → `acceptable`. This modulates rule 1: for a plain
   raw commodity whose facets are implicit (e.g. fresh whole fruit), the generic facet
   page drops to `acceptable`, so `must_have` is `base-term-selection.md` + the domain
   overlay (if any) + the validation page — matching the SEL-0001 worked example.

## Case Sourcing

- `source: "wiki_ask_10_tests_..."` — the 10 original reviewed cases drawn from the
  wiki-ask test transcript.
- `source: "synthetic"` — hand-authored cases designed to exercise a specific rule
  or page; candidate codes are cited verbatim from a wiki worked example wherever
  possible, and any illustrative/unverified code is flagged in the case `notes`.
- `source: "dmt:foodex2_eval_cases_from_facet_review.json:<case id>"` — real coding
  requests mined from the DMT FoodEx2 facet-review corpus. Swedish queries are kept
  and given a short English gloss in parentheses. The DMT record's official code is
  quoted in the case `notes` as label grounding; DMT base-term `termType`s are **not**
  asserted as candidate hints (they are not verifiable against a wiki page), so those
  cases carry empty `candidate_hints`, matching the reviewed seed style.

## Coverage Floor

The gold set targets a per-page must-have floor: each of these 11 role-bearing pages is
`must_have` in **at least 3 cases** across the whole set, so the eval can tell whether the
selector picks the right *specific* page within a role (not just any validation or facet
page):

`term-type-facet-constraints.md`, `validation-rules.md`, `structural-validation.md`,
`business-rules.md`, `process-validation-rules.md`, `facet-coding-rules.md`,
`implicit-vs-explicit-facets.md`, `process-facets.md`, `ingredient-facets.md`,
`packaging-facets.md`, `code-string-format.md`.

Cases must *earn* each must-have from their situation (rubric rule 6): e.g. a duplicate or
single-cardinality facet earns `structural-validation.md`; a "which numbered rule blocks
this, and is it blocking or advisory?" construction earns `business-rules.md`; a "clean
syntax but fails policy" or same-nature-mix review earns `validation-rules.md`; assembling
a long multi-segment code string earns `code-string-format.md`. Never paste a page into
`must_have` purely to hit the floor. The floor is enforced by the Task-2 validation script
(see the expand-eval brief).

## Consistency Invariants (mechanical)

- Exactly one domain overlay is `must_have` when the domain is explicit; all overlays are
  `must_not` when there is no domain signal.
- `maintenance-*` and orientation pages are `must_not` in every case (no annual-change
  cases in this seed).
- No non-glob `must_have` or `acceptable` page may match any `must_not` glob in the same
  case (overlap makes scores silently confusing).
- Every labeled non-glob page must exist as a served page (`raw/efsa-guidance/*.md` or a
  root `*.md`).

## Cost guardrails

The runner makes one selector call per case and repeat. It refuses more than 3
repeats unless `--allow-high-repeats` is supplied, and aborts before network traffic
when `cases × repeats` exceeds `--max-estimated-calls` (default 200). Run with
`--dry-run` to validate the call budget without making requests or writing a report.
