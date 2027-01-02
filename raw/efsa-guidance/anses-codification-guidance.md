---
title: "ANSES FoodEx2 Codification Guidance"
last_updated: "2027-01-02"
select_when: >-
  The case benefits from experienced-coder conventions and common coding traps
  around base-term workflow, facet economy, missing-term fallbacks,
  mixed-product handling, and dataset-quality checks — expert guidance that
  clarifies practice without overriding catalogue data, business rules, or
  reporting obligations.
source_tier: "expert_guidance"
sources:
  - "EFSA Supporting Publications - 2021 -  - FoodEx2 maintenance 2020.pdf"
  - "FoodEx2 codification guidance_2025_12_v3.pdf"
  - "EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf"
  - "business_rules.md"
  - "EFSA Supporting Publications - 2016 -  - FoodEx2 annual maintenance 2015.pdf"
related:
  - "[[base-term-selection]]"
  - "[[facet-coding-rules]]"
  - "[[implicit-vs-explicit-facets]]"
  - "[[INGEST_WORKFLOW]]"
---

# ANSES FoodEx2 Codification Guidance

## Source Tier

This source is `expert_guidance`. Use the December 2025 ANSES guide (v3) for coding conventions, terminology, workflow and common pitfalls.

## Authority Boundary

ANSES is an experienced national user of FoodEx2, not the body that defines it. Record conflicts with EFSA guidance, catalogue scope, business rules or reporting obligations. Prefer the applicable primary source over the ANSES convention. Distinguish the behaviour of the local validator from the rule it implements.

## Ingest Use

Treat this document as a source for selective claim extraction, not as a page to summarize wholesale.

Before adding content from it to operational pages:

1. identify the exact claim and page reference
2. classify the claim as rule, convention, example, explanation, or tool instruction
3. check whether the same claim is already covered by EFSA, ChemMon, business-rule, or validator sources
4. add it as a rule only when supported by authoritative evidence
5. otherwise add it as expert guidance, a caveat, or a worked example

The retroactive source impact report is stored at [reports/source-intake/anses-codification-guidance-2025-12-v3.md](../../reports/source-intake/anses-codification-guidance-2025-12-v3.md). It records what the source added, where it overlapped with existing pages, and which risks were controlled during ingest.

## Extracted Guidance

### Base-Term Workflow

The general coding method is: choose the right base term first, then add appropriate facet descriptors. Facets preserve relevant information only when the base term alone is insufficient. (ANSES guidance p24-25)

The first decision is the food type: raw primary commodity, derivative, or composite. This is a question about the nature of the food itself, not the origin question "what is it made from?" Base-term choice is analytically important because it places the sample in a FoodEx2 family; sometimes the selected family or branch matters as much as the exact code. (ANSES guidance p25)

When raw-versus-derivative status is uncertain, check whether FoodEx2 has a processed or preserved derivative branch for the relevant raw commodity before adding `F28` to a raw base. (ANSES guidance p27-30)

Browser tree order is not always the decision order. For processed/preserved products and balanced composite dishes, use the documented top-down priority rules rather than the visual order in the catalogue browser. (ANSES guidance p30, p33)

Wiki interpretation, not EFSA text: ANSES p59 gives ingredient priority over conflicting sauce scope notes. Follow the actual scope. In MTX 17.2 `A16BR` meat sauce requires no tomato or very little. `A044C` includes sauces made by cooking tomatoes with meat. Check the recipe before classifying Bolognese. (ANSES guidance p59, EFSA guidance p18-19)

For level of detail, prefer extended terms and core terms when they fit. Non-specific and generic non-hierarchy terms are fallbacks when the detailed term is missing or the coder lacks source detail. (ANSES guidance p35)

### Facet Workflow

Implicit facets should not be reported explicitly, but they are useful evidence for deciding which explicit facet can legitimately narrow or supplement a base term. (ANSES guidance p36, p39-41)

The number of explicit facets is not theoretically capped, but only facets that better define a subgroup or materially retain source information should be added. In practice, added facets are usually few. (ANSES guidance p37-38)

`F01`, `F27`, and `F04` answer similar origin questions but depend on the selected base type: `F01` for raw commodities, `F27` for derivative source commodities and same-nature mixtures, and `F04` for composite characterising ingredients or minor later-added ingredients. (ANSES guidance p39-44, p95)

`F04 Ingredient` is not a recipe field. It should usually name one or a few characterising ingredients, flavouring ingredients, coatings, or minor added ingredients, not every recipe component. (ANSES guidance p42-43)

If a descriptor concept exists both as a process and as a qualitative product claim, the qualitative descriptor can be the better representation when the source wording is a product claim rather than a manufacturing fact. (ANSES guidance p45)

### Missing Terms

Here ANSES and the later EFSA text part ways. ANSES examples routinely include `F26.A07XE` (Other). Follow the EFSA condition in [[missing-terms-and-generic-fallback]] instead. Add Other only if the known food is missing and `F01`, `F27` or `F04` cannot specify it. Preserve missing specificity in text. (ANSES guidance p48-51, 2020 maintenance p11)

For a missing raw base term, narrow a suitable generic base with `F01` when possible. Omit Other if the source specifies the food. (ANSES guidance p48, 2020 maintenance p11)

For a missing derivative, use the nearest suitable derivative and specify the source commodity with `F27` if possible. ANSES allows an exceptional `F01` fallback, but the local validator requires a single resolved `F27` for this construction (`BR06`, `BR07`). See [[implicit-vs-explicit-facets]]. (ANSES guidance p49-50, EFSA guidance p49, 2020 maintenance p11)

For a missing composite, use similarity of use, meal position and expected main ingredients. Specify characterising ingredients with `F04` and omit Other when that identifies the food. (ANSES guidance p51, 2020 maintenance p11)

### Mixed Products

ANSES describes mixtures by how alike their components are. Same-nature mixes should normally stay on a generic raw or derivative base and list the components with multiple `F27` source-commodity descriptors. (ANSES guidance p52-53) Same-nature mixes with small amounts of different-nature ingredients can combine multiple `F27` descriptors for the main same-nature components with `F04` for the minor foreign components. (ANSES guidance p54) Balanced different-nature mixtures should move to a composite base and use `F04` for the characterising components. (ANSES guidance p55)

EFSA extends this composite treatment to a non-negligible minority of a different nature even with a clear majority. See [[ingredient-facets]]. (EFSA guidance p50)

### Special Cases And Checks

`F07` fat-content and `F11` alcohol-content are single-cardinality numeric facets. For range values, ANSES suggests using an average and the nearest available descriptor rather than adding both endpoints. Treat this as expert coding convention and verify it against the active reporting context. (ANSES guidance p58)

ANSES suggests using a general base with facets for both alternatives in an “or” description. For “goose or duck confit”, its example pairs a poultry base with two `F27` descriptors, one for goose and one for duck. This is an ANSES harmonisation convention. (ANSES guidance p58)

EFSA describes repeated `F27` values for mixtures of raw commodities or derivatives, where the components occur together. (EFSA guidance p36, p50)

Wiki interpretation, not EFSA text: a reader could mistake the two `F27` values for a mixture. Where text is available, retain “goose or duck” to show that the source gives alternatives.

Check the printed ANSES examples before copying them. Omit the trailing `$` in the milk example and avoid the contradictory `F10` descriptors in the flour example. (ANSES guidance p24, p58, p79, MTX 17.2 F10)

For dataset quality checks, ANSES recommends looking for feed/food mismatches, hierarchy terms used as bases, raw bases with derivative-creating process facets, flavour or infusion wording mismatches, `F04` on raw or derivative bases, multiple `F01` source facets on raw bases and generic processing on raw grains and then all raw commodities. Review the original description before deciding a correction. (ANSES guidance p89-92, EFSA guidance p59)

## Known Limits

The document was written for food-database interoperability and harmonised codification. It is not itself a monitoring-domain reporting specification.

The document cites MTX 15.0 as the current catalogue at the time of writing. This wiki currently tracks newer MTX and validator behaviour where available. (ANSES guidance p61)

Some ANSES examples and OCR text contain typographic or extraction noise. Use the PDF page reference and the current catalogue/validator before promoting any example into an operational rule.

The dried-by-default convention remains valid for spices and non-tea herbal infusion materials: their normally marketed dried form remains raw. Do not generalise the convention to *Camellia sinensis*, whose fresh leaves follow the raw branch and whose dried or fermented leaves follow the derivative branch. Use the candidate scope and the authoritative boundary in [[processing-status]] rather than treating any nearby dried-tea derivative as applicable to all infusion materials. (2015 maintenance p15; EFSA guidance p42-43)

## Relevant Pages

The guidance extracted here is applied in [[base-term-selection]], [[facet-coding-rules]] and [[implicit-vs-explicit-facets]]. The procedure for adding a source is in [[INGEST_WORKFLOW]].
