---
title: "FoodEx2 Maintenance 2015"
source_tier: "authoritative_rule"
sources:
  - "EFSA Supporting Publications - 2016 -  - FoodEx2 annual maintenance 2015.pdf"
  - "EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf"
related:
  - "[[maintenance-history]]"
  - "[[foodex2-overview]]"
  - "[[base-term-selection]]"
  - "[[process-facets]]"
last_updated: "2026-12-28"
---

# Maintenance 2015

<!-- Source: EFSA Supporting Publications - 2016 -  - FoodEx2 annual maintenance 2015.pdf p3, p7-20 -->
## Summary

<!-- rule: MA2015-001 m2015:3 history change status=historical -->
- First post-revision-2 maintenance cycle. EFSA added 271 new terms across hierarchies and facets. (2015 maintenance p3)
<!-- rule: MA2015-002 m2015:3 history change status=historical -->
- EFSA also clarified or expanded scopes, dismissed 3 duplicate terms, discouraged use of 9 inconsistent terms, and adjusted applicability and parent-child relationships. (2015 maintenance p3)
<!-- rule: MA2015-003 m2015:3,15-17 history change status=historical -->
- A targeted revision aligned tea and herbal/fruit infusion sections with Regulation (EC) No 396/2005 and the THIE tea guidelines. (2015 maintenance p3, p15-17)

## Tea And Herbal-Infusion Boundary

<!-- rule: MA2015-004 m2015:15+core:42-43 history change status=historical -->
- FoodEx2 normally treats a fresh plant product as raw and its dried form as a derivative. The marketed-dry exception instead treats spices and herbal infusion materials as raw commodities regardless of drying, because their fresh forms are rarely marketed in Europe. (2015 maintenance p15; EFSA revision 2 p42-43)
<!-- rule: MA2015-005 m2015:15 history change status=historical -->
- The 2015 maintenance retained that exception for spices and herbal infusion materials but removed *Camellia sinensis* from it. Fresh *Camellia sinensis* leaves became raw commodity `A16GV`; dried or fermented tea leaves follow the standard derivative path. (2015 maintenance p15)
<!-- rule: MA2015-006 wiki+m2015:13,15 history observation status=historical -->
- A source commodity can exist solely for origin coding. The MTX 17.2 check found `A16GV` in Master and F27 only. Check membership in the intended hierarchy before using a base. See [[base-term-selection]].
<!-- rule: MA2015-007 m2015:13,15 history change status=historical -->
- `A04KK` was clarified as dried or fermented tea leaves from *Camellia sinensis*. It is not a general derivative base for non-tea herbal infusion materials. (2015 maintenance p13, p15)
<!-- rule: MA2015-008 m2015:15-16 history change status=historical -->
- This boundary concerns dry material. A brewed infusion beverage and an herbal extract are separate product types and must not be collapsed into the dry-material base. (2015 maintenance p15-16)

<!-- rule: MA2015-009 m2015:7-9 history change status=historical -->
- For a prepared vegetable soup mix or a specific roasted flour mixture, check whether a composite such as `A16GB` or `A16GM` covers the product. (2015 maintenance p7-9)
<!-- rule: MA2015-010 m2015:18 history change status=historical -->
- Prepared food described as ready to eat can use F10 in consumption data. Keep intended use for microbiological reporting distinct. See [[facet-coding-rules]]. (2015 maintenance p18)
## Why It Matters

<!-- rule: MA2015-011 wiki+m2015:3 history interpretation status=historical -->
- Term inventory and placement changed almost immediately after revision 2, even though the underlying logic stayed stable.
<!-- rule: MA2015-012 m2015:17-18 history change status=historical -->
- Some apparent base terms were found inconsistent with system logic and should be replaced by a raw term plus process facet pattern. This is a separate issue from the marketed-dry exception above. (2015 maintenance p17-18)
<!-- rule: MA2015-013 m2015:17 history change status=historical -->
- `A011P` Potato boiled was one of them: boiled potatoes are `A00ZT#F28.A07GL`. See [[process-facets]]. (2015 maintenance p17)

## Release Context

<!-- rule: MA2015-014 m2015:1 history change status=historical -->
- Maintenance window: 2015.
<!-- rule: MA2015-015 m2015:1-4 history change status=historical -->
- Published as EFSA Supporting Publication 2016:EN-1049. (2015 maintenance p1-4)

## Relevant Policy

- [[policy-contract]] `C05` applies directly: historical examples and older catalogue states do not override higher-priority current policy rules.
- [[policy-contract]] `C09` matters here as well: maintenance pages help explain current candidate coverage, term placement, and catalogue fit before a candidate is selected.

## Relevant Business Rules

- No single `BRxx` rule governs this historical page by itself.
- Use [[business-rules]] when a maintenance change affects reportability, deprecation, dismissal, hierarchy use, or facet applicability, especially `BR08`, `BR20`, `BR21`, `BR23`, and `BR24`.
