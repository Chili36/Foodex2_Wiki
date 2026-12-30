---
title: "FoodEx2 Maintenance 2023"
source_tier: "authoritative_rule"
sources:
  - "EFSA Supporting Publications - 2024 -  - FoodEx2 maintenance 2023.pdf"
related:
  - "[[maintenance-history]]"
  - "[[maintenance-2022]]"
  - "[[maintenance-2024]]"
last_updated: "2026-12-29"
---

# Maintenance 2023

<!-- Source: EFSA Supporting Publications - 2024 -  - FoodEx2 maintenance 2023.pdf p3-4, p13-19 -->
## Summary

<!-- rule: MA2023-001 m2023:3-4 history change status=historical -->
- EFSA added 306 new terms in 2023 for One Health surveillance, avian influenza, chemical monitoring, botanicals, additives/flavourings, and FAO/WHO GIFT requests. (2023 maintenance p3-4)
<!-- rule: MA2023-002 m2023:3,16 history change status=historical -->
- A new facet hierarchy, `F34 Host-sampled`, was introduced. Two new implicit attributes, `VectorNetCode` and `ADDFOODCode`, were also created. (2023 maintenance p3, p16)
<!-- rule: MA2023-003 m2023:9,16 history change status=historical -->
- F34 identifies the host to which the sampled vector was attached. See [[animal-sampling-facets]]. (2023 maintenance p9, p16)
<!-- rule: MA2023-004 m2023:16 history change status=historical -->
- F21 gained `A18YP` for another production method outside the available descriptors. (2023 maintenance p16)
<!-- rule: MA2023-005 m2023:3 history change status=historical -->
- For additives/flavourings monitoring, implicit legislative mapping was updated for 1988 terms. (2023 maintenance p3)

## Structural Changes

<!-- rule: MA2023-006 m2023:3 history change status=historical -->
- Botanicals underwent a major revision: 97 new terms and 193 updates. (2023 maintenance p3)
<!-- rule: MA2023-007 m2023:4,13 history change status=historical -->
- The Exposure hierarchy was reconstructed to 22 top-level groups, including a separate group for amphibians, reptiles, and terrestrial invertebrates. (2023 maintenance p4, p13)
<!-- rule: MA2023-008 m2023:4 history change status=historical -->
- 4 terms were deprecated and 42 dismissed as redundant, duplicated, or unsuitable for the data used. (2023 maintenance p4)

## Release Context

<!-- rule: MA2023-009 m2023:4 history change status=historical -->
- Covers MTX 14.1, 14.2, 14.3, 14.4 and the January 2024 major release MTX 15.0. (2023 maintenance p4)

## Relevant Policy

- [[policy-contract]] `C05` applies directly: historical examples and older catalogue states do not override higher-priority current policy rules.
- [[policy-contract]] `C09` matters here as well: maintenance pages help explain current candidate coverage, term placement, and catalogue fit before a candidate is selected.

## Relevant Business Rules

- No single `BRxx` rule governs this historical page by itself.
- Use [[business-rules]] when a maintenance change affects reportability, deprecation, dismissal, hierarchy use, or facet applicability, especially `BR08`, `BR20`, `BR21`, `BR23`, and `BR24`.
