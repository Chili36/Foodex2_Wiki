---
title: "Processing Status And Normal State"
select_when: >-
  The sample is described as raw, fresh, uncooked, unprocessed or dried, or is
  a herb, spice, pulse, tea or infusion material, and the case turns on what
  state the base term already covers: whether the stated state is redundant,
  needs an F28 descriptor (no heat treatment versus unprocessed), or calls for
  a raw base versus a dried derivative.
source_tier: "mixed"
sources:
  - "EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf"
  - "EFSA Supporting Publications - 2026 - Chemical monitoring reporting guidance  2026 data collection.pdf"
  - "EFSA Supporting Publications - 2019 -  - FoodEx2 maintenance 2016‐2018.pdf"
  - "EFSA Supporting Publications - 2025 -  - FoodEx2 maintenance 2024.pdf"
  - "EFSA Supporting Publications - 2021 -  - FoodEx2 maintenance 2020.pdf"
  - "EFSA Supporting Publications - 2016 -  - FoodEx2 annual maintenance 2015.pdf"
related:
  - "[[base-term-selection]]"
  - "[[process-facets]]"
  - "[[implicit-vs-explicit-facets]]"
  - "[[domain-specific-validation]]"
last_updated: "2026-12-29"
---

# Processing Status And Normal State

## Normal State Of A Raw Commodity

<!-- rule: BASE-013 core:41-44 general guidance topic=processing-status -->
- Start with the unprocessed primary commodity. Determine the normal state from the food, catalogue scope and applicable coding convention. A raw commodity can retain its base after a permitted process. (EFSA guidance p41-44)
<!-- rule: BASE-014 wiki+core:41-44+cm2026:33,49 general interpretation topic=processing-status depends=BASE-013 -->
- Wiki interpretation, not EFSA text: if `raw`, `uncooked`, `fresh` or `unprocessed` merely confirms that normal state, omit the redundant process facet. Ordinary raw carrots need only `A00QH`. This follows the raw starting point and the principle that sufficient implicit information permits the base alone (ChemMon 2026 p33, p49).
<!-- rule: BASE-015 core:41-44,47,78 general guidance topic=processing-status -->
- If the state changes the food’s nature, check for an applicable derivative or composite first. Keep other meaningful treatments. See Raw, Unprocessed And Default Processing Status below for `F28.A07HS` (no heat treatment) versus `F28.A0C0S` (unprocessed under the applicable domain definition). Honour separate reporting requirements and distinguish recommendations in [[domain-specific-validation]].

## Raw, Unprocessed And Default Processing Status

<!-- rule: PROC-003 core:41-44+cm2026:33,49-50 general guidance topic=processing-status -->
- Start with the unprocessed primary commodity. A raw commodity (`termType r`) can keep its base after a permitted treatment. Decide what the base covers from its scope, the normal form of the food and the reporting domain. A base term alone can be sufficient when its implicit information describes the sample. (EFSA guidance p41-44; ChemMon 2026 p33, p49-50)
<!-- rule: PROC-004 wiki+core:41-44+cm2026:33,49-50 general interpretation topic=processing-status depends=BASE-014 -->
- Wiki interpretation, not EFSA text: omit a redundant `F28` when a stated `raw`, `uncooked`, `fresh` or `unprocessed` merely confirms the normal state of the chosen base. For ordinary raw carrots, use `A00QH` alone. Keep each genuine treatment, such as freezing in `A00QH#F28.A07KQ`. This follows the starting-point and implicit-information principles above.
<!-- rule: PROC-005 wiki+core:78 general interpretation topic=processing-status -->
- Wiki interpretation, not EFSA text: `F28.A07HS` (Raw, no heat treatment) records absence of heat. Use it when that fact is known, relevant and otherwise missing, including on an appropriate derivative or composite. Grinding can coexist with absence of heat. Neither grinding nor the word “uncooked” alone proves that no heat was applied. (EFSA guidance p78, MTX 17.2 scope notes)
<!-- rule: PROC-006 wiki+core:78 general observation topic=processing-status -->
- `F28.A0C0S` (Unprocessed) uses the reporting domain’s definition. A treatment may leave the characteristics relevant to that domain unchanged. Absence of heat alone does not establish unprocessed status. (EFSA guidance p78, Table A2; MTX 17.2 scope notes)
<!-- rule: PROC-007 wiki+core:78 general interpretation topic=processing-status depends=PROC-005,PROC-006 -->
- Wiki interpretation, not EFSA text: plain cow milk `A02LV` has no implicit heat status. If raw milk explicitly means no heat treatment and that distinction matters, `A02LV#F28.A07HS` preserves it. Use `A02LV#F28.A0C0S` only when the evidence supports the domain’s separate unprocessed definition. (MTX 17.2 scope notes and inherited facets)
<!-- rule: PROC-008 cm2026:97,118 chemmon recommendation severity=warning -->
- In ChemMon for chlorate, perchlorate and quaternary ammonium compounds (QACs) including their children, CHEMON19 recommends reporting at least processed or unprocessed status. Omitting it triggers a warning. Prefer a more specific treatment when known. See [[contaminants-foodex2]] and [[domain-specific-validation]]. (ChemMon 2026 p97, p118)

## Marketed-Dry Plant Exception

<!-- rule: BASE-016 core:42-43 general example -->
- Products normally available both fresh and dried, including culinary herbs, use a raw commodity for the fresh form and a derivative for the dried form. Fresh sage is `A00YH`. Use `A017L` Sage, dry for dried sage. Its implicit drying already describes the treatment.
<!-- rule: BASE-017 core:42-43 general guidance -->
- Normally dry or semi-dry spices and herbal infusion materials remain raw commodities regardless of ordinary drying. Turmeric root is `A01AC` when dried or when no state is stated. For fresh turmeric root, report the exceptional fresh state with `A01AC#F28.A0C0S`. The qualitative descriptor `F10.A166Y` cannot replace the prescribed process facet. (EFSA guidance p42-43)
<!-- rule: BASE-018 m2016-2018:13-14 general change topic=dry-pulses -->
- EFSA rule: dry pulses such as lentils, chickpeas and dry beans are raw commodities, not derivatives, because they are harvested dry from the plant and not dried from fresh legumes. Use the dry term, for example `A013M` Chickpeas (dry). Its drying is implicit. Fresh legumes have their own raw terms, such as `A012J` Garden peas (without pods). (2016-2018 maintenance p13-14)
<!-- rule: BASE-019 m2024:19+m2020:12+m2016-2018:13-14 general change topic=dry-pulses depends=BASE-018 -->
- For dry soya use `A015P` Soyabeans (oilseed). `A0DCH` was deprecated despite its positive hierarchy flags in MTX 17.2. `A013T` Other pulses (e) was also deprecated. See [[maintenance-2024]] and [[missing-terms-and-generic-fallback]]. (2024 maintenance p19 Table 5, 2020 maintenance p12 Table 4)
<!-- rule: BASE-020 m2015:15 general change topic=tea -->
- *Camellia sinensis* follows the ordinary distinction. Fresh tea leaves are raw, while dried or fermented tea leaves are derivatives. `A04KK` is scoped to *Camellia sinensis*, excluding other herbal infusion materials. (2015 maintenance p15)
<!-- rule: BASE-021 m2015:13,15,17-18+m2016-2018:16 general change topic=tea -->
- Fresh tea leaves `A16GV` are an `F27` source commodity, unavailable as a Reporting or Exposure base in MTX 17.2. Distinguish jasmine-flavoured tea from a single-herb infusion. `A03LJ` Jasmine infusion was dismissed. (2015 maintenance p13, p15, p17-18, 2016-2018 maintenance p16)
<!-- rule: BASE-022 cm2026:53 chemmon example topic=tea -->
- ChemMon 2026 p53 shows dry camomile flowers as `A0D9D#F28.A07KG` and calls the dried product unprocessed. Keep this reporting example in context. It does not establish a general requirement to add drying to all infusion materials.

## Fresh Herbs And Normally Dried Spices

<!-- rule: PROC-009 core:42-43 general example -->
- For culinary herbs sold both fresh and dried, use the raw base for the fresh herb and a derivative for the dried herb. Fresh sage is `A00YH`. Dried sage is `A017L`, which already carries drying.
<!-- rule: PROC-010 core:42-43 general guidance -->
- For spices and herbal infusion materials normally marketed dry or semi-dry, the raw base covers ordinary drying. Dried turmeric root is `A01AC`. Fresh turmeric root departs from that default and requires `A01AC#F28.A0C0S`. Neither `F28.A07HS` nor the qualitative freshness descriptor `F10.A166Y` substitutes for this process descriptor.
<!-- rule: PROC-011 m2015:15+core:42-43+cm2026:53 general guidance topic=tea -->
- See Marketed-Dry Plant Exception above for the separate tea rule and the ChemMon dry camomile example. (EFSA guidance p42-43; 2015 maintenance p15)

## Worked Examples

<!-- rule: PROC-035 core:42-43 general example -->
- Before: `fresh sage`. After: `A00YH`. The fresh culinary herb is the raw commodity.
<!-- rule: PROC-036 core:42-43 general example -->
- Before: `dried sage`. After: `A017L`. The derivative includes drying.
<!-- rule: PROC-037 core:42-43 general example -->
- Before: `fresh turmeric root`. After: `A01AC#F28.A0C0S`. Freshness here departs from the normal dried state of the spice.
<!-- rule: PROC-038 core:42-43 general example -->
- Before: `dried turmeric root`. After: `A01AC`. Ordinary drying is the standard state. (EFSA guidance p42-43, Table 21; MTX 17.2)

## Relevant Policy

- [[policy-contract]] `C03`, `C04` and `C08` apply: prefer an existing derivative, do not restate an implicit process, and add only detail the base term lacks.
- [[base-term-selection]] chooses the base-term class. [[process-facets]] covers treatments applied to a raw commodity.

## Relevant Business Rules

- `BR16` and `BR19` constrain explicit processes on derivative and raw bases. See [[business-rules]].
