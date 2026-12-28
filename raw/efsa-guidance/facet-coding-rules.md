---
title: "Facet Coding Rules"
select_when: >-
  The case needs to map a descriptive detail to the correct facet family and
  decide whether it is worth adding — origin, process, physical state,
  packaging, sweetening agent, dough/mass, preparation place, qualitative,
  production method, special diet, intended use, risky ingredient,
  animal sampling or fortification — keeping only
  the few descriptors that add information the base term lacks.
source_tier: "mixed"
sources:
  - "EFSA Supporting Publications - 2020 -  - FoodEx2 maintenance 2019.pdf"
  - "EFSA Supporting Publications - 2019 -  - FoodEx2 maintenance 2016‐2018.pdf"
  - "EFSA Supporting Publications - 2021 -  - FoodEx2 maintenance 2020.pdf"
  - "EFSA Supporting Publications - 2026 -  - FoodEx2 maintenance 2025.pdf"
  - "EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf"
  - "EFSA Supporting Publications - 2026 - Chemical monitoring reporting guidance  2026 data collection.pdf"
  - "FoodEx2 codification guidance_2025_12_v3.pdf"
  - "EFSA Supporting Publications - 2016 -  - FoodEx2 annual maintenance 2015.pdf"
  - "EFSA Supporting Publications - 2022 -  - FoodEx2 maintenance 2021.pdf"
  - "EFSA Supporting Publications - 2023 -  - FoodEx2 maintenance 2022.pdf"
  - "EFSA Supporting Publications - 2024 -  - FoodEx2 maintenance 2023.pdf"
  - "EFSA Supporting Publications - 2025 -  - FoodEx2 maintenance 2024.pdf"
  - "business_rules.md"
related:
  - "[[foodex2-overview]]"
  - "[[implicit-vs-explicit-facets]]"
  - "[[process-facets]]"
  - "[[ingredient-facets]]"
  - "[[packaging-facets]]"
  - "[[maintenance-2025]]"
last_updated: "2026-12-28"
---

# Facet Coding Rules

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf p35-36, p39-40, p46-47; EFSA Supporting Publications - 2026 -  - Chemical monitoring reporting guidance  2026 data collection.pdf p33 -->
## General Rule

<!-- rule: FAC-001 core:39-40+cm2026:33 general guidance -->
- Add facets only when they refine the chosen base term in a way that matters for coding or reporting. If the base term already carries the detail implicitly, do not repeat it explicitly; the default logic is spelled out in [[implicit-vs-explicit-facets]]. (EFSA guidance p39-40; ChemMon 2026 p33)
<!-- rule: FAC-002 core:46-47+anses:37-38 general guidance -->
- In practice, only a few facets are needed. The number of possible facets is not the target; focus on descriptors that define a meaningful subgroup or retain source information that would otherwise be lost. (EFSA guidance p46-47; ANSES guidance p37-38)
<!-- rule: FAC-003 core:46-47 general guidance -->
- `F13` to `F16` are largely deprecated; use `F28 process` instead, following [[process-facets]]. (EFSA guidance p46-47)
<!-- rule: FAC-004 anses:36,39-41 general recommendation -->
- Use implicit facets as evidence. They should usually not be repeated, but they can show which facet family should be used to narrow a generic or insufficient base term. (ANSES guidance p36, p39-41)

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf p35-36, p39-40, p46-47, p56; EFSA Supporting Publications - 2019 -  - FoodEx2 maintenance 2016‐2018.pdf p18; EFSA Supporting Publications - 2026 -  - Chemical monitoring reporting guidance  2026 data collection.pdf p33-36, p54-55 -->
## Facet Category Reference

<!-- rule: FAC-005 wiki general policy -->
Use this table to map an explicit descriptor candidate to the correct `Fxx` family. It is a category guide, not a descriptor catalog; exact descriptor membership should still come from the candidate or validator data.

<!-- rule: FAC-006 wiki+core:35-36,46-47,56+m2016-2018:18+m2020:11+m2023:9,16+m2025:14+br+anses:16 general definition -->
| Facet | Meaning | Use |
| --- | --- | --- |
| `F01` | Source | Biological source where explicit source is permitted or required; do not add it merely to restate a raw base commodity. |
| `F02` | Part-nature | Part or sample-matrix nature, especially when a generic matrix needs an explicit part. |
| `F03` | Physical state | Physical form or state. On raw commodities, BR13 blocks only disintegration-family physical states such as powder, paste, and puree; non-disintegration states such as solid can be valid when otherwise legal. |
| `F04` | Ingredient | Characterising recipe ingredient for composites, or a minor later-added ingredient on otherwise raw or derivative foods. |
| `F06` | Surrounding medium | Packing or surrounding medium such as liquid, brine, oil, or sauce when it matters separately from packaging. |
| `F07` | Fat content | Fat-content expression when the reporting context or result basis needs it. |
| `F08` | Sweetening agent | Non-sugar sweetener used in a sweetened product, when known and relevant. |
| `F09` | Fortification component | Added enrichment or fortification component, such as calcium in a fortified product. |
| `F10` | Qualitative information | Qualitative descriptors such as light, sugar-free, lactose-free, or similar non-process attributes. Reduced-calorie products need `F10.A0CRG`; see Light And Diet Products below. |
| `F11` | Alcohol content | Alcohol-content expression for alcoholic beverages when the exact or labelled alcohol percentage matters. |
| `F12` | Dough/mass | Dough or mass characteristics of bakery products when not already implicit. |
| `F17` | Cooking extent | Known cooking result, including in consumption records. `F28` describes the method. |
| `F18` | Packaging format | Container or presentation format such as jar, bottle, can, box, or wrapper. |
| `F19` | Packaging material | Material of the whole primary package, including all documented layers. See [[packaging-facets]]. |
| `F20` | Part consumed or analysed | Analysed or consumed part detail when downstream classification needs it. |
| `F21` | Production method or growing condition | Production or husbandry method such as organic, wild, aquaculture, indoor, greenhouse, or under-glass growing. |
| `F22` | Preparation/production place | Where the food was prepared or produced, when relevant to the collection; respect its single cardinality. |
| `F23` | Target consumer | Intended consumer group, including infant products, animal feed target categories, and special diets such as vegan or vegetarian. |
| `F24` | Intended use | Intended use or further treatment. Single value, technically applicable to all food types. |
| `F25` | Risky ingredient | Microbiologically high-risk ingredients. Repeatable for composites when relevant. |
| `F26` | Generic-term marker | `A07XE` (`other`): the food is known but not listed, and `F01`, `F27` or `F04` cannot specify it. `A07XD` (`unspecified`): the details are not known. |
| `F27` | Source commodity | Constitutive source commodity for derivatives or same-nature raw/derivative mixtures. |
| `F28` | Process | Treatment or processing detail that is not already implicit in the selected base term. |
| `F29-F32` | Animal-domain facets | Specialist animal-domain descriptors; use only when the reporting domain activates them. |
| `F33` | Legislative class | Class under the applicable legislation. Check the specific sub-list. |
| `F34` | Host sampled | For a sampled vector, the host at the time of collection. |

<!-- rule: FAC-007 core:39-40+br general constraint -->
- If a candidate is a facet descriptor, it still cannot be the base term. First choose the base term, then attach the descriptor under the correct `Fxx` family only if it adds non-implicit information.
<!-- rule: FAC-008 wiki+core:46-47 general example -->
- A descriptor such as `Indoor/under glass growing condition` belongs under `F21` because it describes production or growing method. In a raw commodity case such as greenhouse cherry tomatoes, the base remains the raw commodity and the greenhouse detail is an optional explicit `F21` when that detail matters.
<!-- rule: FAC-009 core:36,46-47 general guidance topic=cooking-extent -->
- Grilling alone gives no degree of doneness. A steak explicitly described as medium inside can take `F17.A07MV` even in consumption data. Although `F17` is repeatable, MTX 17.2 scope allows one extent plus `F17.A07ND` for reported burned spots. (EFSA guidance p36, p46-47, MTX 17.2 F17)
<!-- rule: FAC-010 observed+br validation constraint topic=BR13 -->
- Local `BR13` checks explicit `F03` on raw commodities for seven disintegration descriptors covering powders, pastes, mince and purée. Other physical states may be legal. See [[business-rules]] for the list. (Local validator d363f6b, checkBR13)
<!-- rule: FAC-011 anses:58 general recommendation -->
- Numeric content facets such as `F07` fat content and `F11` alcohol content are single-cardinality. When the source gives a range, do not attach both endpoints; choose the reporting-context convention for reducing the range to one descriptor or leave the range in text if no exact FoodEx2 descriptor is defensible. (ANSES guidance p58)
<!-- rule: FAC-012 anses:45 general recommendation -->
- When similar information is available as both a process and a qualitative product claim, prefer the descriptor that matches the source meaning. For example, a labelled low/reduced-lactose product is normally better expressed as qualitative information than as a manufacturing-process fact. (ANSES guidance p45)

<!-- Source: EFSA Supporting Publications - 2026 -  - FoodEx2 maintenance 2025.pdf p13-15, p17 -->
## Special Diets And Animal Sampling

<!-- rule: FAC-013 m2020:7,16+m2021:7-8 sampling change -->
- Environmental dust `F02.A0C71` describes the sample part. Choose the appropriate base for the domain. `A0C60` concerns non-food animal matrices and lost its implicit `F02` in 2021. (2020 maintenance p7, p16, 2021 maintenance p7-8)
<!-- rule: FAC-014 m2023:9,16 sampling guidance topic=F34 -->
- For a sampled vector, record the host it was attached to when collected using one `F34`. For example, a tick collected on cattle can take `F34.A057E` for cattle. The vector species alone cannot identify its host. (2023 maintenance p9, p16, MTX 17.2)
<!-- rule: FAC-015 m2022:12-13,17+m2023:16 animals change topic=controlled-housing -->
- Pig Trichinella reporting replaced `A07SF` with `F21.A18YL` for controlled housing recognised by the competent authority and `F21.A18YM` for controlled housing it does not recognise. `F21.A18YP` covers a different unlisted method. Missing evidence establishes none of these. (2022 maintenance p12-13, p17, 2023 maintenance p16)
<!-- rule: FAC-016 m2020:10+m2024:18+m2025:15+m2016-2018:18 sigma constraint topic=F31 -->
- Only SIGMA uses the `F31` general age classes `A18GB`, `A18GC`, `A18GD` and `A18GE` under non-reportable `A18GA`. Keep post-mortem classes under `A18FT` separate from ages and bird-specific sampling stages. Multiple `F31` values must be consistent. (2020 maintenance p10, 2024 maintenance p18, 2025 maintenance p15, MTX 17.2 F31)
<!-- rule: FAC-017 m2025:14 general change -->
- Vegan (`F23.A1B1Q`) and vegetarian (`F23.A1B1P`) describe special-diet information supported by the sample description. They were introduced for the EU Food Composition Database. Choose the matching target-consumer descriptor when relevant and not implicit; their existence does not justify inferring a dietary claim from incomplete ingredients. (2025 maintenance p14)
<!-- rule: FAC-018 m2025:13 sampling change -->
- `F02.A1B1E Multiple organs/tissues (as part-nature)` describes a mixture of more than one organ or tissue from the same animal, introduced for avian-influenza sampling. Distinguish it from `A16XT Organ/tissue (zoonoses)` and do not infer a pool of multiple animals. The chosen base and reporting-domain rules still apply. (2025 maintenance p13)
<!-- rule: FAC-019 m2025:13 animals change -->
- `F21.A1B1W Domesticated` was introduced for One Health pathogen results from domestic animals raised in households. Use the source-supported husbandry meaning, rather than treating it as a generic synonym for all farmed animals. (2025 maintenance p13)
<!-- rule: FAC-020 m2025:15,17 animals change -->
- For pig farm-type reporting in the MRSA/SIGMA context, `A1A9M Farrow-to-finish`, `A1A9N Weaner-to-finish` and `A1A9P Finisher` belong in `F29 Purpose-of-raising`. They became non-reportable in `F21 Production-method` while remaining reportable in F29. Check membership in the intended facet; this is not global deprecation. See [[maintenance-2025]] and [[business-rules]]. (2025 maintenance p15, p17)

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf p35-36, p46-47 -->
## High-Value Facets

<!-- rule: FAC-021 wiki+core:35-36,46-47+m2020:11 general definition -->
| Facet | Use |
| --- | --- |
| `F01` / `F27` / `F04` | Origin facets for raw commodities, derivatives, and composites respectively. |
| `F28` | Important treatment not already implicit in the base term. |
| `F06` | Surrounding medium for canned or packed foods. |
| `F10` | Qualitative info such as light, sugar free, lactose free. |
| `F21` | Production method such as organic, aquaculture, wild. |
| `F26` | Marks a generic term: `other` only when the origin facets cannot specify a food that is not listed, `unspecified` when the details are not known. See [[base-term-selection]]. |

## Readiness And Intended Use

<!-- rule: FAC-022 m2015:18 consumption change topic=ready-to-eat -->
- For consumption data, `F10.A07VP` can describe a ready-to-eat food. The same descriptor in `F24` records intended use, for example in microbiology. Avoid repeating a single fact in both. (2015 maintenance p18)
<!-- rule: FAC-023 core:36,46-47+m2016-2018:18 general guidance topic=intended-use -->
- Revision 2 describes microbiology as the use context for `F24` and `F25`. Table 20 gives their technical applicability. An uncooked product such as dry pasta for children may already carry an implicit intended use of eating it cooked. Check inherited facets and collection needs before adding explicit `F24`. (EFSA guidance p36, p46-47, 2016-2018 maintenance p18 Table 8)
<!-- rule: FAC-024 wiki+core:36,46-47 microbiology interpretation depends=FAC-023 -->
- Wiki interpretation, not EFSA text: use explicit `F25` for a supported microbiological purpose. Raw egg in a recipe alone cannot establish that the finished food contains raw egg after cooking. (MTX 17.2 F25)

## Legislative Classes

<!-- rule: FAC-025 core:32-36,47+anses:37 general guidance topic=F33 -->
- Revision 2 allows one `F33` per legislative sub-list and repeats across different sub-lists. Microbiological criteria (MC), food additives (FA), acrylamide (AC) and veterinary residues serve separate purposes. For example, microbiological criteria distinguish minced meat for raw consumption from preparations intended for cooking. Add only applicable classes. (EFSA guidance p32-36 Table 18 and Table 20, p47, ANSES guidance p37)
<!-- rule: FAC-041 wiki+core:36 general observation topic=F33 -->
- MTX 17.2 marks `F33` repeatable but its additives scope note describes one descriptor. Check the collection-specific requirement.
<!-- rule: FAC-026 cm2026:137 vmpr check severity=warning topic=F33 -->
- ChemMon `CHEMON91` checks for a single VMPR class under `A1ANN`. See [[domain-specific-validation]]. (ChemMon 2026 p137)
<!-- rule: FAC-042 cm2026:42,91,117 contaminants requirement severity=error topic=F33 depends=IMP-011 -->
- For ChemMon acrylamide monitoring, an implicit FA class cannot supply the explicit AC class required by `CHEMON12`. See [[implicit-vs-explicit-facets]]. (ChemMon 2026 p42, p91, p117)

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf p51-52; EFSA Supporting Publications - 2019 -  - FoodEx2 maintenance 2016-2018.pdf p18; MTX 17.2 implicit facets -->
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

<!-- Source: EFSA Supporting Publications - 2020 -  - FoodEx2 maintenance 2019.pdf p14-16; ChemMon 2026 p54; MTX 17.2 A07RY -->
## Wild, Conventional And Extensive Production

<!-- rule: FAC-034 m2019:14+cm2026:54 general change topic=wild -->
- EFSA rule: for game meat, add `F21.A07RY` (wild, gathered or hunted) explicitly when the animal was wild or hunted, and do not add it when the animal was farmed or raised. It is no longer implicit in `A01TF` Wild goose fresh meat, because meat of game geese that were not wild is coded there too. (2019 maintenance p14; ChemMon 2026 p54)
<!-- rule: FAC-035 wiki general observation topic=wild -->
- `F21.A07RY` also covers plants: its scope note says that the animal or plant grew in wild conditions and was gathered or collected. Use it for berries or mushrooms gathered in the wild. (MTX 17.2 A07RY)
<!-- rule: FAC-036 wiki+m2019:14 general interpretation topic=wild depends=FAC-034 -->
- Wiki interpretation, not EFSA text: a game species name alone, such as deer or pheasant, does not show that the animal was wild. Look for wording such as `wild`, `hunted` or `shot`.
<!-- rule: FAC-037 m2019:15-16 general change -->
- EFSA rule: `conventional` has two meanings with separate descriptors. `F21.A0C6Y` means non-organic production. `F21.A18FG` means extensive, non-intensive production. (2019 maintenance p15-16)

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf p40, p47-48; EFSA Supporting Publications - 2026 -  - Chemical monitoring reporting guidance  2026 data collection.pdf p33-36 -->
## Worked Examples

<!-- rule: FAC-038 core:40 general example -->
- Before: `orange nectar`. After: `A03BG`. No extra facets are needed when the base term already captures the intended level of detail. (EFSA guidance p40)
<!-- rule: FAC-039 core:40,51 general example status=historical topic=light -->
- Before: `orange nectar, calcium-fortified, sugar free, organic`. After: `A03BG#F09.A0EXH$F10.A077L$F21.A07SE`. Add only the extra descriptors that are not implicit in `A03BG`. (EFSA guidance p40) This is the example as EFSA printed it; under Light And Diet Products above, a sugar-free nectar also takes `F10.A0CRG`.
<!-- rule: FAC-040 cm2026:36 vmpr example -->
- Before: `cow hair sample` in VMPR. After: `A0C60#F02.A0ESP$F01.A057E`. In this special domain case, explicit `F02` and `F01` are required because the base term is intentionally generic. (ChemMon 2026 p36)

## Relevant Policy

- [[policy-contract]] `C07` and `C08` are the main policy layer for this page: pick the facet family that matches the chosen food type and add only information that is not already implicit in the base term.
- [[policy-contract]] `R-FACET-001` and `R-DESC-001` explain the main coding discipline here: remove redundant explicit detail, but keep descriptive facets such as `F10` and `F21` when they add real information.

## Relevant Business Rules

- `BR12`: `F04` on raw or derivative terms is limited to minor added ingredients. See [[business-rules]].
- `BR25`: single-cardinality facet families can only appear once. See [[business-rules]].
- `BR21`: a returned dismissal error remains blocking; resolve hierarchy-specific reportability rather than assuming the descriptor was deleted everywhere. See [[business-rules]].
- `BR30` and `BR31`: every explicit facet must use a valid category and a descriptor that belongs to that category. See [[business-rules]].
