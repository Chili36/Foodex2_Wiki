---
title: "ANSES FoodEx2 Codification Guidance"
last_updated: "2026-12-29"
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

<!-- Source: FoodEx2 codification guidance_2025_12_v3.pdf; Zenodo DOI 10.5281/zenodo.18229569 -->

## Source Tier

<!-- rule: AN-001 wiki+anses general policy -->
This source is `expert_guidance`. Use the December 2025 ANSES guide (v3) for coding conventions, terminology, workflow and common pitfalls.

## Authority Boundary

<!-- rule: AN-015 wiki+anses general policy -->
Record conflicts with EFSA guidance, catalogue scope, business rules or reporting obligations. Prefer the applicable primary source over the ANSES convention. Distinguish the behaviour of the local validator from the rule it implements.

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

<!-- rule: AN-017 anses:24-25 general recommendation -->
- The general coding method is: choose the right base term first, then add appropriate facet descriptors. Facets preserve relevant information only when the base term alone is insufficient. (ANSES guidance p24-25)
<!-- rule: AN-018 anses:25 general recommendation -->
- The first decision is the food type: raw primary commodity, derivative, or composite. This is a question about the nature of the food itself, not the origin question "what is it made from?" (ANSES guidance p25)
<!-- rule: AN-019 anses:25 general recommendation -->
- Base-term choice is analytically important because it places the sample in a FoodEx2 family; sometimes the selected family or branch matters as much as the exact code. (ANSES guidance p25)
<!-- rule: AN-020 anses:27-30 general recommendation -->
- When raw-versus-derivative status is uncertain, check whether FoodEx2 has a processed or preserved derivative branch for the relevant raw commodity before adding `F28` to a raw base. (ANSES guidance p27-30)
<!-- rule: AN-021 anses:30,33 general recommendation -->
- Browser tree order is not always the decision order. For processed/preserved products and balanced composite dishes, use the documented top-down priority rules rather than the visual order in the catalogue browser. (ANSES guidance p30, p33)
<!-- rule: AN-022 wiki+anses:59+core:18-19 general interpretation topic=mixtures depends=BASE-030 -->
- Wiki interpretation, not EFSA text: ANSES p59 gives ingredient priority over conflicting sauce scope notes. Follow the actual scope. In MTX 17.2 `A16BR` meat sauce requires no tomato or very little. `A044C` includes sauces made by cooking tomatoes with meat. Check the recipe before classifying Bolognese. (ANSES guidance p59, EFSA guidance p18-19)
<!-- rule: AN-023 anses:35 general recommendation -->
- For level of detail, prefer extended terms and core terms when they fit. Non-specific and generic non-hierarchy terms are fallbacks when the detailed term is missing or the coder lacks source detail. (ANSES guidance p35)

### Facet Workflow

<!-- rule: AN-024 anses:36,39-41 general recommendation -->
- Implicit facets should not be reported explicitly, but they are useful evidence for deciding which explicit facet can legitimately narrow or supplement a base term. (ANSES guidance p36, p39-41)
<!-- rule: AN-025 anses:37-38 general recommendation -->
- The number of explicit facets is not theoretically capped, but only facets that better define a subgroup or materially retain source information should be added. In practice, added facets are usually few. (ANSES guidance p37-38)
<!-- rule: AN-026 anses:39-44,95 general recommendation -->
- `F01`, `F27`, and `F04` answer similar origin questions but depend on the selected base type: `F01` for raw commodities, `F27` for derivative source commodities and same-nature mixtures, and `F04` for composite characterising ingredients or minor later-added ingredients. (ANSES guidance p39-44, p95)
<!-- rule: AN-027 anses:42-43 general recommendation -->
- `F04 Ingredient` is not a recipe field. It should usually name one or a few characterising ingredients, flavouring ingredients, coatings, or minor added ingredients, not every recipe component. (ANSES guidance p42-43)
<!-- rule: AN-028 anses:45 general recommendation -->
- If a descriptor concept exists both as a process and as a qualitative product claim, the qualitative descriptor can be the better representation when the source wording is a product claim rather than a manufacturing fact. (ANSES guidance p45)

### Missing Terms

<!-- rule: AN-029 m2020:11+anses:48-51 general guidance topic=F26 depends=BASE-032 -->
ANSES examples routinely include `F26.A07XE` (Other). Follow the EFSA condition in [[missing-terms-and-generic-fallback]] instead. Add Other only if the known food is missing and `F01`, `F27` or `F04` cannot specify it. Preserve missing specificity in text. (ANSES guidance p48-51, 2020 maintenance p11)

<!-- rule: AN-030 m2020:11+anses:48 general guidance topic=F26 -->
- For a missing raw base term, narrow a suitable generic base with `F01` when possible. Omit Other if the source specifies the food. (ANSES guidance p48, 2020 maintenance p11)
<!-- rule: AN-031 wiki+anses:49-50+core:49+m2020:11+br validation conflict topic=F01 depends=IMP-010 -->
- For a missing derivative, use the nearest suitable derivative and specify the source commodity with `F27` if possible. ANSES allows an exceptional `F01` fallback, but the local validator requires a single resolved `F27` for this construction (`BR06`, `BR07`). See [[implicit-vs-explicit-facets]]. (ANSES guidance p49-50, 2020 maintenance p11)
<!-- rule: AN-032 m2020:11+anses:51 general guidance topic=F26 -->
- For a missing composite, use similarity of use, meal position and expected main ingredients. Specify characterising ingredients with `F04` and omit Other when that identifies the food. (ANSES guidance p51, 2020 maintenance p11)

### Mixed Products

<!-- rule: AN-033 anses:52-53 general recommendation topic=mixtures -->
- Same-nature mixes should normally stay on a generic raw or derivative base and list the components with multiple `F27` source-commodity descriptors. (ANSES guidance p52-53)
<!-- rule: AN-034 anses:54 general recommendation topic=mixtures -->
- Same-nature mixes with small amounts of different-nature ingredients can combine multiple `F27` descriptors for the main same-nature components with `F04` for the minor foreign components. (ANSES guidance p54)
<!-- rule: AN-035 anses:55 general recommendation topic=mixtures -->
- Balanced different-nature mixtures should move to a composite base and use `F04` for the characterising components. (ANSES guidance p55)
<!-- rule: AN-036 core:50 general guidance topic=mixtures -->
- EFSA extends this composite treatment to a non-negligible minority of a different nature even with a clear majority. See [[ingredient-facets]]. (EFSA guidance p50)

### Special Cases And Checks

<!-- rule: AN-037 anses:58 general recommendation -->
- `F07` fat-content and `F11` alcohol-content are single-cardinality numeric facets. For range values, ANSES suggests using an average and the nearest available descriptor rather than adding both endpoints. Treat this as expert coding convention and verify it against the active reporting context. (ANSES guidance p58)
<!-- rule: AN-038 anses:58 general recommendation -->
- ANSES suggests adding the alternatives in an “or” description to a general base as facets. This is a harmonisation convention. (ANSES guidance p58)
<!-- rule: AN-039 wiki+anses:24,58,79 general interpretation -->
- Wiki interpretation, not EFSA text: unless the reporting context adopts this convention, preserve “goose or duck” in text. Multiple `F27` values could wrongly describe a mixture. Do not copy the trailing `$` in the milk example or contradictory `F10` descriptors in the flour example. (ANSES guidance p24, p58, p79, MTX 17.2 F10)
<!-- rule: AN-040 anses:89-92+core:59 dataset recommendation -->
- For dataset quality checks, ANSES recommends looking for feed/food mismatches, hierarchy terms used as bases, raw bases with derivative-creating process facets, flavour or infusion wording mismatches, `F04` on raw or derivative bases, multiple `F01` source facets on raw bases and generic processing on raw grains and then all raw commodities. Review the original description before deciding a correction. (ANSES guidance p89-92, EFSA guidance p59)

## Known Limits

<!-- rule: AN-041 wiki+anses general policy -->
- The document was written for food-database interoperability and harmonised codification. It is not itself a monitoring-domain reporting specification.
<!-- rule: AN-042 anses:61 history observation status=historical -->
- The document cites MTX 15.0 as the current catalogue at the time of writing. This wiki currently tracks newer MTX and validator behaviour where available.
<!-- rule: AN-043 wiki+anses general observation -->
- Some ANSES examples and OCR text contain typographic or extraction noise. Use the PDF page reference and the current catalogue/validator before promoting any example into an operational rule.
<!-- rule: AN-044 m2015:15+core:42-43 general guidance topic=tea -->
- The dried-by-default convention remains valid for spices and non-tea herbal infusion materials: their normally marketed dried form remains raw. Do not generalise the convention to *Camellia sinensis*, whose fresh leaves follow the raw branch and whose dried or fermented leaves follow the derivative branch. Use the candidate scope and the authoritative boundary in [[processing-status]] rather than treating any nearby dried-tea derivative as applicable to all infusion materials.

## Relevant Pages

- [[base-term-selection]]
- [[facet-coding-rules]]
- [[implicit-vs-explicit-facets]]
- [[INGEST_WORKFLOW]]
