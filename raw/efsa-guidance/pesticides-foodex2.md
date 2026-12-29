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
last_updated: "2026-12-28"
---

# FoodEx2 In Pesticide Residue Monitoring

<!-- Source: ChemMon 2026 FoodEx2 mapping section; ChemMon 2026 Legal Limits database section; FoodEx2 maintenance 2016-2018 pesticide matrix-code updates; FoodEx2 maintenance 2024 pesticide matrix-code updates -->
## Use Only When Pesticide Context Is Active

<!-- rule: PEST-001 wiki+cm2026:41,150-151 pesticides policy -->
- This page is a conditional domain overlay. Use it when the request, reporting context, legal reference, parameter hierarchy, or candidate collection indicates pesticide residue monitoring.
<!-- rule: PEST-002 wiki+cm2026:41,150-151 pesticides policy -->
- Typical activation signals include pesticide residues, Regulation (EC) No 396/2005, `PEST`, `pestParam`, `MATRIX`, MRL, PRIMo, EUCP, or a pesticide-domain FoodEx2 candidate set.
<!-- rule: PEST-003 wiki+cm2026:150-151 pesticides policy -->
- Do not apply pesticide MATRIX constraints to ordinary all-domain FoodEx2 coding, or to a contaminants case merely because the same substance could also be relevant to pesticides.

## Domain Boundary

<!-- rule: PEST-004 cm2026:32,41 pesticides guidance topic=matrix -->
- Pesticide monitoring still starts from the MTX reporting hierarchy and ordinary FoodEx2 base-term selection. The domain overlay affects whether the selected code maps to the pesticide legislative MATRIX catalogue.
<!-- rule: PEST-005 cm2026:41 pesticides mapping topic=matrix -->
- EFSA applies the FoodEx2-to-MATRIX mapping downstream. Report the correct FoodEx2 code and check EUCP flags in the confirmation dashboards. (ChemMon 2026 p41)
<!-- rule: PEST-006 wiki+cm2026:32,56 pesticides policy -->
- If the exact botanical variety or species is not a valid pesticide-domain matrix term, do not invent a FoodEx2 code. Use the most appropriate valid candidate returned for the domain and preserve additional botanical detail outside the code where the reporting workflow allows free text.
<!-- rule: PEST-007 cm2026:150 pesticides guidance -->
- Raw, unprocessed samples are covered by the Legal Limits database. The sampling date determines which limit applies. A processed product still needs the correct FoodEx2 identity. (ChemMon 2026 p150)

## Facet Consequences

<!-- rule: PEST-008 cm2026:49-50 pesticides requirement topic=processing -->
- For a single-ingredient derivative, use F27 for the representative lead crop when needed, e.g. the source of a juice. For products processed from Annex I raw commodities, use the most specific supported process. Check implicit facets first. (ChemMon 2026 p49-50)
<!-- rule: PEST-009 wiki+m2016-2018:14+m2020:8+m2022:14+cm2026:44+br pesticides interpretation topic=origin depends=MA2020-010,MA2022-009 -->
- Wiki interpretation, not EFSA text: historical MATRIX mapping via F27 does not permit explicit F27 on a composite (BR04). Keep the correct base and supply missing characterising ingredients in F04. For instance `A03QY`, `A03TF` and `A03TG` moved from implicit F27 to F04. (2016-2018 maintenance p14, 2020 maintenance p8, 2022 maintenance p14, ChemMon 2026 p44)
<!-- rule: PEST-010 cm2026:45 pesticides guidance topic=whole-grain -->
- For whole-grain wheat, barley, oat and rye under EUCP, `F10.A06HR` is optional. (ChemMon 2026 p45)
<!-- rule: PEST-011 cm2026:47-48,141 pesticides check severity=warning review=2027 topic=production-method depends=CM-017 -->
- Use `F21.A07SE` for organic or `F21.A0C6Y` for known conventional non-organic production. Omit the production method when unknown, even though EFSA groups missing values with non-organic results. CHEMON103 warns in 2026 if both descriptors occur. Verify the planned 2027 error in that edition. (ChemMon 2026 p47-48, p141)
<!-- rule: PEST-012 cm2026:46,70 pesticides recommendation topic=part-analysed -->
- For meat, distinguish including visible fat `F20.A0F4T` from excluding it `F20.A0F4V`. Use the latter for muscle after removal of trimmable fat. For stone fruit, indicate the result basis with stone `F20.A07QJ` or without stone `F20.A07QK` as recommended. (ChemMon 2026 p46, p70)
<!-- rule: PEST-013 cm2026:41 pesticides guidance topic=copper depends=OCC-026 -->
- EFSA rule: copper residues (`RF-0102-001-PPP`) carry a facet for the sample preparation: citrus, potatoes, and miscellaneous fruits and cucurbits with inedible peel `F20.A07QE` (with peel), chestnuts `F20.A07QC` (with shell), stone fruits `F20.A07QJ` (with stone), sweet corn `F20.A07RE` (with cob), muscle `F20.A0F4V` (trimmable fat removed). Coffee is green beans, and other plant products are not washed, with no code. The contaminants domain uses other values; see [[contaminants-foodex2]]. (ChemMon 2026 p41)

<!-- rule: PEST-014 cm2026:137 pesticides check severity=warning review=2027 topic=copper depends=OCC-022 -->
- CHEMON90_a warns in 2026 if copper preparation lacks both F20 and F28. The proposed 2027 escalation needs confirmation in that edition. (ChemMon 2026 p137)

## Baby Foods And Programme Checks

<!-- rule: PEST-015 cm2026:87 pesticides requirement topic=baby-food -->
- For pesticides Annual Report inclusion, baby foods under `A03PV` count as processed and require `progLegalRef` N028A, N318A or N027A. Give powder, liquid and reconstitution details when known. Collection acceptance is a separate question. (ChemMon 2026 p87)
<!-- rule: PEST-016 cm2026:129,131 pesticides check severity=error depends=DOM-006,DOM-008 -->
- CHEMON55 checks the reverse direction for N028A or N318A only. For N317A, CHEMON64 checks that `origCountry` and `sampMatCode` form a permitted pair. Both are errors if breached. See [[domain-specific-validation]] for the N371A conflict. (ChemMon 2026 p129, p131)

<!-- Source: EFSA Supporting Publications - 2026 -  - FoodEx2 maintenance 2025.pdf p11-12, Table 1 -->
## Radish Leaves And Matrix Mapping Changes

<!-- rule: PEST-017 m2025:11 pesticides change topic=matrix depends=MA2025-004 -->
- `A1B3H Small radish leaves` was added under `A00LM Roman rocket and similar-` with `matrixCode P0251060-002`. `A00MB` was renamed from `Radish leaves` to `Large radish leaves` and moved under `A00GL Kales and similar-` in Reporting and Exposure. Use the source-supported commodity identity; an undifferentiated radish-leaf description does not establish which one fits. (2025 maintenance p11)
<!-- rule: PEST-018 m2025:12 pesticides change topic=matrix depends=MA2025-004 -->
- Small radish leaves were also added to PRIMo but marked non-reportable there. Presence in a hierarchy is not reportability, and the PRIMo flag must not be substituted for the Reporting-hierarchy flag. (2025 maintenance p12)
<!-- rule: PEST-019 m2025:11 pesticides change topic=matrix depends=MA2025-004 -->
- Six existing dry-herb terms received matrix codes, while `A01XB Bovine and pig, fresh fat tissue` lost its matrix code. That removal alone is not global deprecation or proof that the FoodEx2 term is invalid in every domain. (2025 maintenance p11)

<!-- rule: PEST-020 m2025:11-12 pesticides mapping topic=matrix depends=PEST-019 -->
| FoodEx2 term | matrixCode recorded in maintenance 2025 |
| --- | --- |
| `A016V Angelica, dry` | `P0632010-095` |
| `A017E Lavender, dry` | `P0631030-021` |
| `A017G Marjoram, dry` | `P0820040-001` |
| `A017P Tansy and related species, dry` | `P0632010-089` |
| `A017S Woodruff, dry` | `P0632010-088` |
| `A017T Wormwoods, dry` | `P0632010-001` |
| `A01XB Bovine and pig, fresh fat tissue` | Removed; no matrixCode in the report's Table 1 |

<!-- rule: PEST-021 wiki+m2025:11-12 pesticides policy topic=matrix -->
These are release-specific changes, not a substitute for current catalogue mapping or MRL lookup.

## Worked Signals

<!-- rule: PEST-022 wiki+cm2026:41 pesticides example topic=matrix -->
- A search term naming a regulated raw commodity in Annex I normally stays in the raw commodity branch and should use the pesticide-valid FoodEx2 candidate that maps to `MATRIX`.
<!-- rule: PEST-023 m2024:19+m2016-2018:13-14 pesticides example topic=soya depends=MA2024-006,MA20162018-004 -->
- Dry pulses are raw commodities. For dry soya, use `A015P` in place of deprecated `A0DCH`. See [[base-term-selection]]. (2016-2018 maintenance p13-14, 2024 maintenance p19)
<!-- rule: PEST-024 wiki+cm2026:44,49-50+br pesticides example topic=origin depends=PEST-009 -->
- For processed cereal, juice, oil or a composite, keep the correct identity when pesticide legislation refers to a raw commodity. Use F27 for derivative origin and F04 for characterising ingredients of composites.
<!-- rule: PEST-025 wiki+cm2026:32,56 pesticides example -->
- A plant name missing from the pesticide candidate set should be coded to the nearest valid pesticide-domain generic candidate rather than to an invented species-specific code.

## Relevant Policy

- [[base-term-selection]] remains the base-term authority. This page only adds the pesticide MATRIX constraint after the ordinary FoodEx2 type decision.
- [[contaminants-foodex2]] is a separate overlay. The two domains may produce different facet requirements for the same literal food text.
- [[implicit-vs-explicit-facets]] controls whether a source detail is already implicit or must be added explicitly.
- [[policy-contract]] `C05`, `C09` and `C10`: use current candidate scope and mappings, and keep the pesticide overlay conditional on the reporting domain.

## Relevant Business Rules

- No single `BRxx` rule establishes a pesticide matrixCode or legal limit; those are downstream mapping concerns.
- `BR20` and `BR21`: deprecation and returned dismissal errors remain blocking. Check the intended hierarchy, rather than inferring a global ban from a PRIMo flag or absent matrixCode. See [[business-rules]].
- `BR30` and `BR31`: explicit facets must use the valid family and descriptor membership. See [[business-rules]].
