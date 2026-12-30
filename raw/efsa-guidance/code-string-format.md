---
title: "FoodEx2 Code String Format"
select_when: >-
  If the code the coder will produce carries explicit facet segments — one or
  many — assembling it needs this page: the five-character base term, the
  introducer and separators between segments, segment ordering, and the
  no-spaces and one-code-per-field rules that keep a multi-segment code
  syntactically well formed.
source_tier: "mixed"
sources:
  - "EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf"
  - "FoodEx2 codification guidance_2025_12_v3.pdf"
related:
  - "[[foodex2-overview]]"
  - "[[facet-coding-rules]]"
  - "[[implicit-vs-explicit-facets]]"
last_updated: "2026-12-30"
---

# Code String Format

## Syntax

A FoodEx2 code is one string: a base term, optionally followed by facets.

```text
<base-term-code>[#Fxx.<descriptor-code>[$Fyy.<descriptor-code>]...]
```

Every FoodEx2 term code is a unique five-character alphanumeric identifier such as `A032J`. The code itself carries no human-readable meaning. (EFSA guidance p39) A facet is written as `Fxx.` plus a five-character descriptor code, for example `F04.A032J`. (EFSA guidance p39-40)

The string is built from these two pieces with two separators. The base term is mandatory. A base-term-only code is valid; a facet-only code is not. `#` starts the facet section. `$` separates facet descriptors. There is no trailing `$`. (EFSA guidance p40)

Spaces are not allowed. Only one FoodEx2 code should be stored in the field. (EFSA guidance p40; ANSES guidance p24)

Facet order is not fixed by the string grammar, but EFSA/ANSES guidance recommends increasing alphanumeric order by facet header for consistent automated handling. (EFSA guidance p40; ANSES guidance p24)

The number of added facet descriptors is, in principle, not limited. For practical purposes, add only facets that define a sub-group within the food group more precisely. Individual facets can still have their own limits; see [[structural-validation]]. (EFSA guidance p40)

Wiki interpretation, not EFSA text: a data field that receives the code may have a documented length limit. Check it, and if a code is longer, flag the problem and keep the complete code. Never cut a code to make it fit. In ChemMon the 250-character limit belongs to the text fields, not to the matrix code fields; see [[domain-specific-validation]].

## Worked Examples

The sample `orange nectar` is coded `A03BG`. It is valid because the base term stands alone. (EFSA guidance p40)

The sample `orange nectar, calcium-fortified, sugar free, organic` is coded `A03BG#F09.A0EXH$F10.A077L$F21.A07SE`. `A03BG` is the base term; each facet segment starts with `Fxx.` and is separated by `$`. (EFSA guidance p40) The example shows the format; for light products see [[light-and-diet-products]].

An adapted example with known bitter chocolate coating on candied citrus peel is `A01PS#F04.A034G$F27.A01QE$F28.A07HP`. The printed example specifies only chocolate, while `A034G` means bitter chocolate. See [[ingredient-facets]]. (EFSA guidance p56, ANSES guidance p42)

## Relevant Policy

Final codes use the canonical `base#facetType.code($facetType2.code2...)` syntax and respect any documented length limit for the receiving field. Syntax is checked after the coding choice has been made but before the result is accepted as complete; see [[structural-validation]].

## Relevant Business Rules

`BR29` requires a valid code structure, `BR30` that the facet category exists, and `BR31` that the descriptor belongs to the chosen facet hierarchy. See [[business-rules]].
