---
title: "Validation Rules Overview"
select_when: >-
  The case needs orientation to how validation works overall — structural
  checks then business rules, the severity model, which rules block outright —
  or turns on a practical dataset-review check: whether a code describes the
  dry infusion material or the final reconstituted beverage, or how a
  same-nature mixture of raw commodities should carry its source descriptors.
source_tier: "mixed"
sources:
  - "EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf"
  - "EFSA Supporting Publications - 2021 -  - FoodEx2 maintenance 2020.pdf"
  - "BUSINESS-RULES.md"
  - "BUSINESS-RULES-COMPACT.json"
  - "docs/VALIDATION_RULES_SUMMARY.md"
  - "FoodEx2 codification guidance_2025_12_v3.pdf"
  - "business_rules.md"
related:
  - "[[business-rules]]"
  - "[[structural-validation]]"
  - "[[term-type-facet-constraints]]"
  - "[[process-validation-rules]]"
  - "[[domain-specific-validation]]"
  - "[[code-string-format]]"
last_updated: "2026-12-28"
---

# Validation Rules Overview

<!-- Source: docs/VALIDATION_RULES_SUMMARY.md Overview, Validation Layers; BUSINESS-RULES.md Overview -->
## Two Validation Layers

<!-- rule: VAL-001 observed+br validation observation -->
- The validator runs structural checks first, then business rules. Structural checks cover syntax, facet parsing, descriptor lookup, implicit-facet cleanup, and duplicate/cardinality issues. Business rules then apply `BR01-BR31` to term type, hierarchy, process, and lifecycle constraints. (Validation Rules Summary; Business Rules Overview)
<!-- rule: VAL-002 br validation guidance -->
- A code can be syntactically clean but still fail policy rules such as `BR03`, `BR17`, or `BR20`. See [[structural-validation]] and [[term-type-facet-constraints]]. (Validation Rules Summary)

<!-- Source: BUSINESS-RULES.md Severity Classification Overview; catalogue-browser warningMessages.txt (SemaphoreWarningLevel) -->
## Severity Model

<!-- rule: VAL-003 observed validation observation topic=severity -->
This table follows the semaphore levels in the local validator's bundled `warningMessages.txt` at `d363f6b`. Check the version and active settings in [[business-rules]].

<!-- rule: VAL-004 observed validation observation topic=severity -->
| Severity | Effect | Typical rules |
| --- | --- | --- |
| `ERROR` | Blocking | `BR17`, `BR19-BR21`, `BR25`, `BR29-BR31` |
| `HIGH` | Hard warning treated as invalid | `BR01`, `BR03-BR08`, `BR13-BR14`, `BR16`, `BR24`, `BR26-BR28` |
| `LOW` | Advisory only | `BR11-BR12`, `BR15`, `BR23` |
| `NONE` | Informational only | `BR10`, `BR22` |

<!-- rule: VAL-005 observed+br validation observation -->
- `BR02`, `BR09`, and `BR18` are placeholders and are not currently implemented. (Business Rules Overview; Compact JSON)
<!-- rule: VAL-006 observed validation constraint severity=high depends=BR-021 -->
- `BR13` is precise: it blocks seven disintegration-family `F03` descriptors on raw commodities, not all `F03` descriptors. (Business Rules `BR13`)
<!-- rule: VAL-007 observed validation observation depends=BR-016,BR-017,BR-018 -->
- In the local validator at `d363f6b`, `BR10` checks natural sources (`n`) instead of non-specific detail (`P`). Never infer eligibility from that signal. See [[business-rules]].
<!-- rule: VAL-008 observed validation observation depends=BR-039,BR-041 -->
- `BR26` has declared severity `HIGH` but is inactive in both the observed ICT call path and the sibling validator at `d363f6b`. BR27 remains active.

<!-- Source: docs/VALIDATION_RULES_SUMMARY.md Quick Reference Table; BUSINESS-RULES.md BR03, BR04, BR17, BR19, BR20, BR21, BR29, BR30, BR31 -->
## High-Impact Blocking Rules

<!-- rule: VAL-009 br+core:19-20 validation constraint severity=high depends=BR-010,BR-011 -->
- `BR03` and `BR04`: composite foods cannot use `F01` or `F27`; use `F04 ingredient` instead. See [[term-type-facet-constraints]]. (Business Rules `BR03-BR04`)
<!-- rule: VAL-010 br validation constraint severity=error depends=BR-026 -->
- `BR17`: a facet term can never be the base term. (Business Rules `BR17`)
<!-- rule: VAL-011 observed+core:43-44,58 validation guidance depends=BR-027,BR-028,BR-029,BR-030 -->
- A strict `BR19` rejection requires review of raw base and process. Use a fitting derivative when processing creates one. The local validator `d363f6b` defaults to `LOW` for both `BR19` and its `BR19+` extensions. See [[process-validation-rules]]. (Business Rules `BR19`)
<!-- rule: VAL-012 br+m2020:3 validation constraint severity=error depends=BR-032,BR-033,BR-034 -->
- `BR20` blocks deprecated terms across all hierarchies. `BR21` blocks terms the validator identifies as dismissed; dismissal can be hierarchy-specific, so check the intended reporting hierarchy and the implementation boundary in [[business-rules]]. A well-formed string does not override either blocking result. (Business Rules `BR20-BR21`; Maintenance 2020 p3)
<!-- rule: VAL-013 br validation constraint severity=error depends=BR-046,BR-047,BR-048 -->
- `BR29-BR31`: the code must use valid syntax, a real facet category, and a descriptor that belongs to that category. See [[structural-validation]]. (Business Rules `BR29-BR31`)

<!-- Source: EFSA guidance p56-60, FoodEx2 codification guidance_2025_12_v3.pdf p89-92 -->
## Practical Dataset Checks

<!-- rule: VAL-014 core:56-60+anses:89-92 dataset recommendation -->
EFSA guidance p56-60 and ANSES guidance p89-92 recommend dataset checks. Use these as review prompts. A flagged row needs investigation, and a passing code can still describe the wrong food.

<!-- rule: VAL-015 core:37-38,56-57 dataset check -->
- Decode the entire code into catalogue names and compare it with the original description. Record term type (Statef), detail (Corex) and membership and reportability in Reporting and Exposure separately. (EFSA guidance p37-38, p56-57)
<!-- rule: VAL-016 core:57+anses:89 dataset check -->
- Feed/food mismatches: feed entries should use feed terms, and food entries should not be coded with feed terms unless the source text genuinely identifies animal feed. (ANSES guidance p89)
<!-- rule: VAL-017 core:57+anses:89 dataset check -->
- Hierarchy bases: filter for hierarchy detail levels used as base terms, then replace them with reportable non-hierarchy terms where the source detail allows it. (ANSES guidance p89)
<!-- rule: VAL-018 core:58+anses:90 dataset check -->
- Check raw bases paired with treatments such as milling, drying, curing, fermentation, pickling, canning or smoking for a more appropriate derivative. Table 26 is a review list. See [[process-validation-rules]]. (EFSA guidance p58, ANSES guidance p90)
<!-- rule: VAL-019 core:58-59+anses:91 dataset check -->
- Flavouring review: check whether a flavoured product uses a food ingredient, a regulated flavouring, or both; incomplete ingredient reporting is common. See [[ingredient-facets]]. (ANSES guidance p91)
<!-- rule: VAL-020 core:59+anses:91 dataset check -->
- Look for dry infusion material coded as a prepared beverage and the reverse. (EFSA guidance p59, ANSES guidance p91)
<!-- rule: VAL-021 core:59+anses:91-92 dataset check -->
- Check generic processing first on grains and then on all raw commodities. Compare the original with the interpreted code. A grain may have been cleaned or milled into flour, bran or groats. Use a more specific treatment or derivative only when supported. (EFSA guidance p59, ANSES guidance p91-92)
<!-- rule: VAL-022 core:59-60+anses:92 dataset check -->
- `F04` on raw or derivative bases: review whether it is a legitimate minor ingredient/coating/flavour, or whether the code incorrectly used `F04` where `F01` or `F27` should describe source. (ANSES guidance p92)
<!-- rule: VAL-023 core:60+anses:92 dataset check -->
- Multiple `F01` sources on raw bases: same-nature mixed raw commodities should usually use multiple `F27 Source-commodities`, not multiple `F01 Source` descriptors. (ANSES guidance p92)
<!-- rule: VAL-024 core:60 dataset recommendation -->
- Sample unflagged records at random to catch less common errors. (EFSA guidance p60)

## Relevant Policy

- [[policy-contract]] Decision Procedure step 5 is the direct policy hook for this page: validation happens after food type, base term, and facet logic have already been resolved.
- [[policy-contract]] `R-SYNTAX-001`, `R-LENGTH-001`, and `R-FACET-001` explain the core policy expectations that the validator then checks structurally or through `BRxx` rules.

## Relevant Business Rules

- `BR03` and `BR04`: composites cannot use `F01` or `F27`. See [[business-rules]].
- `BR17`: facet terms cannot be coding bases. See [[business-rules]].
- `BR20` and `BR21`: deprecation is global; dismissal can be hierarchy-specific. Both remain blocking when returned by the validator. See [[business-rules]].
- `BR29`, `BR30`, and `BR31`: syntax, facet-category, and descriptor-membership checks. See [[business-rules]].

<!-- Source: Local validator d363f6b, MTX 17.2, Reporting and Exposure. -->
## Worked Examples

<!-- rule: VAL-025 observed+core:40 validation example -->
- `A00QH` (carrots) passes as a bare base when the food description needs no further detail.
<!-- rule: VAL-026 observed+br validation example depends=BR-010 -->
- `A03ZN#F01.A057E` triggers `BR03`. A composite such as pizza cannot carry `F01`.
<!-- rule: VAL-027 observed+br validation example depends=BR-047 -->
- `A00QH#F99.A07KQ` uses an invalid facet category (`BR30`, reported locally as `VBA-GROUP`). The valid frozen carrot code is `A00QH#F28.A07KQ`.
