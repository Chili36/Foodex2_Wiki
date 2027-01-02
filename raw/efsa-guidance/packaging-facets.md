---
title: "Packaging Facets"
select_when: >-
  The case describes the marketed container or the materials of a combined
  package and needs to code packaging format and packaging material separately
  from any preservation process, deciding whether the pack detail matters for
  the reporting purpose at all.
source_tier: "mixed"
sources:
  - "EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf"
  - "EFSA Supporting Publications - 2026 - Chemical monitoring reporting guidance  2026 data collection.pdf"
  - "FoodEx2 codification guidance_2025_12_v3.pdf"
related:
  - "[[facet-coding-rules]]"
  - "[[code-string-format]]"
  - "[[process-facets]]"
  - "[[chemical-monitoring-foodex2]]"
last_updated: "2027-01-02"
---

# Packaging Facets

## When Packaging Is Coded

FoodEx2 can describe how a food is packed, but most codes do not need it. `F18 Packaging-format` and `F19 Packaging-material` are general FoodEx2 facets. Add them when the packaging matters for the product or the data-collection purpose. Add them case by case, not by default for every food: whether packaging facets are needed is driven by the purpose of the data collection. (EFSA guidance p46-47)

## F18 Vs F19

The two facets answer different questions about the same package: what shape it has, and what it is made of. (EFSA guidance p46-47; ANSES guidance p16; ChemMon 2026 p54-55)

| Facet | Meaning | Example |
| --- | --- | --- |
| `F18` | Container or wrap format | `jar`, `bottle`, `box` |
| `F19` | Material of the whole primary package, including combined layers | `glass`, `polypropylene`, `laminated paper-plastic foil` |

If the query says `glass jar`, the natural split is `F18 jar` plus `F19 glass`. (ChemMon 2026 p54-55)

Wiki interpretation, not EFSA text: if the query gives only the container shape, add only `F18`; if it gives only the material, add only `F19`. (Inference from ChemMon 2026 p54-55)

For a laminate, use a descriptor covering all known layers, such as `F19.A07PN` for laminated paper-plastic foil without metal. Prefer the matching combination over listing each layer separately. The food-contact layer alone can lose information. (ANSES guidance p16, ChemMon 2026 p54)

EFSA lists `F19` as repeatable (EFSA guidance p36, Table 20). MTX 17.2 also marks it repeatable, although the F19 attribute note says one descriptor per entry. The root term `A0B98` allows an exception when separate parts of the primary container use different materials, such as a metal can with plastic ends. (MTX 17.2 F19 and A0B98 scope notes)

## Food Sold Without Packaging

The absence of packaging is itself information for some substances, and it has its own descriptor. EFSA rule: food sold without packaging can be reported as `F10.A18PX` (not packed), for example `A03ZN#F10.A18PX` for an unpacked takeaway pizza. Do not combine it with `F18` or `F19`; the ChemMon check CHEMON83 warns about that. The descriptor is recommended for plasticising agents such as phthalates. (ChemMon 2026 p45, p54, p134)

Wiki interpretation, not EFSA text: use `F10.A18PX` only when the source says that the food was not packed. Missing packaging information does not mean `not packed`.

## Substances Where Packaging Matters

Packaging becomes important when the substance being analysed can come from the package.

EFSA rule: when bisphenols are analysed, `F19` is mandatory. The ChemMon check CHEMON14 gives an error without it. (ChemMon 2026 p46, p98, p117)

For phthalates in packed food, EFSA calls the packaging material (`F19`) crucial and recommends describing the format (`F18`) as well. (ChemMon 2026 p45-46)

Wiki interpretation, not EFSA text: EFSA does not say how to report bisphenols in food that was not packed. CHEMON14 requires `F19`, while CHEMON83 warns against `F19` together with `F10.A18PX`. Do not invent a packaging material; code what the source says and point out the conflict.

## PAH Monitoring

For polycyclic aromatic hydrocarbons (PAH), ChemMon recommends `F19 Packaging-material` to describe the container or wrapper holding the product as marketed (Table 8 p93, CHEMON15). This is a substance-specific reporting recommendation; it does not require packaging facets in unrelated cases. (ChemMon 2026 p93, p117)

Do not substitute the laboratory sample container for the marketed package. The source separately discusses inert sample containers to avoid contamination during sampling and analysis. See [[contaminants-foodex2]] for the reporting context. (ChemMon 2026 p93)

## Packaging Is Not The Same As Process

A package and a preservation process often arrive in the same words, such as `in a jar`, and they are still two separate facts. `F18` and `F19` describe the marketed package. `F28` describes a treatment or preservation process. See [[process-facets]]. (EFSA guidance p17-18; ChemMon 2026 p55)

`Jarring` can be added as a process descriptor when it is part of the preservation state of the product. (EFSA guidance p17-18)

Wiki interpretation, not EFSA text: a `jar` alone supports `F18` and maybe `F19`; it does not by itself prove a specific thermal treatment such as `pasteurisation`. Code packaging and process separately. (Inference from ChemMon 2026 p54-55)

## Worked Examples

The sample `pizza taken in a takeaway shop, packed in a laminated pizza box` is coded `A03ZN#F18.A07NL$F19.A07PN`. Packaging alone can be enough when the marketed pack matters. (ChemMon 2026 p54)

The sample `infant formula based on milk, heated in the microwave inside a plastic feeding bottle` is coded `A03QF#F28.A07HB$F18.A07NM$F19.A16RX`. Process and packaging can coexist, but they are separate descriptors. (ChemMon 2026 p55)

For `preserved cucumbers in a glass jar` the source gives a pattern and no single code: start from the preserved-vegetable base term and add the `jarring` process facet via `F28`. If the marketed pack detail matters, add `F18`/`F19` packaging facets separately. This example illustrates that process and packaging are independent decisions. (EFSA guidance p17-18)

## Relevant Policy

Packaging facets are optional explicit descriptors and should only be added when the packaging detail matters for the coding purpose. Do not add packaging facets that merely restate unsupported or already implicit information; see [[implicit-vs-explicit-facets]].

## Relevant Business Rules

No packaging-specific `BRxx` rule governs this page by itself. If packaging facets are added incorrectly, the general validator checks in [[business-rules]] still apply, especially `BR29-BR31` for structure, facet-category validity, and descriptor membership.
