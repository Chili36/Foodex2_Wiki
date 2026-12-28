---
title: "FoodEx2 In VMPR Monitoring"
select_when: >-
  The case is reported under veterinary medicinal product residue monitoring,
  where implicit source and part may suffice, non-food biological matrices
  need explicit source and part, wild samples need an explicit
  production method, and feed, water, and processed products follow special
  facet rules, including sheep/goat-feed refinement and edible casings.
source_tier: "mixed"
sources:
  - "EFSA Supporting Publications - 2026 - Chemical monitoring reporting guidance  2026 data collection.pdf"
  - "EFSA Supporting Publications - 2025 - Chemical monitoring reporting guidance  2025 data collection.pdf"
  - "EFSA Supporting Publications - 2025 -  - FoodEx2 maintenance 2024.pdf"
  - "EFSA Supporting Publications - 2022 -  - FoodEx2 maintenance 2021.pdf"
  - "business_rules.md"
related:
  - "[[chemical-monitoring-foodex2]]"
  - "[[domain-specific-validation]]"
  - "[[term-type-facet-constraints]]"
  - "[[implicit-vs-explicit-facets]]"
  - "[[maintenance-2024]]"
last_updated: "2026-12-28"
---

# FoodEx2 In VMPR Monitoring

<!-- Source: ChemMon 2026 VMPR-specific FoodEx2 sections; ChemMon 2025 VMPR-specific FoodEx2 sections; FoodEx2 maintenance 2024 VetDrugRes updates -->
## Use Only When VMPR Context Is Active

<!-- rule: VM-001 wiki+cm2026:33-38 vmpr policy -->
- This page is a conditional domain overlay. Use it when the request, reporting context, legal reference, parameter hierarchy, or candidate collection indicates veterinary medicinal product residue monitoring.
<!-- rule: VM-002 wiki+cm2026:33-38,150-151 vmpr policy -->
- Typical activation signals include VMPR, VETDRUG, veterinary drug residues, Regulation (EU) No 37/2010, `vmprParam`, `vmprCls`, VetDrugRes, Plan 3, or a VMPR-domain FoodEx2 candidate set.
<!-- rule: VM-003 wiki vmpr policy -->
- Do not apply VMPR facet requirements to ordinary all-domain FoodEx2 coding unless the domain is active.

## Core VMPR Requirements

<!-- rule: VM-004 cm2026:33,52 vmpr requirement topic=origin -->
- EFSA rule: `F01 Source` and `F02 Part-nature` must be present, implicit or explicit. Most base terms already carry both as implicit facets, and then the requirement is met: pig kidney is just `A01YM`, with `F01` pig and `F02` kidney implicit. Write out only a facet the base term does not carry, or a more specific one that the sample states. Feed, water and processed composite food have their own rules. (ChemMon 2026 p33, p52)
<!-- rule: VM-005 cm2026:33 vmpr requirement topic=origin -->
- EFSA rule: for derivatives and processed products missing an implicit `F01`, add the source. Examples include dried hen egg `A031X#F01.A057Z` and cattle milk powder `A02PJ#F01.A057E`. Processed composites have separate instructions. (ChemMon 2026 p33)
<!-- rule: VM-006 wiki+cm2026:33,37-38+br vmpr interpretation topic=origin depends=VM-004,VM-005,VM-023 -->
- Wiki interpretation, not EFSA text: check the term type and inherited facets before applying this instruction. On a derivative, explicit `F01` needs exactly one valid `F27` (implicit or explicit, BR06/BR07). On a composite, never add explicit `F01` or `F27` (BR03/BR04). Flag a conflict rather than inventing a source commodity. See the Plan 3 examples below and [[business-rules]].
<!-- rule: VM-007 cm2026:33 vmpr requirement topic=wild -->
- Wild animal VMPR samples require explicit `F21.A07RY` (wild, gathered or hunted). Wild game is included in national reports, but in the EU Annual Report only for the third-country control plan. (ChemMon 2026 p33)
<!-- rule: VM-008 cm2026:138 vmpr requirement severity=error topic=matrix -->
- CHEMON92 requires both sampled and analysed base terms in VetDrugRes (error). (ChemMon 2026 p138)
<!-- rule: VM-009 cm2026:133 vmpr requirement severity=error topic=origin -->
- CHEMON76 requires consistent `sampMatCode` F01 for samples with the same `sampEventId` (error). See [[domain-specific-validation]]. (ChemMon 2026 p133)

## Non-Food Biological Sample Boundary

<!-- rule: VM-010 cm2026:36,52 vmpr requirement topic=specimens -->
- For non-food animal matrices such as hair, retina, urine and blood serum, use `A0C60 Non-food animal-related matrices` with explicit `F01 Source` and `F02 Part-nature`. For example, cow hair is `A0C60#F02.A0ESP$F01.A057E`. (ChemMon 2026 p36, p52)
<!-- rule: VM-011 m2021:7-8 vmpr change topic=specimens depends=MA2021-004 -->
- The 2021 maintenance report removed implicit F02 from `A0C60`. Its ASF discussion and SIGMA Table 3 add anticoagulated blood `A18LV` and clotted blood `A18LX` as part descriptors. These additions do not set a VMPR default. (2021 maintenance p7-8)
<!-- rule: VM-012 wiki+cm2026:36,52+m2021:7-8 vmpr interpretation topic=specimens depends=VM-010,VM-011 -->
- Wiki interpretation, not EFSA text: extend the serum example to whole blood and plasma when the row identifies a VMPR biological specimen. For edible blood products, food-chain ingredients or a food flag such as `is_food=true`, use the food workflow. Bare “blood” without that context leaves the intended use uncertain.

<!-- Source: ChemMon 2026 p33-36; MTX 17.2 catalogue verification in reports/source-coverage/2026-09-30-catalogue-check.json -->
## Feed And Water

<!-- rule: VM-013 cm2026:33-36,133 vmpr requirement severity=warning topic=feed -->
- Feed and water are exceptions to the ordinary animal-product pattern. Choose a feed base from Reporting. Check implicit and explicit `F23 Target-consumer` for the intended species. CHEMON73 warns about a missing target. (ChemMon 2026 p33-36, p133)
<!-- rule: VM-014 cm2026:33-35 vmpr guidance topic=feed depends=VM-013 -->
- For generic `F23.A07TV Animal feed`, add the supported child under `A07TX` when the target is known. When unknown or genuinely multi-species, keep a suitable generic feed base with implicit `A07TV`. It maps to Other. Conflicting species can exclude a result from VMPR reports. (ChemMon 2026 p33-35)
<!-- rule: VM-015 m2024:17 vmpr change topic=feed depends=MA2024-008 -->
- `F23.A1A8B` is feed intended for reptiles and `F23.A1A8C` for insects. Target is distinct from ingredient origin. For sample parts, distinguish `F02.A1A8D` kidney fat from kidney. (2024 maintenance p17)
<!-- rule: VM-016 cm2026:36 vmpr requirement topic=feed -->
- A feed term with implicit `F23.A07VF Sheep and goat feed` needs an explicit child descriptor: `A18ET` lambs reared for reproduction or meat production, `A18EV` dairy/reproductive sheep, `A18EX` kids reared for reproduction or meat production, or `A18EY` dairy/reproductive goats, according to the known target. The broader implicit sheep/goat facet alone is insufficient for this specific VMPR case. Do not guess the species or production purpose. (ChemMon 2026 p36; child labels and `targcon` membership checked in local MTX 17.2)
<!-- rule: VM-017 wiki+cm2026:36 vmpr conflict topic=feed depends=VM-016 -->
- Source correction: ChemMon p36 prints `A18EX` for both goat labels. The catalogue distinguishes kid feed (`A18EX`) from dairy/reproductive goat feed (`A18EY`); use the catalogue-confirmed code.
<!-- rule: VM-018 cm2026:36 vmpr requirement topic=water -->
- For water given to farmed animals choose a non-food Environment base and add explicit F23, e.g. `A0F7N#F23.A07TY` for a cattle watering place. (ChemMon 2026 p36)

## Insects And Reptiles

<!-- rule: VM-019 cm2026:36-37 vmpr guidance topic=insects-reptiles -->
- The 2026 VMPR list covers *Tenebrio molitor*, *Locusta migratoria*, *Acheta domesticus* and *Alphitobius diaperinus*, including frozen/whole, dried or powdered forms. EFSA gives `A16XE#F01.A16VP$F28.A07LA` for powdered migratory locust and `A02LC` for snake meat with implicit source and part. Use the applicable collection's list. (ChemMon 2026 p36-37)

<!-- Source: ChemMon 2026 p36-37; MTX 17.2 catalogue verification in reports/source-coverage/2026-09-30-catalogue-check.json -->
## Edible Casings

<!-- rule: VM-020 cm2026:36 vmpr requirement topic=casings -->
- In VMPR reporting, use `A0F1J Edible casings` for edible casings. When including the source commodity, insert the appropriate `F27` explicitly; the generic casing base does not supply that source commodity. Keep this food matrix separate from the non-food `A0C60` convention. (ChemMon 2026 p36)
<!-- rule: VM-021 cm2026:37 vmpr example topic=casings depends=VM-020 -->
- Source example: casings from adult sheep are `A0F1J#F01.A0CDD$F27.A01ZQ`, where `A0CDD` is sheep over one year and `A01ZQ` is sheep edible offal, non-muscle, other than liver and kidney. These term identities and source/source-commodity memberships were checked in local MTX 17.2. Apply the example only when the sample supports those details and still run the validator. (ChemMon 2026 p37)

## Processed Products And F33

<!-- rule: VM-022 cm2026:37-38,137+m2024:18-19 vmpr requirement severity=warning topic=plan-3 depends=MA2024-007 -->
- For processed products under the third-country import plan (Plan 3), choose one VMPR `F33` class under `A1ANN` for the main legislative commodity, including for mixed products. CHEMON91 is a warning about this sublist. For pigs the VR class is `A1ANS`. An implicit food additive (FA) class cannot supply the VR class. (ChemMon 2026 p37-38, p137, 2024 maintenance p18-19)
<!-- rule: VM-023 cm2026:33,37-38 vmpr conflict topic=plan-3 depends=VM-005,VM-022 -->
- The Plan 3 examples omit explicit F01 even for dried egg. The source also requires term-type restrictions to be respected. The examples alone do not resolve every case covered by p33. (ChemMon 2026 p33, p37-38)
<!-- rule: VM-024 wiki+cm2026:33,37-38+br vmpr interpretation topic=plan-3 depends=VM-006,VM-023 -->
- Wiki interpretation, not EFSA text: keep the p33 source requirement wherever legal. Flag cases where it conflicts with structural rules. The local validator checks structure, not submission acceptance.

### Published Plan 3 examples and their limits

<!-- rule: VM-025 cm2026:38 vmpr example topic=plan-3 -->
- EFSA gives dried hen egg `A031X#F33.A1ANZ`. (ChemMon 2026 p38)
<!-- rule: VM-026 wiki+cm2026:33,38+br+observed vmpr interpretation topic=plan-3 depends=VM-024,VM-025 -->
- Wiki interpretation, not EFSA text: one implicit F27 permits `A031X#F01.A057Z$F33.A1ANZ`, satisfying both instructions.
<!-- rule: VM-027 cm2026:37 vmpr example topic=plan-3 -->
- EFSA gives whey protein `A02PS#F33.A1ANY`. (ChemMon 2026 p37)
<!-- rule: VM-028 wiki+cm2026:33,37+br+observed vmpr interpretation topic=plan-3 depends=VM-024,VM-027 -->
- Wiki interpretation, not EFSA text: `A02PS` lacks implicit F27 in MTX 17.2. Adding cattle F01 alone fails BR06. Do not invent F27.
<!-- rule: VM-029 cm2026:37 vmpr example topic=plan-3 -->
- EFSA gives cow and sheep extra hard cheese `A02ZH#F27.A02LV$F27.A02MC$F33.A1ANY`. (ChemMon 2026 p37)
<!-- rule: VM-030 wiki+cm2026:33,37+br+observed vmpr interpretation topic=plan-3 depends=VM-024,VM-029 -->
- Wiki interpretation, not EFSA text: the two F27 sources of this mixed cheese preclude explicit F01 under BR07.
<!-- rule: VM-031 cm2026:38 vmpr example topic=plan-3 -->
- EFSA gives pork spreadable cooked sausage `A025K#F04.A01RG$F04.A01VA$F04.A01XJ$F33.A1ANS`. (ChemMon 2026 p38)
<!-- rule: VM-032 wiki+cm2026:33,38+br vmpr interpretation topic=plan-3 depends=VM-024,VM-031 -->
- Wiki interpretation, not EFSA text: this composite takes F04 for characterising ingredients, with no explicit F01 or F27.

## Worked Signals

<!-- rule: VM-033 cm2026:36 vmpr example topic=specimens -->
- Cow hair in VMPR: `A0C60#F02.A0ESP$F01.A057E`, because non-food animal matrices require explicit part and source.
<!-- rule: VM-034 cm2026:52 vmpr example topic=specimens -->
- Serum from sheep for meat production in VMPR is `A0C60#F01.A0CDE$F02.A0CEY`. (ChemMon 2026 p52)
<!-- rule: VM-035 wiki+cm2026:36,52+m2021:7-8 vmpr interpretation topic=specimens depends=VM-012 -->
- Wiki interpretation, not EFSA text: in VMPR non-food specimens use `A0C60` with the known `F01` animal and `F02.A06AL` for blood, `F02.A0CEY` for blood serum or `F02.A0CEX` for plasma. (MTX 17.2)
<!-- rule: VM-036 cm2026:34-35 vmpr example topic=feed -->
- Feed for pigs: use a feed base term with pig target-consumer, for example `A0BBB#F23.A07VC` when that base term is the correct feed candidate.
<!-- rule: VM-037 cm2026:53 vmpr example topic=wild -->
- Hunted deer, fresh meat, in VMPR: `A01SA#F21.A07RY`. `F01` deer and `F02` meat are implicit and are not written out. (ChemMon 2026 p53)

## Relevant Policy

- [[term-type-facet-constraints]] still controls facet legality by term type.
- [[implicit-vs-explicit-facets]] explains when an explicit facet adds information. In VMPR an explicit facet replaces the implicit one in EFSA's classification, so repetition is not neutral.
- [[domain-specific-validation]] contains the validation checks that enforce VMPR mandatory facets.
