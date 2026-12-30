---
title: "FoodEx2 Maintenance 2019"
source_tier: "authoritative_rule"
sources:
  - "EFSA Supporting Publications - 2020 -  - FoodEx2 maintenance 2019.pdf"
related:
  - "[[maintenance-history]]"
  - "[[maintenance-2016-2018]]"
  - "[[maintenance-2020]]"
last_updated: "2026-12-30"
---

# Maintenance 2019

## Summary

EFSA added 587 new terms in 2019, many of them for avian-influenza bird species. Existing terms were renamed or enriched with aliases and attributes; 2 terms were dismissed in some hierarchies, 2 deprecated as duplicates, and 1 deprecated for regulatory alignment. Implicit facets were updated and some term types or hierarchy positions were changed for better parent-child logic. (2019 maintenance p3)

## Feed And Domain Changes

The Feed hierarchy was heavily revised against the latest Catalogue of Feed Materials. (2019 maintenance p3, p9-11)

New implicit attributes were added for feed provenance and mapping: `EUFeedReg`, OECD feed classification links, and IFN codes. (2019 maintenance p3)

`F23 Target-consumer` was amended for more detailed feed-consumer classification. (2019 maintenance p3, p11) A known more precise feed target may replace the broader implicit target. The target differs from the source animal. (2019 maintenance p13)

Black and green tea flavours changed from `A06VG` and `A06VH` to `A06KV` and `A06PD`, respectively. These are flavour descriptors. (2019 maintenance p16 Table 7)

`A03QY` became a simple composite. The implicit origin was subsequently revised in [[maintenance-2020]]. (2019 maintenance p8 Table 2)

## Production Method Changes

`F21.A07RY` is no longer implicit in `A01TF` Wild goose fresh meat and is added explicitly when the animal was wild, gathered or hunted. (2019 maintenance p14)

`F21.A0C6Y` was renamed Conventional (non-organic) production, and `F21.A18FG` Extensive (non-intensive) production was added. See [[production-method-facets]]. (2019 maintenance p15-16)

## Release Context

Covers MTX 10.1, 10.2, 10.3 and the January 2020 major release MTX 11.0. (2019 maintenance p3, p5)

## Relevant Policy

[[policy-contract]] `C05` applies directly: historical examples and older catalogue states do not override higher-priority current policy rules. [[policy-contract]] `C09` matters here as well: maintenance pages help explain current candidate coverage, term placement, and catalogue fit before a candidate is selected.

## Relevant Business Rules

No single `BRxx` rule governs this historical page by itself. Use [[business-rules]] when a maintenance change affects reportability, deprecation, dismissal, hierarchy use, or facet applicability, especially `BR08`, `BR20`, `BR21`, `BR23`, and `BR24`.
