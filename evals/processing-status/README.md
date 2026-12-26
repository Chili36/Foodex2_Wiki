# Processing status in FoodEx2 coding

[Issue #95](https://github.com/Chili36/Foodex2_Wiki/issues/95) proposes these
15 synthetic coding cases for human review. All start with `reviewed: false`.
Keep them separate from page-selection labels and from the original agent
runs. A validator pass checks the construction. It cannot settle whether a
valid facet adds information.

## How to compare answers

Give the coder only `input`, `reporting_domain`, `target_hierarchy` and any
`context`. Compare the returned base and **all** explicit descriptors with
`expected_code`. Ignore the order of descriptors, retain duplicates and
check `forbidden_facets` against explicit segments only. The latter list
highlights particular mistakes. Extra facets still fail the full comparison.

- RAW-01 through RAW-04 should agree. RAW-05 adds freezing.
- HERB-01 and HERB-02 should use different bases. Only the dried derivative
  carries implicit drying. Compare HERB-01 with SPICE-03 for two different
  uses of the same word, “fresh”.
- SPICE-01 and SPICE-02 should agree. SPICE-03 adds unprocessed status.
  SPICE-04 retains grinding. STATUS-04 adds the independent no-heat fact.
- STATUS-01 and STATUS-02 preserve the derivative and composite bases.
  The comparison in their context makes heat history relevant.
- Compare RAW-04 and STATUS-03. For chlorates, follow the ChemMon recommendation
  to state process status. CHEMON19 is a warning. A missing process can still
  pass a general FoodEx2 validator.

## Assumptions and evidence

Consumption cases use `expo`. The contaminants case uses `report` with
`paramCode.base` set to chlorates. Interpret the named herbs and spices as
culinary products. The expected omission of redundant status on ordinary
carrots is a wiki interpretation. The descriptor lists apply only to the
facts in each case.

The source locators refer to the [repository sources](../../foodex2_docs/),
including FoodEx2 revision 2 (2015, EN-804), ChemMon 2026 (EN-9911) and the
EFSA IDATA reply on turmeric powder. Catalogue references use local MTX
17.2. The proposed codes were checked with the sibling FoodEx2 Code Validator
at `d363f6b` in ICT mode. Recheck scope, hierarchy, implicit facets and
validator behaviour if that snapshot changes.
