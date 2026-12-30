---
title: "FoodEx2 In Additives And Flavourings Monitoring"
select_when: >-
  The case is reported under food additives or flavourings monitoring, where
  the relevant legislative-class facet is required unless already implicit,
  supplement form and beverage identity can change the applicable class,
  physical-state and target-consumer facets are recommended, and certain
  substance or preparation terms must not be reported as the sample matrix.
source_tier: "mixed"
sources:
  - "EFSA Supporting Publications - 2025 - Chemical monitoring reporting guidance  2025 data collection.pdf"
  - "EFSA Supporting Publications - 2026 -  - FoodEx2 maintenance 2025.pdf"
  - "EFSA Supporting Publications - 2026 - Chemical monitoring reporting guidance  2026 data collection.pdf"
  - "EFSA Supporting Publications - 2025 -  - FoodEx2 maintenance 2024.pdf"
  - "EFSA Supporting Publications - 2024 -  - FoodEx2 maintenance 2023.pdf"
related:
  - "[[chemical-monitoring-foodex2]]"
  - "[[domain-specific-validation]]"
  - "[[facet-coding-rules]]"
  - "[[implicit-vs-explicit-facets]]"
  - "[[maintenance-2023]]"
  - "[[maintenance-2024]]"
  - "[[maintenance-2025]]"
last_updated: "2026-12-30"
---

# FoodEx2 In Additives And Flavourings Monitoring

## Use Only When Additives Or Flavourings Context Is Active

This page is a conditional domain overlay. Use it when the request, reporting context, legal reference, parameter hierarchy, or candidate collection indicates food additives or food flavourings monitoring. Typical activation signals include additives, flavourings, Regulation (EC) No 1333/2008, Part E of Annex II, `ADD`, `FLAV`, `addAnalysis`, `flavAnalysis`, or an additive/flavouring-domain FoodEx2 candidate set. (ChemMon 2026 p38-40, p150-151)

Do not add additive or flavouring legislative facets to ordinary all-domain FoodEx2 coding unless the domain is active.

## F33 Legislative Class

Additive legislation sets its limits per food category, so every sample has to be placed in one. The `F33` facet does that.

In 2026 CHEMON39 requires a specific `F33 Legislative-classes` descriptor for additives and flavourings (error). The all-foods category is excluded. Add the relevant FA class explicitly only if missing. (ChemMon 2026 p38-39, p42, p123)

Many base terms already carry their class, and repeating it is flagged. CHEMON109 warns about a redundant explicit FA class. (ChemMon 2026 p143)

Wiki interpretation, not EFSA text: p51 and part of the wording on p98 still suggest a recommendation for flavourings. Use the mandatory status in Table 8 and the active CHEMON39 error for the 2026 collection. (ChemMon 2026 p51, p98, p123)

The requirement was different the year before, which matters when reading older data. In the 2025 collection, a missing class was an error for additives (CHEMON39_a). (ChemMon 2025 p117)

In the 2025 collection, a missing class was a warning for flavourings (CHEMON39_b). (ChemMon 2025 p118)

## Catalogue Changes Affecting Class Selection

The class a base term implies can change between catalogue releases. Maintenance 2025 revised the implicit additive F33 mapping of 21 base terms. Inspect the selected candidate's current implicit facets before adding a class; an older mapping may no longer apply. (2025 maintenance p10)

The dedicated `Iced tea` base was introduced to avoid inconsistent classification and maps to `A0C1T FA-14.1.4 Flavoured drinks`. When that catalogue candidate fits the beverage, use its identity and implicit mapping; do not assume every tea-named drink belongs to the ordinary tea/infusion legislative class. (2025 maintenance p10-11)

`A0C5V FA-0. All categories of foods` was made non-reportable in F33. Four classes were added: three under `A0C13 FA-18` and one for milk-based drinks and similar products intended for young children under `A0C5T FA-01`. Ten class names were revised, including the specific-group food categories. Use current class scope, not an old display label. (2025 maintenance p16-17)

For supplements, distinguish the known physical form using `F03.A1B1N Effervescent tablets`, `F03.A1B1X Chewable tablets`, `F03.A1B1O Drops` or `F03.A1B1Y Syrup-type` when that detail is not implicit. Tablets are under `A06JH`; drops and syrup-type under `A06JL Liquid`. Additive limits can depend on form, but adding these descriptors is not a new universal requirement for every food. (2025 maintenance p10, p13)

## Additional Facets

Beyond the class, three kinds of detail matter in this domain: the physical state, the target consumer and the source.

`F03 Physical-state` should be considered for the following legislative categories and is highly recommended when not already implicit. This is a scoped recommendation, not a universal mandatory facet. (ChemMon 2026 p38-39)

| Legislative category | Scope |
| --- | --- |
| 1 | Dairy products and analogues |
| 6.3 | Breakfast cereals |
| 12.5 | Soups and broths |
| 12.6 | Sauces |
| 13 | Foods intended for specific groups under Regulation (EU) No 609/2013 |
| 14.1.2 | Fruit juices and vegetable juices |
| 14.1.3 | Fruit nectars, vegetable nectars and similar products |
| 14.1.4 | Flavoured drinks |
| 14.1.5 | Coffee/extracts, tea, herbal/fruit infusions, coffee substitutes and hot-beverage mixes |
| 17 | Food supplements, excluding supplements for infants and young children |

CHEMON86 is a warning in 2026 for the ten listed food categories. (ChemMon 2026 p135-136)

Verify the proposed 2027 CHEMON86 error for 12.5, 13, 14.1.4, 14.1.5 and 17 against that edition. (ChemMon 2026 p135-136)

CHEMON89 highly recommends `F23 Target-consumer` for category 13 (warning). This includes products for infants under 12 months. Add the known target when missing, without inferring an age. (ChemMon 2026 p39, p48, p137)

Specify the source species for fish, seafood and algae-based products. Check implicit F01 first. For composites, use F04 to characterise ingredients. Report missing detail if it cannot be coded legally. (ChemMon 2026 p43-44)

## Matrix Terms Not To Report As The Sample

The sample is the food, not the substance found in it. Report the food matrix containing the additive or flavouring. CHEMON108 warns against using `A047N`, `A047Q`, `A047R`, `A047A`, `A047P` or `A0F3T` as `sampMatCode` in 2026. (ChemMon 2026 p15, p142)

## Worked Signals

In 2026 the examples use red wine `A03MX` (implicit FA class) and plain omelette `A03YN#F33.A0C33`. The 2025 examples also included physical state. Neither category is in the 2026 CHEMON86 list. (ChemMon 2025 p39, ChemMon 2026 p38-40, p135-136)

Wiki interpretation, not EFSA text: the printed sliced soft-ripened cheese example adds F33, but MTX 17.2 already supplies `F33.A0C5F` for `A02RH`. With that mapping use `A02RH#F03.A06JA` for slices, avoiding the redundant class. (ChemMon 2026 p39, p143)

A vitamin supplement in an additives context may need physical-state and additive legislative class facets; the substance term itself is not the food matrix. (ChemMon 2026 p40, p142)

## Relevant Policy

[[facet-coding-rules]] gives the ordinary facet-selection rule; this page identifies when additives/flavourings reporting makes `F33`, `F03`, or `F23` operationally important. [[implicit-vs-explicit-facets]] controls duplication: required `F33` does not mean repeat an implicit `F33`. [[domain-specific-validation]] contains the validation checks for mandatory additive and flavouring legislative categories. [[policy-contract]] `C08` and `C10` apply: avoid redundant facets and keep additive/flavouring obligations conditional on that reporting domain.

## Relevant Business Rules

Under `BR21`, respect returned dismissal errors and the intended hierarchy's reportability. Under `BR25`, `BR30` and `BR31`, respect facet cardinality, valid category syntax and descriptor membership. See [[business-rules]].
