---
title: "Production Method Facets"
select_when: >-
  The case depends on how an animal or plant was produced or raised: wild,
  gathered or hunted versus farmed, organic versus conventional versus
  extensive, controlled housing, household-raised animals, or pig farm type,
  and whether that detail belongs in F21 or F29 and may be inferred.
source_tier: "mixed"
sources:
  - "EFSA Supporting Publications - 2020 -  - FoodEx2 maintenance 2019.pdf"
  - "EFSA Supporting Publications - 2026 - Chemical monitoring reporting guidance  2026 data collection.pdf"
  - "EFSA Supporting Publications - 2023 -  - FoodEx2 maintenance 2022.pdf"
  - "EFSA Supporting Publications - 2024 -  - FoodEx2 maintenance 2023.pdf"
  - "EFSA Supporting Publications - 2026 -  - FoodEx2 maintenance 2025.pdf"
related:
  - "[[facet-coding-rules]]"
  - "[[animal-sampling-facets]]"
  - "[[maintenance-2025]]"
last_updated: "2026-12-29"
---

# Production Method Facets

## Wild, Conventional And Extensive Production

<!-- rule: FAC-034 m2019:14+cm2026:54 general change topic=wild -->
- EFSA rule: for game meat, add `F21.A07RY` (wild, gathered or hunted) explicitly when the animal was wild or hunted, and do not add it when the animal was farmed or raised. It is no longer implicit in `A01TF` Wild goose fresh meat, because meat of game geese that were not wild is coded there too. (2019 maintenance p14; ChemMon 2026 p54)
<!-- rule: FAC-035 wiki general observation topic=wild -->
- `F21.A07RY` also covers plants: its scope note says that the animal or plant grew in wild conditions and was gathered or collected. Use it for berries or mushrooms gathered in the wild. (MTX 17.2 A07RY)
<!-- rule: FAC-036 wiki+m2019:14 general interpretation topic=wild depends=FAC-034 -->
- Wiki interpretation, not EFSA text: a game species name alone, such as deer or pheasant, does not show that the animal was wild. Look for wording such as `wild`, `hunted` or `shot`.
<!-- rule: FAC-037 m2019:15-16 general change -->
- EFSA rule: `conventional` has two meanings with separate descriptors. `F21.A0C6Y` means non-organic production. `F21.A18FG` means extensive, non-intensive production. (2019 maintenance p15-16)

## Animal Husbandry And Farm Type

<!-- rule: FAC-015 m2022:12-13,17+m2023:16 animals change topic=controlled-housing -->
- Pig Trichinella reporting replaced `A07SF` with `F21.A18YL` for controlled housing recognised by the competent authority and `F21.A18YM` for controlled housing it does not recognise. `F21.A18YP` covers a different unlisted method. Missing evidence establishes none of these. (2022 maintenance p12-13, p17, 2023 maintenance p16)
<!-- rule: FAC-019 m2025:13 animals change -->
- `F21.A1B1W Domesticated` was introduced for One Health pathogen results from domestic animals raised in households. Use the source-supported husbandry meaning, rather than treating it as a generic synonym for all farmed animals. (2025 maintenance p13)
<!-- rule: FAC-020 m2025:15,17 animals change -->
- For pig farm-type reporting in the MRSA/SIGMA context, `A1A9M Farrow-to-finish`, `A1A9N Weaner-to-finish` and `A1A9P Finisher` belong in `F29 Purpose-of-raising`. They became non-reportable in `F21 Production-method` while remaining reportable in F29. Check membership in the intended facet; this is not global deprecation. See [[maintenance-2025]] and [[business-rules]]. (2025 maintenance p15, p17)

## Relevant Policy

- [[policy-contract]] `R-DESC-001`: `F21` may be added when the information is present and not already implicit.

## Relevant Business Rules

- `BR21`: a descriptor dismissed in one facet hierarchy can remain reportable in another. See [[business-rules]].
- `BR30` and `BR31`: each descriptor must belong to its facet category. See [[business-rules]].
