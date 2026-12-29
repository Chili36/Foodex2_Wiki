---
title: "Term Type And Facet Constraints"
select_when: >-
  Any case that will attach explicit facets to a chosen base term needs this
  legality matrix: which facet families each term type permits or forbids —
  source versus source-commodity versus ingredient origin, physical-state
  limits on raw commodities, and how type, detail level and the reporting
  hierarchy affect eligibility as a base.
source_tier: "mixed"
sources:
  - "BUSINESS-RULES.md"
  - "BUSINESS-RULES-COMPACT.json"
  - "docs/VALIDATION_RULES_SUMMARY.md"
  - "EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf"
  - "EFSA Supporting Publications - 2020 -  - FoodEx2 maintenance 2019.pdf"
  - "EFSA IDATA reply - turmeric powder.txt"
  - "business_rules.md"
related:
  - "[[base-term-selection]]"
  - "[[business-rules]]"
  - "[[facet-coding-rules]]"
  - "[[validation-rules]]"
  - "[[process-validation-rules]]"
  - "[[process-facets]]"
last_updated: "2026-12-28"
---

# Term Type And Facet Constraints

<!-- Source: BUSINESS-RULES-COMPACT.json termTypeRules; docs/VALIDATION_RULES_SUMMARY.md Term Types, Quick Reference Table -->
## Core Matrix

<!-- rule: TYPE-001 core:24-25,28+m2019:8 general guidance topic=term_type -->
Check term type (Statef), detail level (Corex) and target-hierarchy reportability independently. A “Yes” below requires a live, reportable term whose scope covers the sample. (EFSA guidance p24-25, p28, 2019 maintenance p8)

<!-- rule: TYPE-002 wiki+br+observed+m2019:8+core:19-20,23-25 validation guidance depends=BR-016,BR-021 -->
| Term type | Use as base term | Typical explicit facets | Main restrictions |
| --- | --- | --- | --- |
| `r` raw commodity | Yes | `F01` when narrowing a generic implicit source or supplying a missing one, `F27` for mixtures, minor-ingredient `F04`, allowed `F03` and `F28` | `F04` is only for minor added ingredients (`BR12`). Check `F27` against the base or implicit source commodity (`BR01`), `F03` against `BR13` and `F28` against `BR19`. |
| `d` derivative | Yes | `F01`, `F27`, minor-ingredient `F04`, `F28`, `F03` | `F01` only with exactly one `F27` (`BR06-BR07`); `F27` must be more specific than implicit (`BR05`) and should describe the constitutive source commodity; `F04` is only for minor later-added ingredients (`BR12`) |
| `c` / `s` composite | Yes | `F04`, `F28` | No `F01` or `F27` (`BR03-BR04`) |
| `g` broad or mixed | If eligible | Case-specific | Check actual food scope and target hierarchy |
| `f` facet term | No | None | Cannot be a base term (`BR17`) |
| `n` natural source | If eligible | Case-specific | Distinguish a reportable matrix from an organism used only as a descriptor |

<!-- rule: TYPE-003 core:24-25,57+br general guidance depends=BR-036,BR-037 -->
- Corex `H` marks a hierarchy term (`BR23–24`). Prefer a fitting non-hierarchy term. If core detail is unavailable, an intermediate `P` non-specific term may give more supported detail than an `M` generic term. Avoid legacy “other” navigation groups. The `F26` decision depends on the missing information. (EFSA guidance p24-25, p57)
<!-- rule: TYPE-004 observed validation example depends=BR-016,BR-018 -->
- In MTX 17.2, `A170H` Tritordeum (`n/E`), `A03TE` Meat imitates (`g/C`) and `A00FT` Head brassica (`r/P`) are all reportable in both Reporting and Exposure. The local `BR10` check differs from Corex. See [[business-rules]].

<!-- Source: BUSINESS-RULES.md BR01, BR03, BR04, BR05, BR06, BR07, BR12, BR13, BR17, BR23, BR24; EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf p19-20, p56 -->
## Practical Reading

<!-- rule: TYPE-005 core:19-20,48-49,54-56+br general guidance depends=BR-020 -->
- Raw terms normally carry `F01 Source` implicitly. Check inherited facets before adding a known source absent from a generic raw base or narrowing a broad one. Never repeat the selected commodity. For a genuinely minor ingredient, coating or flavouring use `F04` under `BR12`. (EFSA guidance p19-20, p48-49, p54-56)
<!-- rule: TYPE-006 br+observed+core:19-20,56 validation constraint depends=BR-012,BR-013,BR-014 -->
- Derivatives use `F27` for the originating commodity. A supplementary `F01` needs exactly one `F27`, implicit or explicit. A minor added ingredient belongs in `F04`. See [[implicit-vs-explicit-facets]] and [[ingredient-facets]]. (EFSA guidance p19-20, p56, Business Rules `BR05-BR07`)
<!-- rule: TYPE-007 observed+core:43-44 validation guidance depends=BR-021,BR-022 -->
- `BR13` blocks the seven disintegration-family `F03` descriptors on raw commodities. A `BR13` rejection identifies an invalid raw-base/F03 combination; it does not determine the correct base-term class. Use an applicable derivative base where required, or retain the appropriate raw base and describe known, permitted grinding through `F28.A07LA`. Check scope even when a search misses a derivative. See [[process-facets]]. (EFSA guidance p43-44, Table 22, Business Rules `BR13`, `BR19`)
<!-- rule: TYPE-008 idata general example topic=turmeric -->
- EFSA's IDATA reply supports grinding for turmeric powder (`A01AC#F28.A07LA`).
<!-- rule: TYPE-009 wiki+idata+core:43-44 general interpretation topic=powder depends=TYPE-008 -->
- Wiki interpretation, not EFSA text: "Powder" on another identified food that the raw base covers counts as grinding evidence unless the source states another process. An applicable derivative base still takes precedence.
<!-- rule: TYPE-010 br+core:19-20 validation constraint depends=BR-010,BR-011 -->
- Composites use ingredient logic, not source logic. Reach for `F04`, not `F01` or `F27`, after [[base-term-selection]] has already established that the food is composite. (Business Rules `BR03-BR04`, `BR12`)

<!-- Source: Local validator d363f6b, MTX 17.2, Reporting and Exposure. Business Rules BR04, BR13 -->
## Worked Examples

<!-- rule: TYPE-011 observed validation example -->
- Before: raw commodity + `F28.A07KQ` freezing. After: valid when the process is allowed for that raw term. (Compact JSON validation examples; `BR19`)
<!-- rule: TYPE-012 observed+core:43-44 validation example depends=BR-021,BR-022 -->
- Before: raw commodity + `F03.A06JD` powder. After: invalid, `BR13`; reassess the product before choosing the repair. Use an applicable derivative base where required, or retain a suitable raw base with known, permitted grinding `F28.A07LA`. The rejected F03 combination alone does not decide between these paths. (EFSA guidance p43-44; Business Rules `BR13`, `BR19`)
<!-- rule: TYPE-013 observed validation example depends=BR-021 -->
- `F03.A0CEA` Solid (soft or hard) and `F03.A06JL` Liquid are outside the `BR13` disintegration list. Use a permitted physical state only if accurate and informative.
<!-- rule: TYPE-014 observed+br validation example depends=BR-011 -->
- In the local validator `A03ZN#F27.A00VV` (pizza with basil) fails `BR04`. The composite takes the ingredient instead, `A03ZN#F04.A00VV`.

## Relevant Policy

- [[policy-contract]] `C01`, `C07`, and `C08` govern this page directly: determine the food type first, choose the matching origin-facet family, and avoid redundant explicit facets.
- [[policy-contract]] Decision Procedure steps 1 and 3 are the main operational fit: classify the food type, then apply origin and tie-break rules before final code composition.

## Relevant Business Rules

- `BR01`: raw-term `F27` must refine the source chain. See [[business-rules]].
- `BR03` and `BR04`: composites cannot use `F01` or `F27`. See [[business-rules]].
- `BR05`, `BR06`, and `BR07`: derivative source and `F01` restrictions. See [[business-rules]].
- `BR12`: `F04` on raw or derivative terms is minor-ingredient only. See [[business-rules]].
- `BR13`: seven disintegration-family `F03` descriptors are not allowed on raw commodities; this is neither a blanket ban on all `F03` nor a rule that every physically powdered food needs a derivative base. See [[business-rules]] and [[process-facets]].
- `BR17`, `BR23`, and `BR24`: facet terms and hierarchy terms should not win as base terms. See [[business-rules]].
