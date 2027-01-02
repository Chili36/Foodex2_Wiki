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
last_updated: "2027-01-02"
---

# Term Type And Facet Constraints

## Core Matrix

Every FoodEx2 term has a type, and the type decides which facets it may carry. A raw commodity has a source, a derivative has a source commodity, and a composite has ingredients; the restrictions below follow from that. (EFSA guidance p19-20, p23-25)

Check term type (Statef), detail level (Corex) and target-hierarchy reportability independently. A “Yes” below requires a live, reportable term whose scope covers the sample. (EFSA guidance p24-25, p28, 2019 maintenance p8)

| Term type | Use as base term | Typical explicit facets | Main restrictions |
| --- | --- | --- | --- |
| `r` raw commodity | Yes | `F01` when narrowing a generic implicit source or supplying a missing one, `F27` for mixtures, minor-ingredient `F04`, allowed `F03` and `F28` | `F04` is only for minor added ingredients (`BR12`). Check `F27` against the base or implicit source commodity (`BR01`), `F03` against `BR13` and `F28` against `BR19`. |
| `d` derivative | Yes | `F01`, `F27`, minor-ingredient `F04`, `F28`, `F03` | `F01` only with exactly one `F27` (`BR06-BR07`); `F27` must be more specific than implicit (`BR05`) and should describe the constitutive source commodity; `F04` is only for minor later-added ingredients (`BR12`) |
| `c` / `s` composite | Yes | `F04`, `F28` | No `F01` or `F27` (`BR03-BR04`) |
| `g` broad or mixed | If eligible | Case-specific | Check actual food scope and target hierarchy |
| `f` facet term | No | None | Cannot be a base term (`BR17`) |
| `n` natural source | If eligible | Case-specific | Distinguish a reportable matrix from an organism used only as a descriptor |

Corex `H` marks a hierarchy term (`BR23–24`). Prefer a fitting non-hierarchy term. If core detail is unavailable, an intermediate `P` non-specific term may give more supported detail than an `M` generic term. Avoid legacy “other” navigation groups. The `F26` decision depends on the missing information. (EFSA guidance p24-25, p57)

In MTX 17.2, `A170H` Tritordeum (`n/E`), `A03TE` Meat imitates (`g/C`) and `A00FT` Head brassica (`r/P`) are all reportable in both Reporting and Exposure. The local `BR10` check differs from Corex. See [[business-rules]].

## Practical Reading

Raw terms normally carry `F01 Source` implicitly. Check inherited facets before adding a known source absent from a generic raw base or narrowing a broad one. Never repeat the selected commodity. For a genuinely minor ingredient, coating or flavouring use `F04` under `BR12`. (EFSA guidance p19-20, p48-49, p54-56)

Derivatives normally use `F27` for the originating commodity. EFSA describes a rare `F01` fallback when the specific derivative and source commodity are both missing from the catalogue but a single source is known. The local validator requires exactly one `F27`, implicit or explicit, for derivative `F01`. See [[implicit-vs-explicit-facets]] for how to handle that conflict. A minor added ingredient belongs in `F04`, as explained in [[ingredient-facets]]. (EFSA guidance p19-20, p49, p56, Business Rules `BR05`, `BR06`, `BR07`)

Composites use ingredient logic, not source logic. Reach for `F04`, not `F01` or `F27`, after [[base-term-selection]] has already established that the food is composite. (Business Rules `BR03-BR04`, `BR12`; EFSA guidance p19-20)

Powders and other divided forms are where the raw and derivative types are most often confused. `BR13` blocks the seven disintegration-family `F03` descriptors on raw commodities. A `BR13` rejection identifies an invalid raw-base/F03 combination; it does not determine the correct base-term class. Use an applicable derivative base where required, or retain the appropriate raw base and describe known, permitted grinding through `F28.A07LA`. Check scope even when a search misses a derivative. See [[process-facets]]. (EFSA guidance p43-44, Table 22, Business Rules `BR13`, `BR19`)

EFSA's IDATA reply supports grinding for turmeric powder (`A01AC#F28.A07LA`). Wiki interpretation, not EFSA text: "Powder" on another identified food that the raw base covers counts as grinding evidence unless the source states another process. An applicable derivative base still takes precedence. (EFSA guidance p43-44)

## Worked Examples

A raw commodity with `F28.A07KQ` freezing is valid when the process is allowed for that raw term. (Compact JSON validation examples; `BR19`)

A raw commodity with `F03.A06JD` powder is invalid under `BR13`; reassess the product before choosing the repair. Use an applicable derivative base where required, or retain a suitable raw base with known, permitted grinding `F28.A07LA`. The rejected F03 combination alone does not decide between these paths. (EFSA guidance p43-44; Business Rules `BR13`, `BR19`)

`F03.A0CEA` Solid (soft or hard) and `F03.A06JL` Liquid are outside the `BR13` disintegration list. Use a permitted physical state only if accurate and informative.

In the local validator `A03ZN#F27.A00VV` (pizza with basil) fails `BR04`. The composite takes the ingredient instead, `A03ZN#F04.A00VV`.

## Relevant Policy

Determine the food type first, choose the matching origin-facet family, and avoid redundant explicit facets. In practice: classify the food type ([[base-term-selection]]), then apply origin and tie-break rules before final code composition.

## Relevant Business Rules

Under `BR01`, raw-term `F27` must refine the source chain. Under `BR03` and `BR04`, composites cannot use `F01` or `F27`. `BR05`, `BR06`, and `BR07` are the derivative source and `F01` restrictions. Under `BR12`, `F04` on raw or derivative terms is minor-ingredient only. Under `BR13`, seven disintegration-family `F03` descriptors are not allowed on raw commodities; this is neither a blanket ban on all `F03` nor a rule that every physically powdered food needs a derivative base. Under `BR17`, `BR23`, and `BR24`, facet terms and hierarchy terms should not win as base terms. See [[business-rules]] and [[process-facets]].
