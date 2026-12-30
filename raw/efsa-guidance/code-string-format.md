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
last_updated: "2026-12-29"
---

# Code String Format

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf p39-40 -->
## Syntax

```text
<base-term-code>[#Fxx.<descriptor-code>[$Fyy.<descriptor-code>]...]
```

<!-- rule: CODE-001 core:39 general definition -->
- Every FoodEx2 term code is a unique five-character alphanumeric identifier such as `A032J`. The code itself carries no human-readable meaning. (EFSA guidance p39)
<!-- rule: CODE-002 core:40 general constraint -->
- The base term is mandatory. A base-term-only code is valid; a facet-only code is not. (EFSA guidance p40)
<!-- rule: CODE-003 core:40 general constraint -->
- `#` starts the facet section. `$` separates facet descriptors. There is no trailing `$`. (EFSA guidance p40)
<!-- rule: CODE-004 core:39-40 general definition -->
- A facet is written as `Fxx.` plus a five-character descriptor code, for example `F04.A032J`. (EFSA guidance p39-40)
<!-- rule: CODE-005 core:40+anses:24 general constraint -->
- Spaces are not allowed. Only one FoodEx2 code should be stored in the field. (EFSA guidance p40; ANSES guidance p24)
<!-- rule: CODE-006 core:40+anses:24 general recommendation -->
- Facet order is not fixed by the string grammar, but EFSA/ANSES guidance recommends increasing alphanumeric order by facet header for consistent automated handling. (EFSA guidance p40; ANSES guidance p24)

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf p39-40 -->
## Worked Examples

<!-- rule: CODE-007 core:40 general example -->
- Before: `orange nectar`. After: `A03BG`. Valid because the base term stands alone. (EFSA guidance p40)
<!-- rule: CODE-008 core:40,51 general example status=historical topic=light -->
- Before: `orange nectar, calcium-fortified, sugar free, organic`. After: `A03BG#F09.A0EXH$F10.A077L$F21.A07SE`. `A03BG` is the base term; each facet segment starts with `Fxx.` and is separated by `$`. (EFSA guidance p40) The example shows the format; for light products see [[light-and-diet-products]].
<!-- rule: CODE-009 wiki+core:56+anses:42 general example topic=chocolate depends=ING-007 -->
- Adapted example with known bitter chocolate coating on candied citrus peel — `A01PS#F04.A034G$F27.A01QE$F28.A07HP`. The printed example specifies only chocolate, while `A034G` means bitter chocolate. See [[ingredient-facets]]. (EFSA guidance p56, ANSES guidance p42)

## Relevant Policy

- [[policy-contract]] `R-SYNTAX-001` and `R-LENGTH-001` govern this page directly: final codes must use the canonical `base#facetType.code($facetType2.code2...)` syntax and respect any documented length limit for the receiving field.
- [[policy-contract]] Decision Procedure step 5 is where this page applies. Syntax is checked after the coding choice has been made but before the result is accepted as complete.

## Relevant Business Rules

- `BR29`: code structure must be valid. See [[business-rules]].
- `BR30`: facet category must exist. See [[business-rules]].
- `BR31`: descriptor must belong to the chosen facet hierarchy. See [[business-rules]].
