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
last_updated: "2026-12-31"
---

# Maintenance 2015

## Summary

This was the first post-revision-2 maintenance cycle. EFSA added 271 new terms across hierarchies and facets. EFSA also clarified or expanded scopes, dismissed 3 duplicate terms, discouraged use of 9 inconsistent terms, and adjusted applicability and parent-child relationships. (2015 maintenance p3)

A targeted revision aligned tea and herbal/fruit infusion sections with Regulation (EC) No 396/2005 and the THIE tea guidelines. (2015 maintenance p3, p15-17)

## Tea And Herbal-Infusion Boundary

FoodEx2 normally treats a fresh plant product as raw and its dried form as a derivative. The marketed-dry exception instead treats spices and herbal infusion materials as raw commodities regardless of drying, because their fresh forms are rarely marketed in Europe. (2015 maintenance p15; EFSA revision 2 p42-43)

The 2015 maintenance retained that exception for spices and herbal infusion materials but removed *Camellia sinensis* from it. Fresh *Camellia sinensis* leaves became raw commodity `A16GV`; dried or fermented tea leaves follow the standard derivative path. (2015 maintenance p15)

`A04KK` was clarified as dried or fermented tea leaves from *Camellia sinensis*. It is not a general derivative base for non-tea herbal infusion materials. (2015 maintenance p13, p15)

A source commodity can exist solely for origin coding. The MTX 17.2 check found `A16GV` in Master and F27 only. Check membership in the intended hierarchy before using a base. See [[processing-status]]. (2015 maintenance p13, p15)

This boundary concerns dry material. A brewed infusion beverage and an herbal extract are separate product types and must not be collapsed into the dry-material base. (2015 maintenance p15-16)

Two smaller changes from the same report affect everyday coding. For a prepared vegetable soup mix or a specific roasted flour mixture, check whether a composite such as `A16GB` or `A16GM` covers the product. (2015 maintenance p7-9)

Prepared food described as ready to eat can use F10 in consumption data. Keep intended use for microbiological reporting distinct. See [[facet-coding-rules]]. (2015 maintenance p18)

The Process facet gained `A16ES` Cold smoking and `A16ET` Hot smoking, and `A06TK` Smoke flavour was added there under `A07JV` Smoking. In MTX 17.2 `A06TK` is no longer reportable in the Process hierarchy. See [[process-facets]]. (2015 maintenance p11, p18; MTX 17.2)

## Why It Matters

Term inventory and placement changed almost immediately after revision 2, even though the underlying logic stayed stable. (2015 maintenance p3)

Some apparent base terms were found inconsistent with system logic and should be replaced by a raw term plus process facet pattern. This is a separate issue from the marketed-dry exception above. (2015 maintenance p17-18)

`A011P` Potato boiled was one of them: boiled potatoes are `A00ZT#F28.A07GL`. See [[process-facets]]. (2015 maintenance p17)

## Release Context

Maintenance window: 2015. Published as EFSA Supporting Publication 2016:EN-1049. (2015 maintenance p1-4)

## Relevant Policy

Historical examples and older catalogue states do not override current guidance. Maintenance pages help explain current candidate coverage, term placement, and catalogue fit before a candidate is selected; see [[base-term-selection]].

## Relevant Business Rules

No single `BRxx` rule governs this historical page by itself. Use [[business-rules]] when a maintenance change affects reportability, deprecation, dismissal, hierarchy use, or facet applicability, especially `BR08`, `BR20`, `BR21`, `BR23`, and `BR24`.
