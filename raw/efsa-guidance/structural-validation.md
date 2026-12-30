---
title: "Structural Validation"
select_when: >-
  The case involves the pre-business-rule structural gate: base-term length and
  existence, facet parsing, descriptor-to-category membership, automatic
  removal of implicit facets, and duplicate or single-cardinality detection.
source_tier: "mixed"
sources:
  - "EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf"
  - "EFSA Supporting Publications - 2026 - Chemical monitoring reporting guidance  2026 data collection.pdf"
  - "docs/VBA_STRUCTURAL_RULES_SUMMARY.md"
  - "docs/VALIDATION_RULES_SUMMARY.md"
  - "BUSINESS-RULES.md"
  - "BUSINESS-RULES-COMPACT.json"
  - "business_rules.md"
related:
  - "[[code-string-format]]"
  - "[[validation-rules]]"
  - "[[term-type-facet-constraints]]"
last_updated: "2026-12-30"
---

# Structural Validation

## Syntax Checks

Structural validation asks only whether the code is a well-formed FoodEx2 string made of terms that exist. It says nothing yet about whether the combination makes sense.

The base term must be exactly 5 alphanumeric characters and must exist in the term database. Each explicit facet must use `Fxx.YYYYY` format. The first facet is introduced by `#`; later facets use `$`. See [[code-string-format]]. (VBA Structural Rules Summary; EFSA guidance p39-40)

Structural validation runs before business rules, so malformed codes fail early. (Validation Rules Summary)

## Descriptor And Facet Checks

Every facet descriptor must exist in the database and belong to the declared facet category. (VBA Structural Rules Summary)

The local validator `d363f6b` removes exact matches in the base's direct implicit facets (`VBA-IMPLICIT`). Check inherited detail too, and distinguish different descriptors within one facet family. See [[implicit-vs-explicit-facets]]. (Local `vba-validator.js`, `checkAndRemoveImplicitFacets`)

Duplicate facet instances are flagged. Single-cardinality facet groups allow only one explicit value: `F01`, `F02`, `F03`, `F07`, `F11`, `F22`, `F24`, `F26`, `F30`, `F32`, `F34`. (`BR25`; Compact JSON)

`F33` is the facet where repetition is expected. `F33` has one descriptor per legislative sublist and may repeat across sublists when applicable. Check the reporting purpose separately from `BR25`. (EFSA guidance p36, Table 20)

For ChemMon 2026 acrylamide monitoring, an implicit additive class does not fulfil the explicit acrylamide class requirement. On potato crisps made from fresh potatoes, `A011L#F33.A169D` adds an acrylamide class distinct from implicit `F33.A0C1A` in MTX 17.2. (ChemMon 2026 p42, p117, CHEMON12)

## Validation Order

The sibling validator at `d363f6b` applies these checks in `vba-validator.js`.

1. Check base-term format and existence.
2. Check separators and parse the facet string.
3. Validate facet format.
4. Remove exact matches to direct implicit facets.
5. Verify descriptor existence and category membership.
6. Check single-cardinality and duplicates.
7. Check the remaining facets against active business rules.

Structural errors can coexist with business-rule messages. Check validity of the original input even if a cleaned code is offered.

## Worked Examples

`A00QH#F28.A07KQ` (frozen carrots) passes. Repeating the freezing facet in `A00QH#F28.A07KQ$F28.A07KQ` fails the local duplicate check (`VBA-DUPLICATE`).

`A00QH#F28` is incomplete (`BR29`, reported locally as `VBA-FORMAT`).

Take a code where an explicit facet duplicates one already implicit in the base term. The validator removes the redundant facet, keeps the cleaned code, and emits a warning. (VBA Structural Rules Summary)

## Relevant Policy

[[policy-contract]] Decision Procedure step 5 and `R-SYNTAX-001` / `R-LENGTH-001` govern this page directly: structural validation is the final gate before a composed code is accepted. [[policy-contract]] `R-FACET-001` explains why duplicate implicit detail should be removed before the final code is treated as clean.

## Relevant Business Rules

Under `BR25`, single-cardinality facet families allow only one value. `BR29`, `BR30`, and `BR31` are the structure, facet-category validity, and descriptor-membership checks. See [[business-rules]].
