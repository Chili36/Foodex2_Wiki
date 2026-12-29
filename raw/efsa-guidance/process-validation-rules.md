---
title: "Process Validation Rules"
select_when: >-
  If the constructed code will carry any process facet — a treatment,
  preservation, or physical step — its validation needs these rules: how to
  check process ordCodes, process detail
  implicit in a derivative base versus explicitly stated, forbidden
  derivative-creating processes on raw bases, and reconstitution limits.
source_tier: "mixed"
sources:
  - "BUSINESS-RULES.md"
  - "BUSINESS-RULES-COMPACT.json"
  - "docs/VALIDATION_RULES_SUMMARY.md"
  - "EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf"
  - "EFSA Supporting Publications - 2016 -  - FoodEx2 annual maintenance 2015.pdf"
  - "business_rules.md"
related:
  - "[[business-rules]]"
  - "[[process-facets]]"
  - "[[term-type-facet-constraints]]"
  - "[[validation-rules]]"
last_updated: "2026-12-28"
---

# Process Validation Rules

## Process Coding and Validation

<!-- rule: PVAL-001 wiki+core:17-19,47 general policy -->
- Preserve every process stated by the sample. Rank the applicable processed base groups and record other meaningful treatments through legal facets. If no permitted combination retains the evidence, flag the conflict. (EFSA guidance p17-19, p47)
<!-- rule: PVAL-002 wiki+observed validation policy -->
- Use the applicable active process rules below. Ordinals are root-scoped catalogue data, not categories to infer from a process label.
<!-- rule: PVAL-003 observed validation observation depends=BR-039,BR-041 -->
- BR26 is inactive in the observed ICT call path. It is background implementation information in [[business-rules]], not a default coding gate. Do not demand a BR26 check or report a routine BR26 deferral.

<!-- Source: BUSINESS-RULES.md BR16, BR19, BR26, BR27, BR28; docs/VALIDATION_RULES_SUMMARY.md Quick Reference Table -->
## Main Process Rules

<!-- rule: PVAL-004 br validation constraint depends=BR-025 -->
- `BR16`: an explicit process should not be less specific than the process already implicit in the base term. Check the underlying implicit-process logic in [[process-facets]]. (Business Rules `BR16`)
<!-- rule: PVAL-005 core:43-44,58+observed validation guidance depends=BR-027,BR-028,BR-029,BR-030 -->
- Use the applicable derivative base when the process creates a distinct product group. The local validator `d363f6b` returns `BR19` at `LOW` by default. Strict parity mode blocks the configured raw/process combinations. Local `BR19+` extensions include extra rows and process equivalents inferred from `F02`. See [[business-rules]]. (EFSA guidance p43-44, p58, Business Rules `BR19`)
<!-- rule: PVAL-006 wiki+core:42-43+m2015:15+observed validation interpretation depends=BR-027,BR-031 -->
- A `BR19` rejection proves that the explicit process is invalid on that raw base; it does not prove that every nearby derivative candidate covers the product. For marketed-dry spices and herbal infusion materials, the correct repair can be to keep the raw base and remove redundant drying. Read the candidate scope and the exception in [[base-term-selection]] before switching bases. (EFSA guidance p42-43; 2015 maintenance p15)
<!-- rule: PVAL-007 observed validation observation depends=BR-039,BR-041 -->
- `BR26`: inactive in observed ICT; only consider the sibling implementation when the workflow explicitly requires that local check. See [[business-rules]] for the implementation distinction.
<!-- rule: PVAL-008 observed validation constraint severity=high depends=BR-043,BR-044 -->
- `BR27`: at least two distinct non-integer ordinals in the same root-scoped integer family (`1`, `2`, ...) conflict only when that family contains an explicit process; implicit-only families and equal decimal values alone do not trigger BR27. These conflicts represent alternative derivative paths. Use ordinals from the base term's single applicable `BR_Data.csv` warn group. A validator result must also satisfy this distinct-value and explicit-process condition. If those values or a result verified against these conditions are unavailable, leave BR27 unverified rather than infer the result. The term-type consequences of those choices are summarised in [[term-type-facet-constraints]]. (Business Rules `BR27`)
<!-- rule: PVAL-009 br validation constraint severity=high depends=BR-045 -->
- `BR28`: reconstitution or dilution cannot be added to already dehydrated, dried, powdered, or concentrated products; use the reconstituted product term instead. (Business Rules `BR28`)

<!-- Source: BUSINESS-RULES.md BR16, BR19, BR26, BR27, BR28 -->
## Worked Examples

<!-- rule: PVAL-010 br validation example depends=BR-025 -->
- Before: dried fruit base + a broader preserving facet. After: invalid, `BR16`, because the explicit process is less detailed than the implicit one. (Business Rules `BR16`)
<!-- rule: PVAL-011 observed validation example depends=BR-028,BR-029 -->
- `A000L#F28.A07LG` (cereal grains with flaking) triggers `BR19`. The local validator `d363f6b` warns by default and rejects in strict parity mode. Select the appropriate flaked cereal derivative. (Business Rules `BR19`)
<!-- rule: PVAL-012 wiki+observed validation example depends=BR-039,BR-043 -->
- Before: a derivative with two explicit processes. After: retain the sample information, check applicable active rules, and use root-scoped evidence for BR27 when relevant. Do not reject the combination because of a guessed BR26 conflict. (Business Rules `BR27`; [[business-rules]] implementation status)

## Relevant Policy

- [[policy-contract]] `C03`, `C04`, and `C08` explain the policy side of these checks: do not rebuild derivative foods from raw plus `F28`, do not repeat implicit process, and keep only justified explicit process detail.
- [[policy-contract]] `R-PROC-001`, `R-PROC-002`, `R-PROC-003`, and `AP-001`: preserve stated processes, respect implicit specificity, use evidence for applicable active validation, and do not reconstruct standard derivatives as raw-plus-`F28`.

## Relevant Business Rules

- `BR16`: explicit process detail cannot be broader than the implicit process. See [[business-rules]].
- `BR19`: forbidden derivative-creating processes on raw commodities, including transparent `BR19+` extension warnings where configured. See [[business-rules]].
- `BR27`: active decimal-process check. BR26 is inactive in observed ICT and is not a default coding requirement. See [[business-rules]].
- `BR28`: reconstitution restrictions on dried, powdered, or concentrated products. See [[business-rules]].
