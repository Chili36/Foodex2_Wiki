---
title: "Business Rules"
select_when: >-
  When the question is whether a construction is legal — which numbered rule
  governs it and how severely it fires: blocking error, hard warning, or
  advisory — this page decides. Rule identity, scope, severity, and validator
  data-status caveats live here; mechanics pages apply the rules but do not
  define them, including limits on adding a step the product's state already
  embodies.
source_tier: "diagnostic"
sources:
  - "EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf"
  - "EFSA Supporting Publications - 2021 -  - FoodEx2 maintenance 2020.pdf"
  - "EFSA Supporting Publications - 2020 -  - FoodEx2 maintenance 2019.pdf"
  - "EFSA Supporting Publications - 2026 - Chemical monitoring reporting guidance  2026 data collection.pdf"
  - "BUSINESS-RULES.md"
  - "BUSINESS-RULES-COMPACT.json"
  - "foodex2_docs/business_rules.md"
related:
  - "[[validation-rules]]"
  - "[[structural-validation]]"
  - "[[term-type-facet-constraints]]"
  - "[[process-validation-rules]]"
  - "[[domain-specific-validation]]"
last_updated: "2026-12-28"
---

# Business Rules

This page is the canonical wiki target for validator business rules `BR01`-`BR31`.

Use it for two jobs:

- as the central rule index when a page needs to say which `BRxx` rules govern its topic
- as the anchor page for future ingest passes, so operational pages can link to the specific rules that apply

## Severity Model

<!-- rule: BR-001 observed validation observation topic=severity -->
These are the semaphore levels in the validator's bundled `data/warningMessages.txt` at `d363f6b`. A defined level does not mean a check runs. For implementation differences see BR08, BR10, BR19, BR21 and BR26 below. The local validator overrides BR19 to `LOW` by default.

<!-- rule: BR-002 observed validation observation topic=severity -->
| Severity | Validation impact | Typical rules |
| --- | --- | --- |
| `ERROR` | Blocking, validation fails | `BR17`, `BR19`, `BR20`, `BR21`, `BR25`, `BR29`, `BR30`, `BR31` |
| `HIGH` | Hard warning, validation fails | `BR01`, `BR03`, `BR04`, `BR05`, `BR06`, `BR07`, `BR08`, `BR13`, `BR14`, `BR16`, `BR24`, `BR26`, `BR27`, `BR28` |
| `LOW` | Soft warning, validation passes | `BR11`, `BR12`, `BR15`, `BR23` |
| `NONE` | Informational only | `BR10`, `BR22` |

<!-- rule: BR-003 observed+br validation observation -->
`BR02`, `BR09` and `BR18` are placeholders. The local `BR14` and `BR15` methods have no check logic at `d363f6b`. BR26 is inactive in the observed ICT call path.

## Validator Data Status

<!-- rule: BR-004 observed validation observation -->
- The 2026-12-28 checks used the sibling validator `d363f6b` with MTX 17.2. These observations describe software behaviour. EFSA guidance and the applicable reporting edition determine which details to report.
<!-- rule: BR-005 observed history observation status=historical -->
- The sibling validator's MTX `17.1` update stream imports MTX `17.1` on 2026-06-06. The catalogue status is `PUBLISHED MINOR`, with 31,690 terms and last EFSA update date 2026-04-28. In that import, 410 terms are tagged `17.1`, with a net increase of 10 unique `termCode` values compared with MTX `17.0`.
<!-- rule: BR-006 observed validation observation topic=BR19 -->
- The BR19 forbidden-process source file `BR_Data.csv` is older than the MTX catalogue. It was last updated upstream on 2020-05-20, so some root groups added or reorganised after that date are not covered by the official BR19 table.
<!-- rule: BR-007 observed validation observation topic=BR19 -->
- The sibling validator can load an additive `BR_Data.extension.csv` after the official `BR_Data.csv`. Extension rows are labelled `BR19+` in warnings, carry rationale/date fields, and can be disabled with `STRICT_ICT_PARITY=1` when strict stock-ICT comparison is required.
<!-- rule: BR-008 wiki+observed validation policy depends=BR-007 -->
- Treat extension rows as validator evidence for clear data-freshness gaps, not as new FoodEx2 ontology. The long-term fix is upstream rule-data refresh; the extension layer is a transparent local bridge.

## BR01: Source Commodity Validation for Raw Terms

<!-- rule: BR-009 br validation constraint severity=high -->
- Severity: `HIGH`
- Applies to: raw terms with explicit `F27`
- Rule: explicit `F27` must refine the raw commodity chain and be a child of the base or an already implicit `F27`
- Purpose: prevents illogical source specifications on raw foods

## BR03: No Source Facet in Composite Foods

<!-- rule: BR-010 br+core:19-20 validation constraint severity=high -->
- Severity: `HIGH`
- Applies to: composite terms (`c`, `s`)
- Rule: composites cannot use `F01`; use `F04` instead

## BR04: No Source-Commodities in Composite Foods

<!-- rule: BR-011 br+core:19-20 validation constraint severity=high -->
- Severity: `HIGH`
- Applies to: composite terms (`c`, `s`)
- Rule: composites cannot use `F27`; use `F04` instead

## BR05: F27 Restrictions for Derivatives

<!-- rule: BR-012 br+observed validation constraint severity=high -->
- Severity: `HIGH`
- Applies to: derivative terms (`d`)
- Rule: explicit `F27` on a derivative must be more specific than the implicit source-commodity chain

## BR06: F01 Source Requires F27

<!-- rule: BR-013 br+observed validation constraint severity=high -->
- Severity: `HIGH`
- Applies to: derivative terms (`d`)
- Rule: `F01` requires a valid `F27` source-commodity chain

## BR07: F01 for Single F27 Only

<!-- rule: BR-014 br+observed validation constraint severity=high -->
- Severity: `HIGH`
- Applies to: derivative terms (`d`)
- Rule: `F01` can only be used when exactly one `F27` is present

## BR08: Non-Reportable Terms Forbidden

<!-- rule: BR-015 observed+br validation constraint severity=high -->
- Severity: `HIGH`
- Applies to: all non-reportable terms
- Check reportability in the target hierarchy. The local validator `d363f6b` defaults to Reporting and accepts an explicit target such as Exposure. It flags absent terms by default, skips that absence check in strict parity mode and handles dismissed terms under BR21. (Local `business-rules-validator.js`, `checkBR08`)

## BR10: Non-Specific Terms Discouraged

<!-- rule: BR-016 core:24-25+m2019:8 general definition topic=detail_level -->
- Corex `P` means non-specific. Use an intermediate `P` term when a core term cannot be supported and it gives more detail than generic `M`. Check reportability separately. Term types `n` (natural source) and `g` (broad or mixed) do not determine detail level. (EFSA guidance p24-25, 2019 maintenance p8)

<!-- rule: BR-017 observed validation observation severity=none topic=detail_level depends=BR-016 -->
- The EFSA Catalogue Browser at `a02ab25` checks detail level `P` and skips source and source-commodity facets in that check (`TermRules.java`, `nonSpecificTermCheck` and `isNonSpecificTerm`). The semaphore level is `NONE` and the text level is `LOW` (`warningMessages.txt`, row 10).

<!-- rule: BR-018 observed validation conflict severity=none topic=detail_level depends=BR-017 -->
- Local discrepancy at `d363f6b`. `hierarchy-helper.js` tests term type `n` instead. In Reporting and Exposure, `A170H` (Tritordeum, `n/E`) returned `BR10` at `NONE` and `A00FT` (Head brassica, `r/P`) did not trigger it. Do not reject natural sources on this basis.

## BR11: Generic Process Terms Discouraged

<!-- rule: BR-019 br validation constraint severity=low -->
- Severity: `LOW`
- Applies to: `F28` process facets
- Rule: generic process labels are discouraged when a more specific process exists

## BR12: Ingredient Facet Restrictions

<!-- rule: BR-020 br+core:23 validation constraint severity=low -->
- Severity: `LOW`
- Applies to: raw (`r`) and derivative (`d`) terms
- Rule: `F04` should be used only for minor ingredients in those term types

## BR13: Restricted Physical-State Facets On Raw Commodities

<!-- rule: BR-021 observed validation constraint severity=high -->
- Severity: `HIGH`
- Applies to: raw terms (`r`)
- Rule: `BR13` fires on raw commodities only when explicit `F03` is one of the seven ICT disintegration descriptors below. It does not mean that every `F03` physical-state descriptor is forbidden on raw commodities.
- Forbidden `F03` descriptors: `A06JD` powder, `A06JE` coarse paste/minced, `A06JF` paste, `A06JG` puree-type, `A07Y2` fine powder, `A07Y3` coarse powder, `A07Y4` fine paste.
- `F03.A0CEA` Solid (soft or hard) and `F03.A06JL` Liquid are outside the list. A permitted descriptor still needs to describe the actual sample and add information. (MTX 17.2, local `checkBR13` at `d363f6b`)

<!-- rule: BR-022 wiki+observed+core:43-44 validation interpretation depends=BR-021 -->
- A BR13 warning alone cannot determine food type. For known grinding, assess the raw-plus-F28 path and applicable derivative groups using [[process-facets]] and [[term-type-facet-constraints]]. (EFSA guidance p43-44; Business Rules `BR13`, `BR19`)

## BR14: ICT/DCF Only Rule

<!-- rule: BR-023 br validation definition severity=high depends=BR-003 -->
- Severity: `HIGH`
- Applies to: context-specific workflows
- Rule: certain checks are only active in ICT / DCF contexts

## BR15: DCF Only Rule

<!-- rule: BR-024 br validation definition severity=low depends=BR-003 -->
- Severity: `LOW`
- Applies to: DCF context
- Rule: certain advisory checks are only active in DCF

## BR16: Process Detail Level Check

<!-- rule: BR-025 br validation constraint severity=high -->
- Severity: `HIGH`
- Applies to: derivative terms (`d`)
- Rule: explicit process detail must not be broader than the implicit process

## BR17: Facets as Base Terms Forbidden

<!-- rule: BR-026 br validation constraint severity=error -->
- Severity: `ERROR`
- Applies to: facet terms (`f`)
- Rule: facet descriptors cannot be used as base terms

## BR19: Forbidden Processes on Raw Commodities

<!-- rule: BR-027 core:43-44,58 general guidance -->
- Processes that create a derivative call for an applicable derivative base. (EFSA guidance p43-44, p58)

<!-- rule: BR-028 observed validation observation severity=low topic=BR19_local -->
- The sibling validator `d363f6b` returns `LOW` for BR19 and BR19+ by default. (Local `business-rules-validator.js`, `br19Severity`)

<!-- rule: BR-029 observed validation observation severity=error topic=BR19_strict -->
- With `STRICT_ICT_PARITY=1` the bundled BR19 level is `ERROR` and local extensions are disabled. The older EFSA Catalogue Browser `a02ab25` lists `HIGH`. Both strict levels block the combination. (`warningMessages.txt` row 19)

<!-- rule: BR-030 observed validation observation depends=BR-006,BR-007 -->
- The BR19 lookup starts from a raw term (`r`).
- Data-source note: official BR19 coverage comes from `BR_Data.csv`, which is frozen upstream at 2020-05-20. As catalogue releases have advanced beyond that table, some clear-pattern root groups can be absent from the official BR19 table.
- Local-extension note: the sibling validator can add transparent `BR19+` rows from `data/BR_Data.extension.csv`. The extension uses the same five official columns plus `RATIONALE` and `ADDED`; official rows take precedence when the same root/process pair exists.
- The local validator also labels certain process equivalents inferred from `F02` as `BR19+`. Treat these as local diagnostics. A pass alone cannot establish that the base fits the food.

<!-- rule: BR-031 cm2026:53+observed chemmon conflict depends=BR-027,BR-028,BR-029 -->
- ChemMon 2026 p53 prints `A0D9D#F28.A07KG` for dry camomile. It triggers `BR19` at `LOW` locally and `ERROR` in strict parity mode. Keep the published example scoped and check the intended use before applying it elsewhere.

## BR20: Deprecated Terms

<!-- rule: BR-032 br+m2020:3 validation constraint severity=error -->
- Severity: `ERROR`
- Applies to: deprecated terms
- Rule: deprecated terms cannot be used; deprecation makes a term non-reportable across all hierarchies. (Maintenance 2020 p3, footnote 2)

## BR21: Dismissed Terms

<!-- rule: BR-033 br+m2020:3 validation constraint severity=error -->
- Severity: `ERROR`
- Applies to: terms identified as dismissed by the validator in its coding context
- Rule: a `BR21` dismissal result remains a blocking error. EFSA distinguishes dismissal in one or more hierarchies from deprecation in all hierarchies: a term dismissed in one hierarchy can remain reportable in another. Always check the intended reporting hierarchy rather than interpreting dismissal as universal catalogue deletion. (Maintenance 2020 p3, footnotes 1-2)

<!-- rule: BR-034 observed validation observation depends=BR-033 -->
- The [September validator check](../../reports/source-coverage/2026-09-30-catalogue-check.json) describes an older implementation. At `d363f6b`, `checkBR21` reads both the term flag and dismissal in the target hierarchy. For a non-deprecated member, `getReportability` treats it as dismissed if neither it nor any live descendant is reportable there. A BR21 error must not be bypassed because another hierarchy permits the term.

## BR22: Success Message

<!-- rule: BR-035 br validation definition severity=none -->
- Severity: `NONE`
- Type: informational
- Rule: confirmation that the base term was successfully added

## BR23: Hierarchy Terms Discouraged

<!-- rule: BR-036 br+core:57 validation constraint severity=low -->
- Severity: `LOW`
- Applies to: hierarchy terms in the exposure hierarchy
- Rule: hierarchy terms as base terms are discouraged

## BR24: Non-Exposure Hierarchy Warning

<!-- rule: BR-037 br+core:57 validation constraint severity=high -->
- Severity: `HIGH`
- Applies to: hierarchy terms outside the exposure hierarchy
- Rule: those hierarchy terms should not be used as coding bases

## BR25: Single Cardinality Enforcement

<!-- rule: BR-038 observed+br validation constraint severity=error -->
- Severity: `ERROR`
- Applies to: single-cardinality facet families
- Rule: only one explicit value is allowed for `F01`, `F02`, `F03`, `F07`, `F11`, `F22`, `F24`, `F26`, `F30`, `F32`, `F34`

## BR26: Mutually Exclusive Processes (inactive in observed ICT)

<!-- rule: BR-039 observed validation observation -->
- Runtime status: the [observed ICT call site](https://github.com/openefsa/catalogue-browser/blob/9a028ee0efe6a018e7f941ce0a4f7e6488b80e43/src/main/java/business_rules/TermRules.java#L1656-L1663) calls BR27 but comments out BR26. Do not promote BR26 into a mandatory coding check or reject a code on that basis in the default wiki workflow.

<!-- rule: BR-040 observed+br history definition status=historical severity=high -->
- Historical definition: the dormant `mutuallyExclusiveCheck` method compares duplicate non-zero ordinals across implicit and explicit processes for a derivative with at least one explicit process. Its declared severity is `HIGH`; that metadata does not establish active enforcement. The source does not establish why it was disabled.

<!-- rule: BR-041 observed validation observation -->
- The earlier sibling validator `014b294` invoked BR26. At `d363f6b` the normal validation path leaves BR26 inactive, as in the observed ICT source. The method remains for reference. (Local `business-rules-validator.js`, lines 59–61)

<!-- rule: BR-042 wiki+observed validation policy depends=BR-039,BR-041 -->
- Coding consequence: preserve the sample's processing information. Do not rank or remove a stated process, demand BR26 ordinal evidence, or require a routine BR26 deferral merely because this rule exists. If a workflow explicitly requires the sibling check, interpret its output as that workflow's local validation result and investigate conflicts in that context.

## BR27: Decimal Ordcode Process Conflicts

<!-- rule: BR-043 observed validation constraint severity=high -->
- Severity: `HIGH`
- Applies to: derivative terms (`d`)
- Rule: within one root-scoped integer family (`1`, `2`, ...), consider only non-integer ordinals. BR27 requires at least two distinct decimal ordinal values and at least one explicit process in that family. An implicit-only family is excluded; equal decimal values alone belong to BR26, not BR27.
- Official scope: EFSA's [`decimalOrderCheck`](https://github.com/openefsa/catalogue-browser/blob/9a028ee0efe6a018e7f941ce0a4f7e6488b80e43/src/main/java/business_rules/TermRules.java#L650-L780) compares distinct fractional parts within each integer family and excludes implicit-only families. These choices represent alternative derivative paths.

<!-- rule: BR-044 observed validation observation depends=BR-043 -->
- At `014b294` the sibling validator counted processes and could flag equal decimal ordinals. At `d363f6b`, `checkBR27` checks distinct decimal values and an explicit process in the family. Verify the version if another installation disagrees.

## BR28: Reconstitution Restrictions

<!-- rule: BR-045 br validation constraint severity=high -->
- Severity: `HIGH`
- Applies to: dehydrated, powdered, and concentrated products
- Rule: reconstitution or dilution should not be added; use the reconstituted product instead

## BR29: Code Structure Validation

<!-- rule: BR-046 br validation constraint severity=error -->
- Severity: `ERROR`
- Applies to: all codes
- Rule: the code must follow valid FoodEx2 syntax

## BR30: Invalid Facet Category

<!-- rule: BR-047 br validation constraint severity=error -->
- Severity: `ERROR`
- Applies to: all facet codes
- Rule: facet category must exist

## BR31: Facet Not in Category Hierarchy

<!-- rule: BR-048 br validation constraint severity=error -->
- Severity: `ERROR`
- Applies to: all facet descriptors
- Rule: the descriptor must belong to its facet category hierarchy

## How To Use This Page During Ingest

- For every operational page, ask which `BRxx` rules actually govern the topic.
- Add a short `Relevant Business Rules` section to that page.
- Link each referenced rule back to this page.
- Do not add rules just because they are nearby; link the rules that materially constrain the page's decisions.

## Relevant Policy

- [[policy-contract]] is not an independent rulebook. It is the solver-facing execution order distilled from this page plus the ordinary guidance pages.
- When a policy item cites a `BRxx` rule from this page, treat the `BRxx` rule as the controlling authority and the policy item as an application-order shortcut for the solver.

## Relevant Business Rules

- This page is the canonical wiki index for `BR01-BR31`.
- Other pages should backlink only the `BRxx` rules that materially constrain their topic; do not treat every page as governed by every business rule.
