---
title: "FoodEx2 Maintenance 2016-2018"
source_tier: "authoritative_rule"
sources:
  - "EFSA Supporting Publications - 2019 -  - FoodEx2 maintenance 2016‐2018.pdf"
related:
  - "[[maintenance-history]]"
  - "[[maintenance-2015]]"
  - "[[maintenance-2019]]"
last_updated: "2026-12-28"
---

# Maintenance 2016-2018

<!-- Source: EFSA Supporting Publications - 2019 -  - FoodEx2 maintenance 2016‐2018.pdf p3, p6-20 -->
## Summary

<!-- rule: MA20162018-001 m2016-2018:3 history change status=historical -->
- EFSA added 680 new terms and significantly expanded botanicals, insects, and avian-influenza bird coverage. (2016-2018 maintenance p3)
<!-- rule: MA20162018-002 m2016-2018:3 history change status=historical -->
- 36 terms were deprecated, 38 were dismissed or made not reportable, and many names, scientific names, aliases, and parent-child placements were revised. (2016-2018 maintenance p3)
<!-- rule: MA20162018-003 m2016-2018:3,12 history change status=historical -->
- The catalogue was updated against Annex I of Regulation (EC) No 396/2005; matrix codes were updated for 50 terms. (2016-2018 maintenance p3, p12)

## Structural Changes

<!-- rule: MA20162018-004 m2016-2018:13-14 history change status=historical -->
- Changed 48 dry pulse terms from derivative to raw commodity, because pulses are harvested dry. See [[base-term-selection]]. (2016-2018 maintenance p13-14)
<!-- rule: MA20162018-005 m2016-2018:16 history change status=historical -->
- Dismissed `A011P` Potato boiled, `A011R` Potato baked and `A003E` Rice grain, parboiled. See [[process-facets]]. (2016-2018 maintenance p16 Table 7)
<!-- rule: MA20162018-006 m2016-2018:16 history change status=historical -->
- The six infusion beverages discouraged in 2015 Table 8, including `A03LJ`, were dismissed. Distinguish the dry material, the brewed drink and a flavoured tea. (2016-2018 maintenance p16 Table 7)
<!-- rule: MA20162018-007 m2016-2018:13-14 history change status=historical -->
- The 48 historical dry pulse rows in Table 5 include `A013T` and `A0DCH`. Check the later changes in [[maintenance-2020]] and [[maintenance-2024]] before applying that table. (2016-2018 maintenance p13-14)
<!-- rule: MA20162018-008 m2016-2018:3,17 history change status=historical -->
- Mapped FoodEx2 to legacy FoodEx via the implicit attribute `foodexOldCode`. (2016-2018 maintenance p3, p17)
<!-- rule: MA20162018-009 m2016-2018:3,17-19 history change status=historical -->
- Performed a major revision of implicit facets and candidate-coverage notes. (2016-2018 maintenance p3, p17-19)
<!-- rule: MA20162018-010 m2016-2018:3,19 history change status=historical -->
- Added LanguaL mappings to facet terms and created the non-reportable `FeedAddExpo` hierarchy to support feed-additive exposure work. (2016-2018 maintenance p3, p19)

## Why It Matters

<!-- rule: MA20162018-011 wiki+m2016-2018:3 history interpretation status=historical -->
- First maintenance wave to materially broaden FoodEx2 beyond the 2015 guide: improved taxonomies, improved mappings, and explicit support for downstream systems such as FoodEx legacy and LanguaL.

## Relevant Policy

- [[policy-contract]] `C05` applies directly: historical examples and older catalogue states do not override higher-priority current policy rules.
- [[policy-contract]] `C09` matters here as well: maintenance pages help explain current candidate coverage, term placement, and catalogue fit before a candidate is selected.

## Relevant Business Rules

- No single `BRxx` rule governs this historical page by itself.
- Use [[business-rules]] when a maintenance change affects reportability, deprecation, dismissal, hierarchy use, or facet applicability, especially `BR08`, `BR20`, `BR21`, `BR23`, and `BR24`.
