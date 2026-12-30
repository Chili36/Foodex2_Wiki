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
last_updated: "2026-12-30"
---

# Validation Rules Overview

## Two Validation Layers

A FoodEx2 code can be wrong in two different ways: it can be malformed, or it can be well formed and still say something FoodEx2 does not allow. The validator checks for both, in that order.

The validator runs structural checks first, then business rules. Structural checks cover syntax, facet parsing, descriptor lookup, implicit-facet cleanup, and duplicate/cardinality issues. Business rules then apply `BR01-BR31` to term type, hierarchy, process, and lifecycle constraints. (Validation Rules Summary; Business Rules Overview)

A code can be syntactically clean but still fail policy rules such as `BR03`, `BR17`, or `BR20`. See [[structural-validation]] and [[term-type-facet-constraints]]. (Validation Rules Summary)

## Severity Model

Each business rule has a severity, and the severity decides whether a message stops the code or only informs. This table follows the semaphore levels in the local validator's bundled `warningMessages.txt` at `d363f6b`. Check the version and active settings in [[business-rules]].

| Severity | Effect | Typical rules |
| --- | --- | --- |
| `ERROR` | Blocking | `BR17`, `BR19-BR21`, `BR25`, `BR29-BR31` |
| `HIGH` | Hard warning treated as invalid | `BR01`, `BR03-BR08`, `BR13-BR14`, `BR16`, `BR24`, `BR26-BR28` |
| `LOW` | Advisory only | `BR11-BR12`, `BR15`, `BR23` |
| `NONE` | Informational only | `BR10`, `BR22` |

`BR02`, `BR09`, and `BR18` are placeholders and are not currently implemented. (Business Rules Overview; Compact JSON)

Three rules behave differently from what their name or declared severity suggests. `BR13` is precise: it blocks seven disintegration-family `F03` descriptors on raw commodities, not all `F03` descriptors. (Business Rules `BR13`)

In the local validator at `d363f6b`, `BR10` checks natural sources (`n`) instead of non-specific detail (`P`). Never infer eligibility from that signal. See [[business-rules]].

`BR26` has declared severity `HIGH` but is inactive in both the observed ICT call path and the sibling validator at `d363f6b`. BR27 remains active.

## High-Impact Blocking Rules

These are the rules that most often reject a code that looked reasonable.

`BR03` and `BR04`: composite foods cannot use `F01` or `F27`; use `F04 ingredient` instead. See [[term-type-facet-constraints]]. (Business Rules `BR03-BR04`; EFSA guidance p19-20)

`BR17`: a facet term can never be the base term. (Business Rules `BR17`)

A strict `BR19` rejection requires review of raw base and process. Use a fitting derivative when processing creates one. The local validator `d363f6b` defaults to `LOW` for both `BR19` and its `BR19+` extensions. See [[process-validation-rules]]. (Business Rules `BR19`; EFSA guidance p43-44, p58)

`BR20` blocks deprecated terms across all hierarchies. `BR21` blocks terms the validator identifies as dismissed; dismissal can be hierarchy-specific, so check the intended reporting hierarchy and the implementation boundary in [[business-rules]]. A well-formed string does not override either blocking result. (Business Rules `BR20-BR21`; Maintenance 2020 p3)

`BR29-BR31`: the code must use valid syntax, a real facet category, and a descriptor that belongs to that category. See [[structural-validation]]. (Business Rules `BR29-BR31`)

## Practical Dataset Checks

A validator can only say that a code is allowed. It cannot say that the code describes the food. EFSA guidance p56-60 and ANSES guidance p89-92 recommend dataset checks. Use these as review prompts. A flagged row needs investigation, and a passing code can still describe the wrong food.

Decode the entire code into catalogue names and compare it with the original description. Record term type (Statef), detail (Corex) and membership and reportability in Reporting and Exposure separately. (EFSA guidance p37-38, p56-57)

Feed/food mismatches: feed entries should use feed terms, and food entries should not be coded with feed terms unless the source text genuinely identifies animal feed. (EFSA guidance p57; ANSES guidance p89)

Hierarchy bases: filter for hierarchy detail levels used as base terms, then replace them with reportable non-hierarchy terms where the source detail allows it. (EFSA guidance p57; ANSES guidance p89)

Check raw bases paired with treatments such as milling, drying, curing, fermentation, pickling, canning or smoking for a more appropriate derivative. Table 26 is a review list. See [[process-validation-rules]]. (EFSA guidance p58, ANSES guidance p90)

Flavouring review: check whether a flavoured product uses a food ingredient, a regulated flavouring, or both; incomplete ingredient reporting is common. See [[ingredient-facets]]. (EFSA guidance p58-59; ANSES guidance p91)

Look for dry infusion material coded as a prepared beverage and the reverse. (EFSA guidance p59, ANSES guidance p91)

Check generic processing first on grains and then on all raw commodities. Compare the original with the interpreted code. A grain may have been cleaned or milled into flour, bran or groats. Use a more specific treatment or derivative only when supported. (EFSA guidance p59, ANSES guidance p91-92)

`F04` on raw or derivative bases: review whether it is a legitimate minor ingredient/coating/flavour, or whether the code incorrectly used `F04` where `F01` or `F27` should describe source. (EFSA guidance p59-60; ANSES guidance p92)

Multiple `F01` sources on raw bases: same-nature mixed raw commodities should usually use multiple `F27 Source-commodities`, not multiple `F01 Source` descriptors. (EFSA guidance p60; ANSES guidance p92)

Sample unflagged records at random to catch less common errors. (EFSA guidance p60)

## Worked Examples

`A00QH` (carrots) passes as a bare base when the food description needs no further detail. (EFSA guidance p40)

`A03ZN#F01.A057E` triggers `BR03`. A composite such as pizza cannot carry `F01`.

`A00QH#F99.A07KQ` uses an invalid facet category (`BR30`, reported locally as `VBA-GROUP`). The valid frozen carrot code is `A00QH#F28.A07KQ`.

## Relevant Policy

[[policy-contract]] Decision Procedure step 5 is the direct policy hook for this page: validation happens after food type, base term, and facet logic have already been resolved. [[policy-contract]] `R-SYNTAX-001`, `R-LENGTH-001`, and `R-FACET-001` explain the core policy expectations that the validator then checks structurally or through `BRxx` rules.

## Relevant Business Rules

Under `BR03` and `BR04`, composites cannot use `F01` or `F27`. Under `BR17`, facet terms cannot be coding bases. For `BR20` and `BR21`, deprecation is global; dismissal can be hierarchy-specific. Both remain blocking when returned by the validator. `BR29`, `BR30`, and `BR31` are the syntax, facet-category, and descriptor-membership checks. See [[business-rules]].
