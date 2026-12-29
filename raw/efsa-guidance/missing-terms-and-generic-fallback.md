---
title: "Missing Terms And Generic Fallback"
select_when: >-
  The food is identified but has no term of its own, or the source lacks the
  detail a specific term needs: choosing the nearest generic base, naming the
  food with the origin facet for its type, when F26 other or unspecified
  applies, and when a market-based assumption may replace missing detail.
source_tier: "mixed"
sources:
  - "EFSA Supporting Publications - 2021 -  - FoodEx2 maintenance 2020.pdf"
  - "EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf"
  - "FoodEx2 codification guidance_2025_12_v3.pdf"
  - "EFSA Supporting Publications - 2026 - Chemical monitoring reporting guidance  2026 data collection.pdf"
  - "EFSA Supporting Publications - 2018 -  - Training on FoodEx2.pdf"
related:
  - "[[base-term-selection]]"
  - "[[implicit-vs-explicit-facets]]"
  - "[[term-type-facet-constraints]]"
  - "[[facet-coding-rules]]"
last_updated: "2026-12-29"
---

# Missing Terms And Generic Fallback

## Known Food Without Its Own Term

<!-- rule: BASE-032 m2020:11+core:47-49 general change topic=F26 -->
- If the food is known but its exact term is missing, choose the nearest generic non-hierarchy base term and specify the food with the origin facet for its type: `F01` for a raw commodity, `F27` for a derivative, `F04` for a composite. Add `F26.A07XE` (`other`) only when none of these can specify it, and then record the detail in text. The 2015 guidance added `F26.A07XE` every time; the later text applies. Use [[implicit-vs-explicit-facets]] and [[term-type-facet-constraints]] to pick the correct origin facet for the chosen term type. (2020 maintenance p11; EFSA guidance p47-49)
<!-- rule: BASE-033 wiki+core:48+anses:49,80+m2020:11 general example topic=quinoa depends=BASE-032 -->
- For quinoa flour without its own term, compare the historical parent `A04KS` with the narrower `A04KT` for flours not separately listed. Use the most specific applicable reportable term and `F27.A000R` for quinoa grain. Both examples can specify the source without `F26.A07XE`. (EFSA guidance p48, ANSES guidance p49, p80, 2020 maintenance p11)
<!-- rule: BASE-034 core:49+m2020:11 general guidance topic=F26 -->
- If no composite group fits, find the right branch by similarity of use, position in the meal and expected main ingredients. Choose a similar non-hierarchy term there and add the characterising ingredients with `F04`. (EFSA guidance p49; 2020 maintenance p11)

## Unknown Detail And Market Assumptions

<!-- rule: BASE-035 core:57 general guidance topic=market -->
- If missing sample information would force a hierarchy term, make assumptions based on knowledge of the national market, as far as possible, to choose a more detailed term. (EFSA guidance p57)
<!-- rule: BASE-036 core:25 general guidance topic=F26 -->
- If a generic term (`M`) is used because the details are not known, add `F26.A07XD` (`unspecified`). (EFSA guidance p25)
<!-- rule: BASE-037 wiki+core:25+cm2026:52-53 general interpretation topic=F26 depends=BASE-036 -->
- Wiki interpretation, not EFSA text: a generic term alone does not establish missing detail. In ChemMon 2026 the examples `A03QX` (infant cereal) and `A0CHT#F28.A07GX` (baked crispbread) omit `F26.A07XD`. Ask why the generic term was chosen before adding it. (ChemMon 2026 p52-53)
<!-- rule: BASE-038 wiki+core:25,57 general interpretation topic=market depends=BASE-035,BASE-036 -->
- Wiki interpretation, not EFSA text: when the source does not state a detail and one option is overwhelmingly the normal one in the sample's market, code that option, and say in the reasoning that the detail was assumed. If the market is unknown, no reliable default exists or the evidence points elsewhere, avoid the assumption. Apply the unknown-detail rule only where details remain unknown. (EFSA guidance p25, p57)

## Worked Examples

<!-- rule: BASE-040 m2020:11+core:48 general example depends=BASE-032 -->
- Before: `kangaroo fresh fat tissue`. After: `A0F3G#F01.A0F2G`. Generic raw base term plus `F01` because the detailed commodity is missing but the source exists. The 2015 example also had `F26.A07XE`. (EFSA guidance p48; 2020 maintenance p11)
<!-- rule: BASE-041 wiki+core:48+training:6+anses:49,80+m2020:11 general example topic=quinoa depends=BASE-033 -->
- `Quinoa flour` in the historical parent group is `A04KS#F27.A000R` after applying the 2020 update. Check the more specific `A04KT#F27.A000R` as described above. (EFSA guidance p48, Training p6, ANSES guidance p80, 2020 maintenance p11)

## Relevant Policy

- [[policy-contract]] `R-F26-001` separates a known food missing from the list from genuinely unknown detail.
- [[base-term-selection]] chooses the food type and ranks candidates before this fallback applies.

## Relevant Business Rules

- `BR08`, `BR23` and `BR24`: the fallback base must still be a reportable non-hierarchy term in the target hierarchy. See [[business-rules]].
- `BR25`: `F26` takes a single value. See [[business-rules]].
