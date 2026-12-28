---
title: "FoodEx2 Maintenance 2024"
source_tier: "authoritative_rule"
sources:
  - "EFSA Supporting Publications - 2025 -  - FoodEx2 maintenance 2024.pdf"
  - "EFSA Supporting Publications - 2026 -  - FoodEx2 maintenance 2025.pdf"
related:
  - "[[maintenance-history]]"
  - "[[maintenance-2023]]"
  - "[[facet-coding-rules]]"
last_updated: "2026-12-28"
---

# Maintenance 2024

<!-- Source: EFSA Supporting Publications - 2025 -  - FoodEx2 maintenance 2024.pdf p3-5, p15-20 -->
## Summary

<!-- rule: MA2024-001 m2024:3,20 history conflict status=historical -->
- The summary reports 1,094 additions, while the conclusion reports 1,112. The supporting change spreadsheet is needed to reconcile the counts. (2024 maintenance p3, p20)
<!-- rule: MA2024-002 m2024:3 history change status=historical -->
- Legislative mapping work continued in `F33 Legislative-classes`, and a new F33 category was introduced for VMPR and VMPR National Control Plan reporting. (2024 maintenance p3)
<!-- rule: MA2024-003 m2024:3,15-16 history change status=historical -->
- The `VetDrugRes` hierarchy was substantially revised so its top level now mirrors food, feed, and non-food sections. (2024 maintenance p3, p15-16)

## Why This Is Important

<!-- rule: MA2024-004 m2024:15-16 history change status=historical -->
- The `VetDrugRes` hierarchy reorganisation changes how VMPR-related reporting is structured and mapped, not just term count.
<!-- rule: MA2024-005 m2024:3 history change status=historical -->
- The bird section in `F01 Source` was revised again; avian-taxonomy support remains a recurring maintenance theme. (2024 maintenance p3)
<!-- rule: MA2024-006 m2024:19 history change status=historical -->
- Table 5 deprecates dry soya `A0DCH` in favour of `A015P` Soyabeans (oilseed). See [[base-term-selection]]. (2024 maintenance p19)
<!-- rule: MA2024-007 m2024:18-19 history change status=historical -->
- Table 3 lists the VMPR parent `A1ANN` and 15 children. Select a specific child when required. See [[vmpr-foodex2]]. (2024 maintenance p18-19)
<!-- rule: MA2024-008 m2024:17 history change status=historical -->
- F23 gained reptile and insect feed targets (`A1A8B`, `A1A8C`). F02 gained kidney fat (`A1A8D`), distinct from kidney. (2024 maintenance p17)
<!-- rule: MA2024-009 m2024:18+m2025:15 history change status=historical -->
- Two bird sampling phases for Salmonella differ from the ages for chemical monitoring added in [[maintenance-2025]]. (2024 maintenance p18)

## Release Context

<!-- rule: MA2024-010 m2024:4 history change status=historical -->
- Covers MTX 15.1, 15.2, 15.3 and the January 2025 major release MTX 16.0. (2024 maintenance p4)

## Relevant Policy

- [[policy-contract]] `C05` applies directly: historical examples and older catalogue states do not override higher-priority current policy rules.
- [[policy-contract]] `C09` matters here as well: maintenance pages help explain current candidate coverage, term placement, and catalogue fit before a candidate is selected.

## Relevant Business Rules

- No single `BRxx` rule governs this historical page by itself.
- Use [[business-rules]] when a maintenance change affects reportability, deprecation, dismissal, hierarchy use, or facet applicability, especially `BR08`, `BR20`, `BR21`, `BR23`, and `BR24`.
