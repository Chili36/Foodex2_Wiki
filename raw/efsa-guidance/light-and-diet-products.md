---
title: "Light And Diet Products"
select_when: >-
  The product is a light, diet, zero, low-fat, fat-free, skimmed, low-sugar,
  sugar-free, no-added-sugar or lactose-reduced version of a food, or is
  naturally low in fat or sugar, and the case must decide which F10
  descriptors apply, whether the light descriptor is required or already
  implicit, and whether a sweetener belongs in F08.
source_tier: "mixed"
sources:
  - "EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf"
related:
  - "[[facet-coding-rules]]"
  - "[[implicit-vs-explicit-facets]]"
last_updated: "2026-12-29"
---

# Light And Diet Products

## Light And Diet Products

<!-- rule: FAC-027 core:51 general guidance topic=light -->
- EFSA rule: no-sugar, low-sugar and reduced-fat alternatives of a standard product are reported with `F10.A0CRG` (light). They are often called `light`, `diet` or `zero`, and what distinguishes them is the reduced caloric content. (EFSA guidance p51)
<!-- rule: FAC-028 wiki+core:51 general interpretation topic=light depends=FAC-027 -->
- Wiki interpretation, not EFSA text: a low-fat, low-sugar or sugar-free version of a product that normally contains more fat or sugar counts as such an alternative, even when the source does not say `light` or mention calories. Low-fat yoghurt therefore takes `F10.A0CRG` with `F10.A077C`. If the source explicitly states unchanged energy, do not assume reduced calories from the substitution alone.
<!-- rule: FAC-029 core:51-52 general guidance topic=light -->
- EFSA rule: the other descriptors say how the calories were reduced, and should not be reported for these products without `F10.A0CRG`. They include `F10.A077C` low fat, `F10.A077D` fat free, `F10.A077H` skimmed, `F10.A077K` without added sugar, `F10.A077M` low or reduced sugar and `F10.A077L` sugar free. Name the sweetener in `F08` when it is known; EFSA calls this particularly important. (EFSA guidance p51-52)
<!-- rule: FAC-030 core:51 general example topic=light -->
- Some groups already carry `F10.A0CRG`, for example `A03FV`, `A03FX` and `A044Y`. Do not repeat it there. (EFSA guidance p51; MTX 17.2)
<!-- rule: FAC-031 wiki+core:51 general interpretation topic=light depends=FAC-027 -->
- Wiki interpretation, not EFSA text: EFSA bases the rule on reduced calories but also lists the lactose descriptors in the same table. A product that is only lactose free or low in lactose is not a light product, so it takes `F10.A0CQD` or `F10.A0B8N` without `F10.A0CRG`.
<!-- rule: FAC-032 wiki+core:51 general interpretation topic=light depends=FAC-027 -->
- Wiki interpretation, not EFSA text: a food that is naturally low in fat or sugar is not a light product. `F10.A077C` covers `naturally or reduced`, so lean meat takes it without `F10.A0CRG`.
<!-- rule: FAC-033 wiki+core:40,51 general interpretation topic=light depends=FAC-027 -->
- Wiki interpretation, not EFSA text: the orange nectar example on p40 has `sugar free` without `F10.A0CRG`. It illustrates the code format; for coding, follow the rule on p51.

## Relevant Policy

- [[policy-contract]] `C08` and `R-DESC-001`: add `F10` only when it is not already implicit in the base term.

## Relevant Business Rules

- `BR30` and `BR31`: each descriptor must belong to its facet category. See [[business-rules]].
