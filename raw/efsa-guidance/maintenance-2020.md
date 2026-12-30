---
title: "FoodEx2 Maintenance 2020"
source_tier: "authoritative_rule"
sources:
  - "EFSA Supporting Publications - 2021 -  - FoodEx2 maintenance 2020.pdf"
  - "business_rules.md"
related:
  - "[[maintenance-history]]"
  - "[[maintenance-2019]]"
  - "[[maintenance-2021]]"
  - "[[base-term-selection]]"
last_updated: "2026-12-29"
---

# Maintenance 2020

<!-- Source: EFSA Supporting Publications - 2021 -  - FoodEx2 maintenance 2020.pdf p3, p6-16 -->
## Summary

<!-- rule: MA2020-001 m2020:3 history change status=historical -->
- EFSA added 108 new terms in 2020. Major additions served MUST-B honey bees, avian-influenza birds, SIGMA age classes, scallop-part coding, botanicals, and OpenFoodTox. (2020 maintenance p3)
<!-- rule: MA2020-002 m2020:3 history change status=historical -->
- 80 terms were dismissed in some hierarchies, and 40 were deprecated in total. Term type changed for 6 codes and detail level changed for 10 codes. (2020 maintenance p3)
<!-- rule: MA2020-003 m2020:3 history change status=historical -->
- Implicit facets and hierarchy relationships were updated to stay consistent with FoodEx2 logic. (2020 maintenance p3)

## Dismissal Versus Deprecation

<!-- rule: MA2020-004 m2020:3+br history definition status=historical -->
The source distinguishes dismissal (non-reportable in one or more hierarchies but still reportable in others) from deprecation (non-reportable in all hierarchies). These definitions are in the page-3 footnotes. Use current hierarchy/reportability data when coding, and retain the blocking validator behavior explained in [[business-rules]]; a historical definition is not permission to bypass BR21.

## Project-Driven Changes

<!-- rule: MA2020-005 m2020:10 history change status=historical -->
- The F31 age branch under `A18GA` from embryo to adult is reserved for SIGMA. Distinguish these ages from post-mortem classes and later bird-specific ages. (2020 maintenance p10)
<!-- rule: MA2020-006 m2020:3 history change status=historical -->
- `F20 Part-consumed-analysed` gained scallop descriptors for marine-biotoxin work. (2020 maintenance p3)
<!-- rule: MA2020-007 m2020:4,10-11 history change status=historical -->
- The Exposure hierarchy was revised for Regulation (EU) 609/2013 alignment. The section Food for sporting people was dismissed; [[base-term-selection]] lists the replacements. (2020 maintenance p4, p10-11)
<!-- rule: MA2020-008 m2020:7,13-16 history change status=historical -->
- Of 80 dismissals, 74 affected Exposure, including sweetening and fortifying agents. The six Reporting dismissals were environmental materials such as dust and boot swabs, still available as F02 descriptors. `A01QD` lost eligibility in Exposure alone. Check each hierarchy separately. (2020 maintenance p7, p13-16)
<!-- rule: MA2020-009 m2020:12 history change status=historical -->
- `A013T` Other pulses (e) was deprecated. Use the missing-term procedure below if needed. (2020 maintenance p12 Table 4)
<!-- rule: MA2020-010 m2020:8 history change status=historical -->
- The implicit F27 on the simple composite `A03QY` was replaced by F04. See [[pesticides-foodex2]]. (2020 maintenance p8 Table 2)

## Coding Rule For Terms That Are Not Listed

<!-- rule: MA2020-011 m2020:11,13 history change status=historical -->
- Start from the parent term and describe the food with `F01`, `F27` or `F04`, by term type. `F26.A07XE` (`other`) is added only when these facets cannot specify the food. This condition is not in the 2015 guidance and is the rule to follow; see [[missing-terms-and-generic-fallback]]. (2020 maintenance p11, p13)

## Release Context

<!-- rule: MA2020-012 m2020:3 history change status=historical -->
- Covers MTX 11.1, 11.2 and the January 2021 major release MTX 12.0. (2020 maintenance p3)

## Relevant Policy

- [[policy-contract]] `C05` applies directly: historical examples and older catalogue states do not override higher-priority current policy rules.
- [[policy-contract]] `C09` matters here as well: maintenance pages help explain current candidate coverage, term placement, and catalogue fit before a candidate is selected.

## Relevant Business Rules

- No single `BRxx` rule governs this historical page by itself.
- Use [[business-rules]] when a maintenance change affects reportability, deprecation, dismissal, hierarchy use, or facet applicability, especially `BR08`, `BR20`, `BR21`, `BR23`, and `BR24`.
