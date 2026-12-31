---
title: "FoodEx2 Overview"
select_when: >-
  The case needs the top-down mental model before coding: what a base term,
  facet, and implicit facet are, how raw commodities, derivatives, and
  composites differ, why hierarchy terms are not reported, and how the
  reporting versus exposure hierarchies shape an unfamiliar first coding
  decision.
source_tier: "mixed"
sources:
  - "EFSA Supporting Publications - 2021 -  - FoodEx2 maintenance 2020.pdf"
  - "EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf"
  - "EFSA Supporting Publications - 2018 -  - Training on FoodEx2.pdf"
  - "EFSA Supporting Publications - 2019 -  - FoodEx2 maintenance 2016‐2018.pdf"
  - "FoodEx2 codification guidance_2025_12_v3.pdf"
related:
  - "[[base-term-selection]]"
  - "[[facet-coding-rules]]"
  - "[[code-string-format]]"
  - "[[implicit-vs-explicit-facets]]"
last_updated: "2026-12-31"
---

# FoodEx2 Overview

## Purpose

FoodEx2 is a code-based food classification and description system for cross-domain food-safety reporting. It captures both classification and descriptive detail and supports linking occurrence data with food-consumption data for exposure assessment. (EFSA guidance p8-10; Training p5)

The system is language-independent: the code is stable even when names differ by language or local usage. Scope notes define what each entry covers. (EFSA guidance p8-9, p37-40)

## Core Model

A FoodEx2 code is a base term, optionally refined by facets. Three ideas carry most of the system. (EFSA guidance p19-21, p39-40)

| Element | Role |
| --- | --- |
| Base term | Reportable list term that anchors the code; a FoodEx2 code without a base term is invalid. |
| Facet descriptor | Extra detail such as ingredient, process, or production method. |
| Implicit facet | Detail already inherited by the base term and usually not re-entered by the coder. |

Coding starts from one question. Start from the question "What type of food is this?" and separate foods into raw primary commodities, derivatives, and composite foods. (EFSA guidance p14-15, p40-41; Training p5)

The answer matters because each type is built differently. The internal building logic is `part-nature -> origin facet -> further process`. For raw foods the origin is `source`, for derivatives it is `source-commodities`, and for composites it is `ingredient`. (EFSA guidance p19-20)

## Corex: Detail And Role In The Food List

`Corex` records the role/detail class of a food-list term. It is distinct from the food's nature (raw commodity, derivative or composite); a detailed term can still describe any of those natures. (EFSA guidance p24-25)

| Corex | Meaning | Coding role |
| --- | --- | --- |
| `H` | Hierarchy term | Aggregates for navigation and analysis; not a normal reporting base. |
| `C` | Core term | Minimum recommended detail for data collection; aim for this level or more specific when supported. |
| `E` | Extended term | More detail than a core term. |
| `M` | Generic term | Usually describes a nature without a defined origin; fallback when the detail is unknown or a detailed term is unavailable. |
| `P` | Non-specific term | Intermediate aggregate; can give more detail than a generic term when a core term cannot be reached. |

Check `Statef` (term type) separately. `n` means natural sources and `g` means broad or mixed. For example, MTX 17.2 lists `A0F7H` Stillwater (`n/E`) and `A03TE` Meat imitates (`g/C`) as reportable in Reporting. Check the target hierarchy and scope before use. `P` means non-specific detail. A reportable intermediate `P` can add detail beyond `M`. Discouraged legacy groups named “other” are distinct from `F26.A07XE`. (EFSA guidance p24-25, 2016-2018 maintenance p8, MTX 17.2 termType and detailLevel)

Read these roles with [[base-term-selection]]: choose the correct food type first, then the best supported detail. Distinguish unknown detail (`F26.A07XD`, `unspecified`) from a known food missing in the catalogue; the latter uses the missing-term workflow. Corex alone does not establish reportability in a particular hierarchy. (EFSA guidance p24-25; 2020 maintenance p11)

## Hierarchies

The same terms are arranged in several hierarchies, each for a different use, and a coder needs to know which one applies.

The `Master hierarchy` holds the full terminology plus implicit-facet inheritance. It has a technical role only; do not use it for coding. (EFSA guidance p27)

The `Reporting hierarchy` is the input-oriented hierarchy for choosing reportable terms with consistent detail. (EFSA guidance p14, p28)

The `Exposure hierarchy` is the output-oriented hierarchy for food-consumption and exposure work, and the preferred hierarchy for reporting consumption data; revision 2 also requires occurrence data for intake assessment to use terms present in it, while monitoring submissions are coded from their own domain hierarchy (see [[base-term-selection]]). Other domain hierarchies support pesticides, biological monitoring, veterinary residues, and botanicals. (EFSA guidance p9, p28-35)

## Coding Philosophy

Code at the most detailed level available. Narrow groups are more reusable across domains than broad aggregates. (EFSA guidance p9-10)

Do not report hierarchy terms. When source detail is missing, prefer a generic nature-based term over an aggregated hierarchy label. (EFSA guidance p21, p41)

Add only descriptors not already implicit in the base term. See [[facet-coding-rules]] and [[implicit-vs-explicit-facets]]. (EFSA guidance p9, p20, p39-40)

## Worked Examples

The sample `orange nectar` is coded `A03BG`. A valid FoodEx2 code can be only the base term when no extra detail is needed. (EFSA guidance p40)

The sample `orange nectar, calcium-fortified, sugar free, organic` is coded `A03BG#F09.A0EXH$F10.A077L$F21.A07SE`. The same base term becomes more specific through added facets. (EFSA guidance p40) The example shows the format; for light products see [[light-and-diet-products]].

For quinoa flour the historical parent `A04KS#F27.A000R` reflects the 2020 update omitting `F26.A07XE` when origin specifies the food. Also consider the narrower `A04KT#F27.A000R` for flours not separately listed. See [[missing-terms-and-generic-fallback]]. (EFSA guidance p48, Training p6, ANSES guidance p49, p80, 2020 maintenance p11)

## Reading The Sources

Wiki interpretation, not EFSA text: two habits keep the sources apart when reading any page of this wiki.

An example illustrates a rule and does not override it. The examples on this page and elsewhere orient the reader; where an example seems to differ from the general guidance on a more specific page, follow the guidance and read the example as an illustration of one case.

General FoodEx2 guidance, with the maintenance changes that apply, is separate from what one data collection requires. Check the reporting domain, the conditions and the edition before applying a reporting rule; see [[chemical-monitoring-foodex2]]. Recommendations, examples and wiki interpretations are labelled as such. A forecast is not an effective rule until the applicable edition confirms it. An unresolved conflict between sources is reported, not settled silently.

Wiki interpretation, not EFSA text: where two EFSA texts with the same scope give different rules, the later one applies, and a coding rule stated in a maintenance report counts as such a text. The page then says what the earlier text had. A later example does not by this alone replace a general rule.

## Relevant Policy

Three ideas run through this page: determine food type first, evaluate specificity within that type, and avoid hierarchy terms as coding bases. [[base-term-selection]] works them out.

## Relevant Business Rules

No single `BRxx` rule governs this overview page. When this overview leads to a concrete coding or validation question, continue with [[business-rules]] and the more specific operational pages rather than treating the overview itself as a validator rule source.
