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
last_updated: "2026-12-28"
---

# Packaging Facets

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf p46-47 -->
## Core Rule

<!-- rule: PKG-001 core:46-47 general guidance -->
- `F18 Packaging-format` and `F19 Packaging-material` are general FoodEx2 facets. Add them when the packaging matters for the product or the data-collection purpose. (EFSA guidance p46-47)
<!-- rule: PKG-002 core:46-47 general guidance -->
- Add them case by case, not by default for every food. Whether packaging facets are needed is driven by the purpose of the data collection. (EFSA guidance p46-47)

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf p46-47; EFSA Supporting Publications - 2026 -  - Chemical monitoring reporting guidance  2026 data collection.pdf p54-55 -->
## F18 Vs F19

<!-- rule: PKG-003 core:46-47+anses:16+cm2026:54-55 general definition -->
| Facet | Meaning | Example |
| --- | --- | --- |
| `F18` | Container or wrap format | `jar`, `bottle`, `box` |
| `F19` | Material of the whole primary package, including combined layers | `glass`, `polypropylene`, `laminated paper-plastic foil` |

<!-- rule: PKG-004 anses:16+cm2026:54 general recommendation topic=packaging -->
- For combined materials use a descriptor covering all known layers, such as `F19.A07PN` for laminated paper-plastic foil without metal. The food-contact layer alone can lose information. MTX 17.2 marks F19 repeatable but its scope note allows one descriptor. Prefer the matching combination over listing a descriptor per layer. (ANSES guidance p16, ChemMon 2026 p54, MTX 17.2 F19)
<!-- rule: PKG-005 wiki+cm2026:54-55 general example -->
- If the query says `glass jar`, the natural split is `F18 jar` plus `F19 glass`. (ChemMon 2026 p54-55)
<!-- rule: PKG-006 cm2026:45,54,134 chemmon check severity=warning topic=packaging -->
- EFSA rule: food sold without packaging can be reported as `F10.A18PX` (not packed), for example `A03ZN#F10.A18PX` for an unpacked takeaway pizza. Do not combine it with `F18` or `F19`; the ChemMon check CHEMON83 warns about that. The descriptor is recommended for plasticising agents such as phthalates. (ChemMon 2026 p45, p54, p134)
<!-- rule: PKG-007 cm2026:46,98,117 contaminants requirement severity=error topic=bisphenols -->
- EFSA rule: when bisphenols are analysed, `F19` is mandatory. The ChemMon check CHEMON14 gives an error without it. (ChemMon 2026 p46, p98, p117)
<!-- rule: PKG-019 cm2026:46 contaminants recommendation topic=phthalates -->
- For phthalates in packed food, EFSA calls `F19` crucial. (ChemMon 2026 p46)
<!-- rule: PKG-008 wiki+cm2026:117,134 contaminants interpretation topic=bisphenols depends=PKG-006,PKG-007 -->
- Wiki interpretation, not EFSA text: EFSA does not say how to report bisphenols in food that was not packed. CHEMON14 requires `F19`, while CHEMON83 warns against `F19` together with `F10.A18PX`. Do not invent a packaging material; code what the source says and point out the conflict.
<!-- rule: PKG-009 wiki+cm2026:45,54,134 general interpretation topic=packaging -->
- Wiki interpretation, not EFSA text: use `F10.A18PX` only when the source says that the food was not packed. Missing packaging information does not mean `not packed`.
<!-- rule: PKG-010 wiki+cm2026:54-55 general interpretation -->
- Wiki interpretation, not EFSA text: if the query gives only the container shape, add only `F18`; if it gives only the material, add only `F19`. (Inference from ChemMon 2026 p54-55)

<!-- Source: ChemMon 2026 Table 8 p93, CHEMON15 -->
## PAH Monitoring

<!-- rule: PKG-011 cm2026:93,117 contaminants recommendation severity=warning topic=PAH -->
- For polycyclic aromatic hydrocarbons (PAH), ChemMon recommends `F19 Packaging-material` to describe the container or wrapper holding the product as marketed (Table 8 p93, CHEMON15). This is a substance-specific reporting recommendation; it does not require packaging facets in unrelated cases.
<!-- rule: PKG-012 cm2026:93 contaminants guidance topic=PAH -->
- Do not substitute the laboratory sample container for the marketed package. The source separately discusses inert sample containers to avoid contamination during sampling and analysis. See [[contaminants-foodex2]] for the reporting context.

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf p17-18; EFSA Supporting Publications - 2026 -  - Chemical monitoring reporting guidance  2026 data collection.pdf p55 -->
## Packaging Is Not The Same As Process

<!-- rule: PKG-013 core:17-18+cm2026:55 general guidance -->
- `F18` and `F19` describe the marketed package. `F28` describes a treatment or preservation process. See [[process-facets]]. (EFSA guidance p17-18; ChemMon 2026 p55)
<!-- rule: PKG-014 core:17-18 general guidance -->
- `Jarring` can be added as a process descriptor when it is part of the preservation state of the product. (EFSA guidance p17-18)
<!-- rule: PKG-015 wiki+cm2026:54-55 general interpretation -->
- Wiki interpretation, not EFSA text: a `jar` alone supports `F18` and maybe `F19`; it does not by itself prove a specific thermal treatment such as `pasteurisation`. Code packaging and process separately. (Inference from ChemMon 2026 p54-55)

<!-- Source: EFSA Supporting Publications - 2026 -  - Chemical monitoring reporting guidance  2026 data collection.pdf p54-55; EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf p17-18 -->
## Worked Examples

<!-- rule: PKG-016 cm2026:54 chemmon example -->
- Before: `pizza taken in a takeaway shop, packed in a laminated pizza box`. After: `A03ZN#F18.A07NL$F19.A07PN`. Packaging alone can be enough when the marketed pack matters. (ChemMon 2026 p54)
<!-- rule: PKG-017 cm2026:55 chemmon example -->
- Before: `infant formula based on milk, heated in the microwave inside a plastic feeding bottle`. After: `A03QF#F28.A07HB$F18.A07NM$F19.A16RX`. Process and packaging can coexist, but they are separate descriptors. (ChemMon 2026 p55)
<!-- rule: PKG-018 wiki+core:17-18 general example -->
- Before: `preserved cucumbers in a glass jar`. Pattern (no single code given in source): start from the preserved-vegetable base term and add the `jarring` process facet via `F28`. If the marketed pack detail matters, add `F18`/`F19` packaging facets separately. This example illustrates that process and packaging are independent decisions. (EFSA guidance p17-18)

## Relevant Policy

- [[policy-contract]] `C08` and Decision Procedure step 4 govern this page: packaging facets are optional explicit descriptors and should only be added when the packaging detail matters for the coding purpose.
- [[policy-contract]] `R-FACET-001` still applies. Do not add packaging facets that merely restate unsupported or already implicit information.

## Relevant Business Rules

- No packaging-specific `BRxx` rule governs this page by itself.
- If packaging facets are added incorrectly, the general validator checks in [[business-rules]] still apply, especially `BR29-BR31` for structure, facet-category validity, and descriptor membership.
