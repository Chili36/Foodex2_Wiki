---
title: "FoodEx2 In VMPR Monitoring"
select_when: >-
  The case is reported under veterinary medicinal product residue monitoring,
  where source and part-nature facets become mandatory, non-food biological
  matrices use a generic animal-matrix base, wild samples need an explicit
  production method, and feed, water, and processed products follow special
  facet rules, including sheep/goat-feed refinement and edible casings.
sources:
  - "EFSA Supporting Publications - 2026 -  - Chemical monitoring reporting guidance  2026 data collection.pdf"
  - "EFSA Supporting Publications - 2025 -  - Chemical monitoring reporting guidance  2025 data collection.pdf"
  - "EFSA Supporting Publications - 2025 -  - FoodEx2 maintenance 2024.pdf"
  - "EFSA Supporting Publications - 2022 -  - FoodEx2 maintenance 2021.pdf"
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

- This page is a conditional domain overlay. Use it when the request, reporting context, legal reference, parameter hierarchy, or candidate collection indicates veterinary medicinal product residue monitoring.
- Typical activation signals include VMPR, VETDRUG, veterinary drug residues, Regulation (EU) No 37/2010, `vmprParam`, `vmprCls`, VetDrugRes, Plan 3, or a VMPR-domain FoodEx2 candidate set.
- Do not apply VMPR facet requirements to ordinary all-domain FoodEx2 coding unless the domain is active.

## Core VMPR Requirements

- EFSA rule: `F01 Source` and `F02 Part-nature` must be present, implicit or explicit. Most base terms already carry both as implicit facets, and then the requirement is met: pig kidney is just `A01YM`, with `F01` pig and `F02` kidney implicit. Write out only a facet the base term does not carry, or a more specific one that the sample states. Feed, water and processed composite food have their own rules. (ChemMon 2026 p33, p52)
- EFSA rule: derivatives and processed products such as dried egg and milk powder do not carry `F01`, so add it: dried cattle milk is `A02PJ#F01.A057E`. (ChemMon 2026 p33)
- Wild animal VMPR samples require `F21.A07RY` (`Wild, gathered or hunted`).
- Non-food animal matrices use `A0C60 Non-food animal-related matrices` with explicit `F01 Source` and `F02 Part-nature`.

## Non-Food Biological Sample Boundary

- In active VMPR reporting, if the sampled matrix is a non-food biological sample, use `A0C60 Non-food animal-related matrices` with explicit `F01 Source` and `F02 Part-nature`, even when a more food-like animal-product term exists. ChemMon gives urine, retina, hair, and blood serum as non-food VMPR examples using this pattern. (ChemMon 2025 p36; ChemMon 2026 p36)
- Whole blood is a structural grey area. The FoodEx2 catalogue also contains food-chain blood terms, while maintenance 2021 added blood-related `F02` descriptors for ASF/WGS biological sample description. In active VMPR biological-sample rows, use the non-food biological-sample convention: code blood, blood serum, and plasma as `A0C60` plus the catalogue-confirmed `F02` part-nature and explicit `F01` animal source, unless the source text explicitly says the row is an edible blood product, blood ingredient, slaughterhouse food-chain commodity, or ordinary all-domain food matrix outside VMPR. (FoodEx2 maintenance 2021 p2, p10; ChemMon 2025 p36; ChemMon 2026 p36)
- `A0C60` is an intentional VMPR non-food exception to the ordinary preference for the most specific food base term. The specificity comes from the explicit facets: `F01` identifies the animal source and `F02` identifies the biological matrix.
- The ChemMon examples do not enumerate every species/blood wording. Treat bare `blood`, `serum`, or `plasma` in an active VMPR biological-sample row as non-food sampling language, not as evidence for an edible-blood food base term. Use the normal FoodEx2 base-term workflow when food-chain use is explicit, when a source flag such as `is_food=true` identifies the row as food, or when VMPR biological-sample context is absent.

<!-- Source: ChemMon 2026 p33-36; MTX 17.2 catalogue verification in reports/source-coverage/2026-09-30-catalogue-check.json -->
## Feed And Water

- VMPR feed and water cases are exceptions to the ordinary animal-product pattern.
- Feed should use terms from the feed section and must contain implicit or explicit `F23 Target-consumer` for the relevant animal category where VMPR mapping needs it.
- Generic `F23.A07TV Animal feed` can classify to `Other`; a species-specific `F23` can map to a specific VMPR category.
- A feed term with implicit `F23.A07VF Sheep and goat feed` needs an explicit child descriptor: `A18ET` lambs reared for reproduction or meat production, `A18EV` dairy/reproductive sheep, `A18EX` kids reared for reproduction or meat production, or `A18EY` dairy/reproductive goats, according to the known target. The broader implicit sheep/goat facet alone is insufficient for this specific VMPR case. Do not guess the species or production purpose. (ChemMon 2026 p36; child labels and `targcon` membership checked in local MTX 17.2)
- Source correction: ChemMon p36 prints `A18EX` for both goat labels. The catalogue distinguishes kid feed (`A18EX`) from dairy/reproductive goat feed (`A18EY`); use the catalogue-confirmed code.
- Conflicting target-consumer facets can force classification to `Other`.
- Water intended for farmed animals should use the relevant non-food environmental matrix with `F23 Target-consumer`.

<!-- Source: ChemMon 2026 p36-37; MTX 17.2 catalogue verification in reports/source-coverage/2026-09-30-catalogue-check.json -->
## Edible Casings

- In VMPR reporting, use `A0F1J Edible casings` for edible casings. When including the source commodity, insert the appropriate `F27` explicitly; the generic casing base does not supply that source commodity. Keep this food matrix separate from the non-food `A0C60` convention. (ChemMon 2026 p36)
- Source example: casings from adult sheep are `A0F1J#F01.A0CDD$F27.A01ZQ`, where `A0CDD` is sheep over one year and `A01ZQ` is sheep edible offal, non-muscle, other than liver and kidney. These term identities and source/source-commodity memberships were checked in local MTX 17.2. Apply the example only when the sample supports those details and still run the validator. (ChemMon 2026 p37)

## Processed Products And F33

- VMPR Plan 3 processed products use `F33 Legislative-classes` under the VMPR legislative parent, with only one `F33`.
- The `F33` facet maps the product to the main VMPR legislative commodity. This is a reporting-domain overlay and must still respect FoodEx2 code syntax and single-cardinality rules.
- Maintenance 2024 reorganised VMPR-related reporting around the VetDrugRes hierarchy and added dedicated processed-product legislative classes. Use current VMPR candidate sets rather than old assumptions.

## Worked Signals

- Cow hair in VMPR: `A0C60#F02.A0ESP$F01.A057E`, because non-food animal matrices require explicit part and source.
- Sheep blood serum in VMPR: `A0C60#F01.A0CDE$F02.A0CEY`, because ChemMon treats blood serum as a non-food animal-related matrix with explicit animal source and part-nature.
- Blood, serum, or plasma biological sample in VMPR: keep `A0C60` as the base; attach `F02.A06AL` for blood, `F02.A0CEY` for blood serum, or `F02.A0CEX` for plasma, plus the catalogue-confirmed `F01` source animal.
- For VMPR non-food biological sample rows, keep `A0C60` as the base and attach the catalogue-confirmed `F02` descriptor for the sampled matrix plus the relevant explicit `F01` animal source.
- Feed for pigs: use a feed base term with pig target-consumer, for example `A0BBB#F23.A07VC` when that base term is the correct feed candidate.
- Hunted deer, fresh meat, in VMPR: `A01SA#F21.A07RY`. `F01` deer and `F02` meat are implicit and are not written out. (ChemMon 2026 p53)

## Relevant Policy

- [[term-type-facet-constraints]] still controls facet legality by term type.
- [[implicit-vs-explicit-facets]] explains when an explicit facet adds information. In VMPR an explicit facet replaces the implicit one in EFSA's classification, so repetition is not neutral.
- [[domain-specific-validation]] contains the validation checks that enforce VMPR mandatory facets.
