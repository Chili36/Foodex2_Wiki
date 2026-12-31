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
  - "EFSA Supporting Publications - 2026 -  - FoodEx2 maintenance 2025.pdf"
related:
  - "[[base-term-selection]]"
  - "[[process-facets]]"
  - "[[implicit-vs-explicit-facets]]"
  - "[[domain-specific-validation]]"
last_updated: "2026-12-31"
---

# Processing Status And Normal State

## Normal State Of A Raw Commodity

Every base term covers a food in some normal state, and a great deal of coding turns on knowing what that state is. Start with the unprocessed primary commodity. Determine the normal state from the food, the catalogue scope, the applicable coding convention and the reporting domain. A raw commodity (`termType r`) can retain its base after a permitted treatment, and a base term alone can be sufficient when its implicit information describes the sample. (EFSA guidance p41-44; ChemMon 2026 p33, p49-50)

Wiki interpretation, not EFSA text: if `raw`, `uncooked`, `fresh` or `unprocessed` merely confirms that normal state, omit the redundant process facet. Ordinary raw carrots need only `A00QH`. This follows the raw starting point and the principle that sufficient implicit information permits the base alone (ChemMon 2026 p33, p49).

If the state changes the food’s nature, check for an applicable derivative or composite first. Keep other meaningful treatments. The next section explains `F28.A07HS` (no heat treatment) versus `F28.A0C0S` (unprocessed under the applicable domain definition). Honour separate reporting requirements and distinguish recommendations in [[domain-specific-validation]]. (EFSA guidance p41-44, p47, p78)

## Raw, Unprocessed And Default Processing Status

Leaving out a redundant word is different from leaving out a real treatment. Wiki interpretation, not EFSA text: omit a redundant `F28` when a stated `raw`, `uncooked`, `fresh` or `unprocessed` merely confirms the normal state of the chosen base. For ordinary raw carrots, use `A00QH` alone. Keep each genuine treatment, such as freezing in `A00QH#F28.A07KQ`. This follows the starting-point and implicit-information principles above. (EFSA guidance p41-44; ChemMon 2026 p33, p49-50)

Two process descriptors sound alike and mean different things. Wiki interpretation, not EFSA text: `F28.A07HS` (Raw, no heat treatment) records absence of heat. Use it when that fact is known, relevant and otherwise missing, including on an appropriate derivative or composite. Grinding can coexist with absence of heat. Neither grinding nor the word “uncooked” alone proves that no heat was applied. (EFSA guidance p78, MTX 17.2 scope notes)

`F28.A0C0S` (Unprocessed) uses the reporting domain’s definition. A treatment may leave the characteristics relevant to that domain unchanged. Absence of heat alone does not establish unprocessed status. (EFSA guidance p78, Table A2; MTX 17.2 scope notes)

Wiki interpretation, not EFSA text: plain cow milk `A02LV` has no implicit heat status. If raw milk explicitly means no heat treatment and that distinction matters, `A02LV#F28.A07HS` preserves it. Use `A02LV#F28.A0C0S` only when the evidence supports the domain’s separate unprocessed definition. (MTX 17.2 scope notes and inherited facets)

In ChemMon for chlorate, perchlorate and quaternary ammonium compounds (QACs) including their children, CHEMON19 recommends reporting at least processed or unprocessed status. Omitting it triggers a warning. Prefer a more specific treatment when known. See [[contaminants-foodex2]] and [[domain-specific-validation]]. (ChemMon 2026 p97, p118)

## Fresh Herbs And Normally Dried Spices

For some plants the normal state is dry, and then it is the fresh form that needs saying. Which way round it goes depends on how the product is normally sold.

Products normally available both fresh and dried, including culinary herbs, use a raw commodity for the fresh form and a derivative for the dried form. Fresh sage is `A00YH`. Use `A017L` Sage, dry for dried sage. Its implicit drying already describes the treatment. (EFSA guidance p42-43)

It works the other way for foods that are normally sold dry. Normally dry or semi-dry spices and herbal infusion materials remain raw commodities regardless of ordinary drying, because the raw base covers ordinary drying. Turmeric root is `A01AC` when dried or when no state is stated. Fresh turmeric root departs from that default, so report the exceptional fresh state with `A01AC#F28.A0C0S`. Neither `F28.A07HS` nor the qualitative freshness descriptor `F10.A166Y` can replace the prescribed process facet. (EFSA guidance p42-43)

## Marketed-Dry Plant Exception

EFSA rule: dry pulses such as lentils, chickpeas and dry beans are raw commodities, not derivatives, because they are harvested dry from the plant and not dried from fresh legumes. Use the dry term, for example `A013M` Chickpeas (dry). Its drying is implicit. Fresh legumes have their own raw terms, such as `A012J` Garden peas (without pods). (2016-2018 maintenance p13-14)

For dry soya use `A015P` Soyabeans (oilseed). `A0DCH` was deprecated despite its positive hierarchy flags in MTX 17.2. `A013T` Other pulses (e) was also deprecated. See [[maintenance-2024]] and [[missing-terms-and-generic-fallback]]. (2024 maintenance p19 Table 5, 2020 maintenance p12 Table 4, 2016-2018 maintenance p13-14)

Tea is not part of the herbal-infusion exception. *Camellia sinensis* follows the ordinary distinction. Fresh tea leaves are raw, while dried or fermented tea leaves are derivatives. `A04KK` is scoped to *Camellia sinensis*, excluding other herbal infusion materials. (2015 maintenance p15)

Fresh tea leaves `A16GV` are an `F27` source commodity, unavailable as a Reporting or Exposure base in MTX 17.2. Distinguish jasmine-flavoured tea from a single-herb infusion. `A03LJ` Jasmine infusion was dismissed. (2015 maintenance p13, p15, p17-18, 2016-2018 maintenance p16)

A ready-to-drink iced tea is a different product again, and it has its own base term: `A1B3Y` Iced tea, under `A03LB` Tea beverages. It is reportable in Reporting and Exposure, so it is also the term for consumption data. (2025 maintenance p10; MTX 17.2)

ChemMon 2026 p53 shows dry camomile flowers as `A0D9D#F28.A07KG` and calls the dried product unprocessed. Keep this reporting example in context. It does not establish a general requirement to add drying to all infusion materials. (ChemMon 2026 p53)

## Worked Examples

The four examples show the two directions side by side. (EFSA guidance p42-43, Table 21; MTX 17.2)

The sample `fresh sage` is coded `A00YH`. The fresh culinary herb is the raw commodity.

The sample `dried sage` is coded `A017L`. The derivative includes drying.

The sample `fresh turmeric root` is coded `A01AC#F28.A0C0S`. Freshness here departs from the normal dried state of the spice.

The sample `dried turmeric root` is coded `A01AC`. Ordinary drying is the standard state.

## Relevant Policy

Prefer an existing derivative, do not restate an implicit process, and add only detail the base term lacks. [[base-term-selection]] chooses the base-term class. [[process-facets]] covers treatments applied to a raw commodity.

## Relevant Business Rules

`BR16` and `BR19` constrain explicit processes on derivative and raw bases. See [[business-rules]].
