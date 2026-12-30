---
title: "Facet Coding Rules"
select_when: >-
  The case needs to map a descriptive detail to the correct facet family and
  decide whether it is worth adding — origin, process, physical state,
  packaging, sweetening agent, dough/mass, preparation place, qualitative,
  production method, special diet, intended use, risky ingredient
  or fortification — keeping only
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
  - "[[light-and-diet-products]]"
  - "[[production-method-facets]]"
  - "[[animal-sampling-facets]]"
last_updated: "2026-12-30"
---

# Facet Coding Rules

## General Rule

Facets refine a base term. They are not a checklist to be filled in. Add facets only when they refine the chosen base term in a way that matters for coding or reporting. If the base term already carries the detail implicitly, do not repeat it explicitly; the default logic is spelled out in [[implicit-vs-explicit-facets]]. (EFSA guidance p39-40; ChemMon 2026 p33)

In practice, only a few facets are needed. The number of possible facets is not the target; focus on descriptors that define a meaningful subgroup or retain source information that would otherwise be lost. (EFSA guidance p46-47; ANSES guidance p37-38)

Use implicit facets as evidence. They should usually not be repeated, but they can show which facet family should be used to narrow a generic or insufficient base term. (ANSES guidance p36, p39-41)

`F13` to `F16` are largely deprecated; use `F28 process` instead, following [[process-facets]]. (EFSA guidance p46-47)

## Facet Category Reference

Use this table to map an explicit descriptor candidate to the correct `Fxx` family. It is a category guide, not a descriptor catalog; exact descriptor membership should still come from the candidate or validator data. The table is the wiki's own compilation. (EFSA guidance p35-36, p46-47, p56; 2016-2018 maintenance p18; 2020 maintenance p11; 2023 maintenance p9, p16; 2025 maintenance p14; ANSES guidance p16; local validator notes)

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
| `F10` | Qualitative information | Qualitative descriptors such as light, sugar-free, lactose-free, or similar non-process attributes. Reduced-calorie products need `F10.A0CRG`; see [[light-and-diet-products]]. |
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

A descriptor belongs to a facet family and never stands in for the food itself. If a candidate is a facet descriptor, it still cannot be the base term. First choose the base term, then attach the descriptor under the correct `Fxx` family only if it adds non-implicit information. (EFSA guidance p39-40; local validator notes)

A descriptor such as `Indoor/under glass growing condition` belongs under `F21` because it describes production or growing method. In a raw commodity case such as greenhouse cherry tomatoes, the base remains the raw commodity and the greenhouse detail is an optional explicit `F21` when that detail matters. (EFSA guidance p46-47)

A few families need care about how much the source really says.

Grilling alone gives no degree of doneness. A steak explicitly described as medium inside can take `F17.A07MV` even in consumption data. Although `F17` is repeatable, MTX 17.2 scope allows one extent plus `F17.A07ND` for reported burned spots. (EFSA guidance p36, p46-47, MTX 17.2 F17)

Local `BR13` checks explicit `F03` on raw commodities for seven disintegration descriptors covering powders, pastes, mince and purée. Other physical states may be legal. See [[business-rules]] for the list. (Local validator d363f6b, checkBR13)

Numeric content facets such as `F07` fat content and `F11` alcohol content are single-cardinality. When the source gives a range, do not attach both endpoints; choose the reporting-context convention for reducing the range to one descriptor or leave the range in text if no exact FoodEx2 descriptor is defensible. (ANSES guidance p58)

When similar information is available as both a process and a qualitative product claim, prefer the descriptor that matches the source meaning. For example, a labelled low/reduced-lactose product is normally better expressed as qualitative information than as a manufacturing-process fact. (ANSES guidance p45)

## Special Diets

Vegan (`F23.A1B1Q`) and vegetarian (`F23.A1B1P`) describe special-diet information supported by the sample description. They were introduced for the EU Food Composition Database. Choose the matching target-consumer descriptor when relevant and not implicit; their existence does not justify inferring a dietary claim from incomplete ingredients. (2025 maintenance p14)

## High-Value Facets

Most codes that need facets need one of these. (EFSA guidance p35-36, p46-47; 2020 maintenance p11)

| Facet | Use |
| --- | --- |
| `F01` / `F27` / `F04` | Origin facets for raw commodities, derivatives, and composites respectively. |
| `F28` | Important treatment not already implicit in the base term. |
| `F06` | Surrounding medium for canned or packed foods. |
| `F10` | Qualitative info such as light, sugar free, lactose free. |
| `F21` | Production method such as organic, aquaculture, wild. |
| `F26` | Marks a generic term: `other` only when the origin facets cannot specify a food that is not listed, `unspecified` when the details are not known. See [[missing-terms-and-generic-fallback]]. |

## Readiness And Intended Use

The same descriptor can sit in two facets with two meanings. For consumption data, `F10.A07VP` can describe a ready-to-eat food. The same descriptor in `F24` records intended use, for example in microbiology. Avoid repeating a single fact in both. (2015 maintenance p18)

Revision 2 describes microbiology as the use context for `F24` and `F25`. Table 20 gives their technical applicability. An uncooked product such as dry pasta for children may already carry an implicit intended use of eating it cooked. Check inherited facets and collection needs before adding explicit `F24`. (EFSA guidance p36, p46-47, 2016-2018 maintenance p18 Table 8)

Wiki interpretation, not EFSA text: use explicit `F25` for a supported microbiological purpose. Raw egg in a recipe alone cannot establish that the finished food contains raw egg after cooking. (MTX 17.2 F25)

## Legislative Classes

`F33` places a food in a class defined by a piece of legislation, and one food can fall under several pieces of legislation at once. Revision 2 allows one `F33` per legislative sub-list and repeats across different sub-lists. Microbiological criteria (MC), food additives (FA), acrylamide (AC) and veterinary residues serve separate purposes. For example, microbiological criteria distinguish minced meat for raw consumption from preparations intended for cooking. Add only applicable classes. (EFSA guidance p32-36 Table 18 and Table 20, p47, ANSES guidance p37)

MTX 17.2 marks `F33` repeatable but its additives scope note describes one descriptor. Check the collection-specific requirement. (EFSA guidance p36)

Two ChemMon checks depend on this. ChemMon `CHEMON91` checks for a single VMPR class under `A1ANN`. See [[domain-specific-validation]]. (ChemMon 2026 p137) For ChemMon acrylamide monitoring, an implicit FA class cannot supply the explicit AC class required by `CHEMON12`. See [[implicit-vs-explicit-facets]]. (ChemMon 2026 p42, p91, p117)

## Worked Examples

The sample `orange nectar` is coded `A03BG`. No extra facets are needed when the base term already captures the intended level of detail. (EFSA guidance p40)

The sample `orange nectar, calcium-fortified, sugar free, organic` is coded `A03BG#F09.A0EXH$F10.A077L$F21.A07SE`. Add only the extra descriptors that are not implicit in `A03BG`. (EFSA guidance p40) This is the example as EFSA printed it; under [[light-and-diet-products]], a sugar-free nectar also takes `F10.A0CRG`.

A `cow hair sample` in VMPR is coded `A0C60#F02.A0ESP$F01.A057E`. In this special domain case, explicit `F02` and `F01` are required because the base term is intentionally generic. (ChemMon 2026 p36)

## Relevant Policy

[[policy-contract]] `C07` and `C08` are the main policy layer for this page: pick the facet family that matches the chosen food type and add only information that is not already implicit in the base term. `R-FACET-001` and `R-DESC-001` explain the main coding discipline here: remove redundant explicit detail, but keep descriptive facets such as `F10` and `F21` when they add real information.

## Relevant Business Rules

See [[business-rules]] for each of these. Under `BR12`, `F04` on raw or derivative terms is limited to minor added ingredients. Under `BR25`, single-cardinality facet families can only appear once. Under `BR21`, a returned dismissal error remains blocking; resolve hierarchy-specific reportability rather than assuming the descriptor was deleted everywhere. `BR30` and `BR31` require every explicit facet to use a valid category and a descriptor that belongs to that category.
