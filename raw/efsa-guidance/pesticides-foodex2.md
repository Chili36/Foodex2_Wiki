---
title: "FoodEx2 In Pesticide Residue Monitoring"
select_when: >-
  The case is reported under pesticide residue monitoring, where the coded food
  must map to the legislative matrix catalogue and source-commodity facets can
  be decisive for processed foods, so the ordinary base-term choice carries
  extra pesticide-specific mapping consequences, including changed commodity
  identities and hierarchy-specific reportability.
source_tier: "mixed"
sources:
  - "EFSA Supporting Publications - 2021 -  - FoodEx2 maintenance 2020.pdf"
  - "EFSA Supporting Publications - 2023 -  - FoodEx2 maintenance 2022.pdf"
  - "EFSA Supporting Publications - 2026 -  - FoodEx2 maintenance 2025.pdf"
  - "EFSA Supporting Publications - 2026 - Chemical monitoring reporting guidance  2026 data collection.pdf"
  - "EFSA Supporting Publications - 2025 -  - FoodEx2 maintenance 2024.pdf"
  - "EFSA Supporting Publications - 2019 -  - FoodEx2 maintenance 2016‐2018.pdf"
  - "business_rules.md"
related:
  - "[[chemical-monitoring-foodex2]]"
  - "[[contaminants-foodex2]]"
  - "[[base-term-selection]]"
  - "[[implicit-vs-explicit-facets]]"
  - "[[maintenance-2016-2018]]"
  - "[[maintenance-2024]]"
  - "[[maintenance-2025]]"
last_updated: "2026-12-31"
---

# FoodEx2 In Pesticide Residue Monitoring

## Use Only When Pesticide Context Is Active

This page is a conditional domain overlay. Use it when the request, reporting context, legal reference, parameter hierarchy, or candidate collection indicates pesticide residue monitoring. Typical activation signals include pesticide residues, Regulation (EC) No 396/2005, `PEST`, `pestParam`, `MATRIX`, MRL, PRIMo, EUCP, or a pesticide-domain FoodEx2 candidate set. (ChemMon 2026 p41, p150-151)

Do not apply pesticide MATRIX constraints to ordinary all-domain FoodEx2 coding, or to a contaminants case merely because the same substance could also be relevant to pesticides. (ChemMon 2026 p150-151)

## Domain Boundary

Pesticide legislation sets its limits per commodity in a legal list called MATRIX, and the FoodEx2 code is what connects a sample to that list. Pesticide monitoring still starts from the MTX reporting hierarchy and ordinary FoodEx2 base-term selection. The domain overlay affects whether the selected code maps to the pesticide legislative MATRIX catalogue. (ChemMon 2026 p32, p41)

The coder does not do that mapping. EFSA applies the FoodEx2-to-MATRIX mapping downstream. Report the correct FoodEx2 code and check EUCP flags in the confirmation dashboards. (ChemMon 2026 p41)

If the exact botanical variety or species is not a valid pesticide-domain matrix term, do not invent a FoodEx2 code. Use the most appropriate valid candidate returned for the domain and preserve additional botanical detail outside the code where the reporting workflow allows free text. (ChemMon 2026 p32, p56)

Raw, unprocessed samples are covered by the Legal Limits database. The sampling date determines which limit applies. A processed product still needs the correct FoodEx2 identity. (ChemMon 2026 p150)

## Facet Consequences

The legal limits refer to raw commodities, so a processed sample has to be traceable back to one without losing what it is.

For a single-ingredient derivative, use F27 for the representative lead crop when needed, e.g. the source of a juice. For products processed from Annex I raw commodities, use the most specific supported process. Check implicit facets first. (ChemMon 2026 p49-50)

The matrix codes in the catalogue follow the same logic. EFSA removed them from derivatives and simple composites; among processed foods only baby food kept one. The match to the raw commodity in Annexes I and II of Regulation (EC) No 396/2005 goes through `F27`. (2016-2018 maintenance p14) Some derivatives have since received a matrix code again: in 2024 brown cane sugar `A032P`, citrus and sugar beet molasses, the tallows and processed poultry fats, and several milk fats were given `P1300000`. Read the matrix code of a derivative from the current catalogue. (2024 maintenance p13 Table 1)

Wiki interpretation, not EFSA text: historical MATRIX mapping via F27 does not permit explicit F27 on a composite (BR04). Keep the correct base and supply missing characterising ingredients in F04. For instance `A03QY`, `A03TF` and `A03TG` moved from implicit F27 to F04. (2016-2018 maintenance p14, 2020 maintenance p8, 2022 maintenance p14, ChemMon 2026 p44)

For whole-grain wheat, barley, oat and rye under EUCP, `F10.A06HR` is optional. (ChemMon 2026 p45)

Use `F21.A07SE` for organic or `F21.A0C6Y` for known conventional non-organic production. Omit the production method when unknown, even though EFSA groups missing values with non-organic results. CHEMON103 warns in 2026 if both descriptors occur. Verify the planned 2027 error in that edition. (ChemMon 2026 p47-48, p141)

What part of the sample the result refers to is recorded in `F20`. For meat, distinguish including visible fat `F20.A0F4T` from excluding it `F20.A0F4V`. Use the latter for muscle after removal of trimmable fat. For stone fruit, indicate the result basis with stone `F20.A07QJ` or without stone `F20.A07QK` as recommended. (ChemMon 2026 p46, p70)

EFSA rule: copper residues (`RF-0102-001-PPP`) carry a facet for the sample preparation: citrus, potatoes, and miscellaneous fruits and cucurbits with inedible peel `F20.A07QE` (with peel), chestnuts `F20.A07QC` (with shell), stone fruits `F20.A07QJ` (with stone), sweet corn `F20.A07RE` (with cob), muscle `F20.A0F4V` (trimmable fat removed). Coffee is green beans, and other plant products are not washed, with no code. The contaminants domain uses other values; see [[contaminants-foodex2]]. (ChemMon 2026 p41)

CHEMON90_a warns in 2026 if copper preparation lacks both F20 and F28. The proposed 2027 escalation needs confirmation in that edition. (ChemMon 2026 p137)

## Baby Foods And Programme Checks

For pesticides Annual Report inclusion, baby foods under `A03PV` count as processed and require `progLegalRef` N028A, N318A or N027A. Give powder, liquid and reconstitution details when known. Collection acceptance is a separate question. (ChemMon 2026 p87)

CHEMON55 checks the reverse direction for N028A or N318A only. For N317A, CHEMON64 checks that `origCountry` and `sampMatCode` form a permitted pair. Both are errors if breached. See [[domain-specific-validation]] for the N371A conflict. (ChemMon 2026 p129, p131)

## Radish Leaves And Matrix Mapping Changes

The 2025 maintenance changed several terms that matter for the MATRIX mapping. They show why a mapping change must be read for exactly what it says.

`A1B3H Small radish leaves` was added under `A00LM Roman rocket and similar-` with `matrixCode P0251060-002`. `A00MB` was renamed from `Radish leaves` to `Large radish leaves` and moved under `A00GL Kales and similar-` in Reporting and Exposure. Use the source-supported commodity identity; an undifferentiated radish-leaf description does not establish which one fits. (2025 maintenance p11)

Small radish leaves were also added to PRIMo but marked non-reportable there. Presence in a hierarchy is not reportability, and the PRIMo flag must not be substituted for the Reporting-hierarchy flag. (2025 maintenance p12)

Six existing dry-herb terms received matrix codes, while `A01XB Bovine and pig, fresh fat tissue` lost its matrix code. That removal alone is not global deprecation or proof that the FoodEx2 term is invalid in every domain. (2025 maintenance p11-12)

| FoodEx2 term | matrixCode recorded in maintenance 2025 |
| --- | --- |
| `A016V Angelica, dry` | `P0632010-095` |
| `A017E Lavender, dry` | `P0631030-021` |
| `A017G Marjoram, dry` | `P0820040-001` |
| `A017P Tansy and related species, dry` | `P0632010-089` |
| `A017S Woodruff, dry` | `P0632010-088` |
| `A017T Wormwoods, dry` | `P0632010-001` |
| `A01XB Bovine and pig, fresh fat tissue` | Removed; no matrixCode in the report's Table 1 |

These are release-specific changes, not a substitute for current catalogue mapping or MRL lookup.

## Worked Signals

A search term naming a regulated raw commodity in Annex I normally stays in the raw commodity branch and should use the pesticide-valid FoodEx2 candidate that maps to `MATRIX`. (ChemMon 2026 p41)

Dry pulses are raw commodities. For dry soya, use `A015P` in place of deprecated `A0DCH`. See [[processing-status]]. (2016-2018 maintenance p13-14, 2024 maintenance p19)

For processed cereal, juice, oil or a composite, keep the correct identity when pesticide legislation refers to a raw commodity. Use F27 for derivative origin and F04 for characterising ingredients of composites. (ChemMon 2026 p44, p49-50)

A plant name missing from the pesticide candidate set should be coded to the nearest valid pesticide-domain generic candidate rather than to an invented species-specific code. (ChemMon 2026 p32, p56)

## Relevant Policy

[[base-term-selection]] remains the base-term authority. This page only adds the pesticide MATRIX constraint after the ordinary FoodEx2 type decision. [[contaminants-foodex2]] is a separate overlay. The two domains may produce different facet requirements for the same literal food text. [[implicit-vs-explicit-facets]] controls whether a source detail is already implicit or must be added explicitly. Use current candidate scope and mappings, and keep the pesticide overlay conditional on the reporting domain.

## Relevant Business Rules

No single `BRxx` rule establishes a pesticide matrixCode or legal limit; those are downstream mapping concerns. Under `BR20` and `BR21`, deprecation and returned dismissal errors remain blocking. Check the intended hierarchy, rather than inferring a global ban from a PRIMo flag or absent matrixCode. Under `BR30` and `BR31`, explicit facets must use the valid family and descriptor membership. See [[business-rules]].
