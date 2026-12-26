---
title: "Base Term Selection Rules"
select_when: >-
  The case turns on picking the anchoring base term: raw versus derivative
  versus composite, the target hierarchy (Exposure for consumption, the domain
  hierarchy for monitoring), ranking reportable candidates, preservation or
  dominant-ingredient precedence, and a generic fallback plus origin facet when
  the exact term is missing.
sources:
  - "EFSA Supporting Publications - 2022 -  - FoodEx2 maintenance 2021.pdf"
  - "EFSA Supporting Publications - 2019 -  - FoodEx2 maintenance 2016-2018.pdf"
  - "reports/issue-95/catalogue.md"
  - "EFSA Supporting Publications - 2026 - Chemical monitoring reporting guidance  2026 data collection.pdf"
  - "EFSA Supporting Publications - 2026 -  - FoodEx2 maintenance 2025.pdf"
  - "EFSA Supporting Publications - 2025 -  - Chemical monitoring reporting guidance  2025 data collection.pdf"
  - "EFSA Supporting Publications - 2021 -  - FoodEx2 maintenance 2020.pdf"
  - "EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf"
  - "EFSA Supporting Publications - 2016 -  - FoodEx2 annual maintenance 2015.pdf"
  - "EFSA Supporting Publications - 2018 -  - Training on FoodEx2.pdf"
  - "FoodEx2 codification guidance_2025_12_v3.pdf"
related:
  - "[[foodex2-overview]]"
  - "[[implicit-vs-explicit-facets]]"
  - "[[ingredient-facets]]"
  - "[[process-facets]]"
  - "[[maintenance-2025]]"
last_updated: "2026-12-26"
---

# Base Term Selection

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf p9, p29, p41-46; EFSA Supporting Publications - 2018 -  - Training on FoodEx2.pdf p5-6; EFSA Supporting Publications - 2025 -  - Chemical monitoring reporting guidance  2025 data collection.pdf p33 -->
## Start With Food Type

- First ask: `What type of food is this?` Choose among raw commodity, derivative, or composite. The base-term decision is the main coding decision; often the base term alone is enough. For the top-down mental model behind this step, start with [[foodex2-overview]]. (EFSA guidance p42; Training p5)
- Do not confuse food type with origin. `What type of food is this?` is a different question from `what is it made from?`; answer the type question before choosing `F01`, `F27`, or `F04`. (ANSES guidance p25)
- Never start from a hierarchy term if a reportable non-hierarchy term exists. If poor source data makes that unavoidable, prefer an exposure-hierarchy term. (EFSA guidance p41, p47)
- Know the target hierarchy before coding, and search within it. Stopping at the first search hit can lead to the wrong branch. (EFSA guidance p42)
- For food-consumption data, the target is the Exposure hierarchy, not "Reporting or Exposure": it is the preferred hierarchy for reporting consumption data. A term reportable in Reporting or a monitoring hierarchy is not valid for consumption data unless it is also present in Exposure; choose the Exposure term instead. (EFSA guidance p29)
- Monitoring submissions are coded from their domain's reporting hierarchy, for example MTX Reporting for chemical monitoring; see [[chemical-monitoring-foodex2]]. Revision 2 also says occurrence data for intake assessments must be coded with terms recognised (present) in Exposure (p9), written when Reporting and Exposure shared the same reportable terms (p29). That statement alone is not a reason to replace a term valid in the monitoring hierarchy with an Exposure term: follow the domain's reporting guidance, and where a submission is explicitly for intake assessment, check that the term is present in Exposure. (EFSA guidance p9, p29; ChemMon 2025 p33)

<!-- Source: EFSA Supporting Publications - 2021 -  - FoodEx2 maintenance 2020.pdf p13; EFSA Supporting Publications - 2026 -  - FoodEx2 maintenance 2025.pdf p17, Table 6 -->
- Do not rely on revision 2's statement that Reporting and Exposure share the same reportable terms (EFSA guidance p29): it described the 2015 catalogue. Later maintenance dismissed terms from one hierarchy but not the other. In 2020, 74 terms were dismissed from Exposure and 6 from Reporting, and `A01QD` was made non-reportable in Exposure only; in 2025, `A03PX` was dismissed from Reporting only. Check reportability in the target hierarchy itself. (2020 maintenance p13; 2025 maintenance p17)

<!-- Source: EFSA Supporting Publications - 2026 -  - FoodEx2 maintenance 2025.pdf p17, Table 6 -->
- Check the selected term's reportability in the intended hierarchy. For example, maintenance 2025 made `A03PX Food for infants and young children` non-reportable in Reporting because it was too generic. Choose an applicable reportable child or other suitable reportable food base supported by the sample, rather than trying to make that generic base reportable by adding facets. This is hierarchy-specific dismissal, not global deprecation. See [[maintenance-2025]] and [[business-rules]]. (2025 maintenance p17)

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf p14-20, p41-46, p58; EFSA Supporting Publications - 2026 - Chemical monitoring reporting guidance  2026 data collection.pdf p33, p49 -->
## Choose The Base-Term Class

- Use a raw-commodity base term for primary plant or animal products. Add only treatments that do not create a new nature; if the treatment question becomes ambiguous, read this together with [[process-facets]] and [[process-validation-rules]]. (EFSA guidance p42-44)
- Use a derivative base term when a nature-changing process already defines a standard group. The process list here is illustrative, not exhaustive: this includes grain milling that produces recognised derivatives, drying, curing, fermentation, pickling/marinating, canning/jarring or smoking whenever FoodEx2 already has an applicable processed group. Do not rebuild these from a raw term plus `F28` if that derivative group covers the product. Simple physical division, including grinding, can instead be represented on a raw base; use the distinction in [[process-facets]]. The origin chain that follows from a derivative choice is explained in [[implicit-vs-explicit-facets]]. (EFSA guidance p15-17, p43-44, p58)
- When raw-versus-derivative status is unclear, inspect the processed or preserved branch and its scope before accepting a raw base plus `F28`. A nearby derivative branch is relevant only if it covers the actual product. A derivative missing from retrieved candidates is not evidence that none exists in the catalogue. Conversely, do not declare the candidate set incomplete solely because it lacks a derivative when the supported coding path is raw plus a permitted process. A missing species-specific term can still be covered by a generic derivative; see the missing-term rules below. (ANSES guidance p27-30; EFSA guidance p43-44, p47-49)
- Use a composite base term for foods made by combining ingredients in a recipe. If the process changes the initial ingredients, the product is always a composite. If the ingredients are only mixed, without other significant processing, let their nature decide. For same-nature mixtures, stay on a generic raw/derivative base term and add multiple `F27`. For balanced mixed natures, move to a composite base term, then describe the characterising recipe components with [[ingredient-facets]]. (EFSA guidance p45, p49-50; Training p6)

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf pp41-44; EFSA Supporting Publications - 2026 - Chemical monitoring reporting guidance  2026 data collection.pdf p33, pp49-50; reports/issue-95/catalogue.md MTX 17.2 -->
### Normal State Of A Raw Commodity

- Start with the unprocessed primary commodity. Determine the normal state from the food, catalogue scope and applicable coding convention. A raw commodity can retain its base after a permitted process. (EFSA guidance p41-44)
- Wiki interpretation, not EFSA text: if `raw`, `uncooked`, `fresh` or `unprocessed` merely confirms that normal state, omit the redundant process facet. Ordinary raw carrots need only `A00QH`. This follows the raw starting point and the principle that sufficient implicit information permits the base alone (ChemMon 2026 p33, p49).
- If the state changes the food’s nature, check for an applicable derivative or composite first. Keep other meaningful treatments. See [[process-facets]] for `F28.A07HS` (no heat treatment) versus `F28.A0C0S` (unprocessed under the applicable domain definition). Honour separate reporting requirements and distinguish recommendations in [[domain-specific-validation]].

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf pp42-43 Table 21; EFSA Supporting Publications - 2016 -  - FoodEx2 annual maintenance 2015.pdf p15; EFSA Supporting Publications - 2026 - Chemical monitoring reporting guidance  2026 data collection.pdf p53; reports/issue-95/catalogue.md MTX 17.2 -->
## Marketed-Dry Plant Exception

- Products normally available both fresh and dried, including culinary herbs, use a raw commodity for the fresh form and a derivative for the dried form. Fresh sage is `A00YH`. Use `A017L` Sage, dry for dried sage. Its implicit drying already describes the treatment.
- Normally dry or semi-dry spices and herbal infusion materials remain raw commodities regardless of ordinary drying. Turmeric root is `A01AC` when dried or when no state is stated. For fresh turmeric root, report the exceptional fresh state with `A01AC#F28.A0C0S`. The qualitative descriptor `F10.A166Y` cannot replace the prescribed process facet. (EFSA guidance p42-43)
- EFSA rule: dry pulses such as lentils, chickpeas and dry beans are raw commodities, not derivatives, because they are harvested dry from the plant and not dried from fresh legumes. Use the dry term, for example `A013M` Chickpeas (dry). Its drying is implicit. Fresh legumes have their own raw terms, such as `A012J` Garden peas (without pods). (2016-2018 maintenance p13-14)
- *Camellia sinensis* follows the ordinary distinction. Fresh tea leaves are raw, while dried or fermented tea leaves are derivatives. `A04KK` is scoped to *Camellia sinensis*, excluding other herbal infusion materials. (2015 maintenance p15)
- ChemMon 2026 p53 shows dry camomile flowers as `A0D9D#F28.A07KG` and calls the dried product unprocessed. Keep this reporting example in context. It does not establish a general requirement to add drying to all infusion materials.

<!-- Source: EFSA Supporting Publications - 2021 -  - FoodEx2 maintenance 2020.pdf p10-11; EFSA Supporting Publications - 2022 -  - FoodEx2 maintenance 2021.pdf p9 -->
## Foods For Sporting People

- EFSA rule: the section `A03RX` Food for sporting people was dismissed from Exposure in 2020 and from Reporting in 2021. Choose the term for the food itself: cereal bars `A00EY`, sweet bars `A0EQR`, energy drinks `A03GA`, isotonic and sport drinks `A03GB`, and for protein products whey powder `A02PN` or a better match, such as `A02PS` for whey protein. Vitamin, mineral, carnitine and creatine supplements start from `A03SJ`, with the component in `F04` and the physical form in `F03`. (2020 maintenance p10-11; 2021 maintenance p9)

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf p16-19, p24-25, p47-49, p57-58; EFSA Supporting Publications - 2021 -  - FoodEx2 maintenance 2020.pdf p11 -->
## Tie-Break Rules

- If several preservation processes apply, choose the processed base term top-down: puree/textured, then marinated/pickled/fermented, then in vinegar/brine, in alcohol, salted, candied/sugar-preserved, dried, canned/jarred, smoked. Read this as a precedence rule among processed-base options, not as permission to fall back to a raw base just because the more specific raw commodity exists. (EFSA guidance p18)
- That order is adapted to the food group. (EFSA guidance p17) For meat, the process ordinals are: curing, ripening or salting (1); drying (2); marinating, pickling or fermentation (3); canning (4); smoking (5). (EFSA `BR_Data.csv`, group `A0EYH`, `ORDINAL_CODE`; the `A0BXT` scope note also asks for a top-down order)
- Smoking is one of the processes that give meat a new nature (EFSA guidance p16), but the catalogue has smoked groups only for fish (`A0EYS`) and seafood (`A0EYZ`). If a raw meat base has been combined with `F28` smoking, check the code: a derivative base term probably exists and should then be used. (EFSA guidance p58)
- Follow the documented priority order, not the visual order in the catalogue browser; browser order can reflect term creation history rather than coding precedence. (ANSES guidance p30, p33)
- If a composite has no clear dominant ingredient, use this priority: meat, fish, cheese/dairy, egg, legume, potato, cereal, fruit, vegetable. Search from the top and take the first group that reasonably represents what the consumer chose the dish for. An ingredient lower in the order decides the base term only when it is clearly predominant in quantity: a meat stew with potato is a meat-based dish unless the potatoes clearly predominate, while in chilli con carne the legumes often do. Add the other important ingredients with `F04`. (EFSA guidance p18-19)
- If the food is known but its exact term is missing, choose the nearest generic non-hierarchy base term and specify the food with the origin facet for its type: `F01` for a raw commodity, `F27` for a derivative, `F04` for a composite. Add `F26.A07XE` (`other`) only when none of these can specify it, and then record the detail in text. The 2015 guidance added `F26.A07XE` every time; the later text applies. Use [[implicit-vs-explicit-facets]] and [[term-type-facet-constraints]] to pick the correct origin facet for the chosen term type. (2020 maintenance p11; EFSA guidance p47-49)
- If no composite group fits, find the right branch by similarity of use, position in the meal and expected main ingredients. Choose a similar non-hierarchy term there and add the characterising ingredients with `F04`. (EFSA guidance p49; 2020 maintenance p11)
- If missing sample information would force a hierarchy term, make assumptions based on knowledge of the national market, as far as possible, to choose a more detailed term. (EFSA guidance p57)
- If a generic term (`M`) is used because the details are not known, add `F26.A07XD` (`unspecified`). (EFSA guidance p25)
- Wiki interpretation, not EFSA text: when the source does not state a detail and one option is overwhelmingly the normal one in the sample's market, code that option, and say in the reasoning that the detail was assumed. Use a generic term with `F26.A07XD` only when the market has no such default or the text points to another option. This rests on the two rules above: EFSA advises market-based assumptions to reach a more detailed term, and reserves `unspecified` for details the coder does not know.
- For detail level within a suitable food type, use the `Corex` roles in [[foodex2-overview]] and prefer extended or core terms when they fit; use non-specific or generic terms as fallbacks only when the detailed term is missing or source detail is unavailable. (EFSA guidance p24-25, Table 12; ANSES guidance p35)

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf p48-50; EFSA Supporting Publications - 2018 -  - Training on FoodEx2.pdf p6; EFSA Supporting Publications - 2021 -  - FoodEx2 maintenance 2020.pdf p11 -->
## Worked Examples

- Before: `kangaroo fresh fat tissue`. After: `A0F3G#F01.A0F2G`. Generic raw base term plus `F01` because the detailed commodity is missing but the source exists. The 2015 example also had `F26.A07XE`. (EFSA guidance p48; 2020 maintenance p11)
- Before: `quinoa flour`. After: `A04KS#F27.A000R`. Generic derivative base term plus `F27` because the detailed derivative is missing but the source raw commodity exists. The 2015 example also had `F26.A07XE`. (EFSA guidance p48; Training p6; 2020 maintenance p11)
- Before: `mixed vegetable salad` with balanced different-nature ingredients. After: `A042D#F04.A00QH$F04.A015L$F04.A00KV$F04.A00LN$F04.A00LB$F04.A00LG`. Because no single nature dominates, the starting point becomes a composite salad term. (EFSA guidance p50)

## Relevant Policy

- [[policy-contract]] `C01`, `C02`, `C03`, `C06`, and `C09` govern this page directly: determine food type first, read candidate wording and any available coverage text, prefer reportable non-hierarchy terms, and apply specificity only within the selected food type.
- [[policy-contract]] Decision Procedure steps 1 to 3 are the operative order here: classify the food, compare candidates within that type, then resolve origin and tie-break questions before composing facets.

## Relevant Business Rules

- `BR08`: the selected base term must be reportable. See [[business-rules]].
- `BR10`: non-specific base terms are only weak fallbacks when a more precise reportable term exists. See [[business-rules]].
- `BR19`: derivative-creating processes on raw bases are not an acceptable fallback when the derivative group exists. See [[business-rules]].
- `BR20` and `BR21`: respect deprecation and returned dismissal errors; reportability must be checked in the intended hierarchy. See [[business-rules]].
- `BR23` and `BR24`: hierarchy terms are discouraged or invalid as coding bases, depending on hierarchy/reporting status. See [[business-rules]].
