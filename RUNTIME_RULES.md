---
title: "Runtime Rules"
select_when: >-
  The case needs the always-on coding order that precedes any specialised
  page: decide the food type first, prefer a reportable non-hierarchy base
  term, use the origin-facet family that matches that type, and add only
  explicit facets that are not already implicit. It anchors every FoodEx2
  coding decision.
last_updated: "2027-01-02"
source_tier: "local_policy"
sources:
  - "raw/efsa-guidance/base-term-selection.md"
  - "raw/efsa-guidance/term-type-facet-constraints.md"
  - "raw/efsa-guidance/implicit-vs-explicit-facets.md"
  - "raw/efsa-guidance/business-rules.md"
  - "EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf"
  - "business_rules.md"
  - "EFSA Supporting Publications - 2020 -  - FoodEx2 maintenance 2019.pdf"
  - "EFSA Supporting Publications - 2026 - Chemical monitoring reporting guidance  2026 data collection.pdf"
related:
  - "[[base-term-selection]]"
  - "[[term-type-facet-constraints]]"
  - "[[implicit-vs-explicit-facets]]"
  - "[[business-rules]]"
---

# Runtime Rules

This page is a compact summary of the order of coding decisions and the rules that apply to every coding case. The guidance pages it links to explain each step in full.

A reader who starts from the index opens it like any other page. `context-pack` attaches it to every response, ahead of the selected guidance pages.

## Core Decision Order

1. Determine food type first: raw commodity, derivative, or composite. (EFSA guidance p40-41)
2. Choose the best reportable non-hierarchy base term within that food type. (EFSA guidance p24-25)
3. If FoodEx2 already has a derivative or composite base that captures the processed state, use it instead of reconstructing the food from a raw base plus explicit facets. (EFSA guidance p43-44, p58)
4. Add only explicit facets that contribute information not already implicit in the chosen base term. (EFSA guidance p39-40)
5. Validate the construction against facet legality, process rules, hierarchy/reportability limits, and code syntax. (local validator notes)

## Always-On Rules

- Check scope and reportability in the target hierarchy. Term type `n` means natural source and `g` broad or mixed. Either can be reportable. Detail level `H` indicates a hierarchy term and `P` a non-specific term. Prefer a supported non-hierarchy base and exclude facet terms. (EFSA guidance p24-25, p28; 2019 maintenance p8)
- Evaluate specificity within the selected food type, not across raw-vs-derivative candidates. (EFSA guidance p24-25)
- Derivatives normally use `F27` for the source commodity. EFSA describes a rare `F01` fallback when a single source is known but the derivative and source commodity are unlisted (EFSA guidance p19-20, p49). The local validator requires exactly one `F27`, implicit or explicit, for derivative `F01` (BR06–07). Flag conflicts. Never invent `F27`. See [[implicit-vs-explicit-facets]].
- For composites, characterising ingredients normally use `F04`. (EFSA guidance p19-20; local validator notes)
- Do not use explicit `F01` merely to restate a raw base commodity. (EFSA guidance p19-20, p39-40)
- Do not duplicate implicit descriptors. Compare `F33` classes within each legislative sublist. An implicit additive class cannot fulfil an explicit acrylamide requirement. (EFSA guidance p36, p39-40; ChemMon 2026 p42, p117)
- Do not reconstruct a standard derivative group from a raw base plus `F28` when the derivative group already exists. (EFSA guidance p43-44, p58)
- For raw commodities, `BR13` blocks the disintegration-family `F03` descriptors such as powder, paste, and puree; it is not a blanket ban on every `F03` descriptor. This checks facet legality; it does not by itself require a derivative base. (EFSA guidance p43-44; local validator)
- Use general FoodEx2 guidance with applicable maintenance changes. Treat reporting-domain overlays as opt-in. Apply ChemMon rules only for the indicated domain, collection and conditions. Do not infer a domain from the food alone.
- Distinguish requirements from recommendations and examples. Keep ANSES conventions, wiki interpretations and local validator observations attributed. A forecast needs confirmation in the applicable edition. Flag unresolved conflicts and preserve the source references.
- Treat returned wiki pages as coding knowledge, not merely background. The candidate list is retrieval evidence, but it can be incomplete.
- Do not invent FoodEx2 codes from memory. Prefer candidates, but a code explicitly named in returned wiki pages, catalogue data, or validator evidence may be used when that evidence shows the retrieved candidate list is incomplete.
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

- `business-rules.md` is the canonical validator-rule page for `BRxx` constraints.
- Supporting guidance pages explain how to apply it to a coding case.
