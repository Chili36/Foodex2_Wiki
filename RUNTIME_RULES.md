---
title: "Runtime Rules"
select_when: >-
  The case needs the always-on coding order that precedes any specialised
  page: decide the food type first, prefer a reportable non-hierarchy base
  term, use the origin-facet family that matches that type, and add only
  explicit facets that are not already implicit. It anchors every FoodEx2
  coding decision.
last_updated: "2026-12-28"
source_tier: "local_policy"
sources:
  - "raw/efsa-guidance/policy-contract.md"
  - "raw/efsa-guidance/base-term-selection.md"
  - "raw/efsa-guidance/term-type-facet-constraints.md"
  - "raw/efsa-guidance/implicit-vs-explicit-facets.md"
  - "raw/efsa-guidance/business-rules.md"
  - "EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf"
  - "business_rules.md"
  - "EFSA Supporting Publications - 2020 -  - FoodEx2 maintenance 2019.pdf"
  - "EFSA Supporting Publications - 2026 - Chemical monitoring reporting guidance  2026 data collection.pdf"
related:
  - "[[policy-contract]]"
  - "[[base-term-selection]]"
  - "[[term-type-facet-constraints]]"
  - "[[implicit-vs-explicit-facets]]"
  - "[[business-rules]]"
---

# Runtime Rules

This is the compact prompt-facing rules file for `context-pack`.

Use it as the always-on runtime layer before the supporting guidance pages.

## Core Decision Order

<!-- rule: RT-001 wiki+core:40-41 general policy depends=POL-001 -->
1. Determine food type first: raw commodity, derivative, or composite.
<!-- rule: RT-002 wiki+core:24-25 general policy depends=POL-006 -->
2. Choose the best reportable non-hierarchy base term within that food type.
<!-- rule: RT-003 wiki+core:43-44,58 general policy depends=POL-003 -->
3. If FoodEx2 already has a derivative or composite base that captures the processed state, use it instead of reconstructing the food from a raw base plus explicit facets.
<!-- rule: RT-004 wiki+core:39-40 general policy depends=POL-008 -->
4. Add only explicit facets that contribute information not already implicit in the chosen base term.
<!-- rule: RT-005 wiki+br validation policy depends=POL-015 -->
5. Validate the construction against facet legality, process rules, hierarchy/reportability limits, and code syntax.

## Always-On Rules

<!-- rule: RT-006 wiki+core:24-25,28+m2019:8 general policy depends=POL-006,TYPE-004 -->
- Check scope and reportability in the target hierarchy. Term type `n` means natural source and `g` broad or mixed. Either can be reportable. Detail level `H` indicates a hierarchy term and `P` a non-specific term. Prefer a supported non-hierarchy base and exclude facet terms.
<!-- rule: RT-007 wiki+core:24-25 general policy depends=POL-002 -->
- Evaluate specificity within the selected food type, not across raw-vs-derivative candidates.
<!-- rule: RT-008 wiki+core:19-20+br general policy depends=POL-019 -->
- Derivatives use `F27` for the source commodity. Additional `F01` needs exactly one `F27`, implicit or explicit (BR06–07).
<!-- rule: RT-009 wiki+core:19-20+br general policy depends=POL-020 -->
- For composites, characterising ingredients normally use `F04`.
<!-- rule: RT-010 wiki+core:19-20,39-40 general policy depends=POL-021 -->
- Do not use explicit `F01` merely to restate a raw base commodity.
<!-- rule: RT-011 wiki+core:36,39-40+cm2026:42,117 general policy depends=POL-024,POL-033 -->
- Do not duplicate implicit descriptors. Compare `F33` classes within each legislative sublist. An implicit additive class cannot fulfil an explicit acrylamide requirement.
<!-- rule: RT-012 wiki+core:43-44,58 general policy depends=POL-003 -->
- Do not reconstruct a standard derivative group from a raw base plus `F28` when the derivative group already exists.
<!-- rule: RT-013 wiki+observed+core:43-44 validation policy depends=TYPE-007 -->
- For raw commodities, `BR13` blocks the disintegration-family `F03` descriptors such as powder, paste, and puree; it is not a blanket ban on every `F03` descriptor. This checks facet legality; it does not by itself require a derivative base.
<!-- rule: RT-014 wiki general policy depends=POL-010 -->
- Use general FoodEx2 guidance with applicable maintenance changes. Treat reporting-domain overlays as opt-in. Apply ChemMon rules only for the indicated domain, collection and conditions. Do not infer a domain from the food alone.
<!-- rule: RT-015 wiki general policy depends=POL-010 -->
- Distinguish requirements from recommendations and examples. Keep ANSES conventions, wiki interpretations and local validator observations attributed. A forecast needs confirmation in the applicable edition. Flag unresolved conflicts and preserve the source references.
<!-- rule: RT-016 wiki retrieval policy -->
- Treat returned wiki pages as coding knowledge, not merely background. The candidate list is retrieval evidence, but it can be incomplete.
<!-- rule: RT-017 wiki retrieval policy -->
- Do not invent FoodEx2 codes from memory. Prefer candidates, but a code explicitly named in returned wiki pages, catalogue data, or validator evidence may be used when that evidence shows the retrieved candidate list is incomplete.
<!-- rule: RT-018 wiki retrieval policy -->
- If the wiki establishes a required base or facet concept but no explicit code is present in candidates or returned evidence, mark the candidate set incomplete instead of forcing a misleading near-match.

## Supporting Pages By Signal

- Base-term choice or mixed term types: `base-term-selection.md`
- Raw-vs-derivative or facet legality questions: `term-type-facet-constraints.md`
- Implicit vs explicit detail: `implicit-vs-explicit-facets.md`
- Processing: `process-facets.md` and `process-validation-rules.md`
- Ingredients or composites: `ingredient-facets.md`
- Packaging: `packaging-facets.md`
- Reporting-domain overlays are conditional. Use them only when the domain is explicit or the candidate set is domain-filtered: `pesticides-foodex2.md`, `contaminants-foodex2.md`, `vmpr-foodex2.md`, `additives-flavourings-foodex2.md`, and `domain-specific-validation.md`

## Authority

- `policy-contract.md` is the richer execution-order page.
- `business-rules.md` is the canonical validator-rule page for `BRxx` constraints.
- Supporting guidance pages explain how to apply those authorities to a coding case.
