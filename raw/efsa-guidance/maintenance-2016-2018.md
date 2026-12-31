---
title: "FoodEx2 Maintenance 2016-2018"
source_tier: "authoritative_rule"
sources:
  - "EFSA Supporting Publications - 2019 -  - FoodEx2 maintenance 2016‐2018.pdf"
related:
  - "[[maintenance-history]]"
  - "[[maintenance-2015]]"
  - "[[maintenance-2019]]"
  - "[[pesticides-foodex2]]"
last_updated: "2026-12-31"
---

# Maintenance 2016-2018

## Summary

EFSA added 680 new terms and significantly expanded botanicals, insects, and avian-influenza bird coverage. 36 terms were deprecated, 38 were dismissed or made not reportable, and many names, scientific names, aliases, and parent-child placements were revised. (2016-2018 maintenance p3)

The catalogue was updated against Annex I of Regulation (EC) No 396/2005; matrix codes were updated for 50 terms. (2016-2018 maintenance p3, p12)

The matrix codes of derivatives and simple composites were removed, except for baby food. For these foods the match to Regulation (EC) No 396/2005 goes through `F27`. See [[pesticides-foodex2]]. (2016-2018 maintenance p14)

## Structural Changes

EFSA changed 48 dry pulse terms from derivative to raw commodity, because pulses are harvested dry. See [[processing-status]]. The 48 historical dry pulse rows in Table 5 include `A013T` and `A0DCH`. Check the later changes in [[maintenance-2020]] and [[maintenance-2024]] before applying that table. (2016-2018 maintenance p13-14)

Several terms that had combined a food with a process were dismissed: `A011P` Potato boiled, `A011R` Potato baked and `A003E` Rice grain, parboiled. See [[process-facets]]. (2016-2018 maintenance p16 Table 7)

The six infusion beverages discouraged in 2015 Table 8, including `A03LJ`, were dismissed. Distinguish the dry material, the brewed drink and a flavoured tea. (2016-2018 maintenance p16 Table 7)

The report also added mappings to other systems. EFSA mapped FoodEx2 to legacy FoodEx via the implicit attribute `foodexOldCode`. (2016-2018 maintenance p3, p17)

EFSA performed a major revision of implicit facets and candidate-coverage notes. (2016-2018 maintenance p3, p17-19)

EFSA added LanguaL mappings to facet terms and created the non-reportable `FeedAddExpo` hierarchy to support feed-additive exposure work. (2016-2018 maintenance p3, p19)

## Why It Matters

This was the first maintenance wave to materially broaden FoodEx2 beyond the 2015 guide: improved taxonomies, improved mappings, and explicit support for downstream systems such as FoodEx legacy and LanguaL. (2016-2018 maintenance p3)

## Relevant Policy

Historical examples and older catalogue states do not override current guidance. Maintenance pages help explain current candidate coverage, term placement, and catalogue fit before a candidate is selected; see [[base-term-selection]].

## Relevant Business Rules

No single `BRxx` rule governs this historical page by itself. Use [[business-rules]] when a maintenance change affects reportability, deprecation, dismissal, hierarchy use, or facet applicability, especially `BR08`, `BR20`, `BR21`, `BR23`, and `BR24`.
