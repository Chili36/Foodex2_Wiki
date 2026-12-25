---
title: "Ingredient Facets"
select_when: >-
  The case codes a composite dish, a mixture, or a food with added components
  — characterising ingredients, flavourings, coatings, or fillings — and must
  decide which ingredient descriptors to state and when ingredient facets
  apply rather than constitutive-source ones.
sources:
  - "EFSA Supporting Publications - 2026 - Chemical monitoring reporting guidance  2026 data collection.pdf"
  - "EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf"
  - "EFSA Supporting Publications - 2018 -  - Training on FoodEx2.pdf"
  - "FoodEx2 codification guidance_2025_12_v3.pdf"
related:
  - "[[facet-coding-rules]]"
  - "[[base-term-selection]]"
  - "[[implicit-vs-explicit-facets]]"
last_updated: "2026-12-24"
---

# Ingredient Facets

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf p19-20, p23, p45, p56, p58-59; EFSA Supporting Publications - 2018 -  - Training on FoodEx2.pdf p5-6 -->
## Core Rule

- `F04 Ingredient` is the origin facet for composite foods. Use it to name the characterising ingredient or ingredients that distinguish one composite product from another. The composite-vs-derivative choice still comes first in [[base-term-selection]]. (EFSA guidance p19-20, p56; Training p5)
- It is not a full recipe field. Only one or a few ingredient descriptors are expected, not every component. Recipes belong in an external database if needed, and the same "few facets, high signal" rule is summarized in [[facet-coding-rules]]. (EFSA guidance p56)
- When the ingredient is used mainly for flavour identity, code it as the raw commodity term for consistency. (EFSA guidance p56)
- A flavoured product can be flavoured with a food ingredient (strawberries), with a regulated flavouring (strawberry flavour), or with both. Name all ingredients that contribute to the characterising flavour with `F04`; if information is limited, name at least the food ingredient. Use a flavouring descriptor on its own only when no food ingredient contributes to the flavour, as in some soft drinks and some yoghurts. (EFSA guidance p58-59)
- Wiki interpretation, not EFSA text: a product that gets its flavour from an added food can take a flavoured base term. Check the scope notes, since a plain term may exclude added ingredients.
- On raw commodities and derivatives, `F04` is only for minor ingredients: added in very small proportions, mostly for flavouring or decoration, and not changing the nature of the food. If a specific group already covers the product, use that group as the base term. Where none exists, examples of a raw or derivative base with a minor `F04` ingredient are salted, sweetened or chocolate-coated nuts, meat or fish prepared with some oil or spices, cheese, oil or butter with herbs, and flour with seeds. (EFSA guidance p23, Table 10; p59)
- On derivative base terms, use `F04` for minor added ingredients that characterise or flavour the product, not for the constitutive source of the derivative itself. Ask: was the food obtained from that commodity, or was the commodity added later? This is the same origin-chain distinction described in [[implicit-vs-explicit-facets]] and constrained in [[term-type-facet-constraints]]. (EFSA guidance p19-20, p56)

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf p45, p49-50, p56; EFSA Supporting Publications - 2018 -  - Training on FoodEx2.pdf p6 -->
## Common Combinations

| Situation | Base term | Added facets |
| --- | --- | --- |
| Composite dish | Composite non-hierarchy term | One or a few `F04` characterising ingredients |
| Same-nature mix | Generic raw/derivative term | Multiple `F27`, not `F04` |
| Same-nature mix plus minor foreign components | Generic raw/derivative term | Multiple `F27` plus minor `F04` |
| Balanced mixed natures | Composite base term | Multiple `F04` ingredients |

- `F04` can also be used outside composites for minor ingredients such as flavourings or coatings on an otherwise raw or derivative product. In those cases `F27` still answers what the derivative was obtained from, while `F04` records what was added to characterise it. Use [[implicit-vs-explicit-facets]] to keep that distinction straight. (EFSA guidance p56)

<!-- Source: ChemMon 2026 Table 8 p91 -->
## Acrylamide Reporting Recommendation

In acrylamide monitoring, ChemMon recommends `F04` ingredient detail for potato crisps; pre-cooked French fries/potato products for home cooking; breakfast cereals excluding muesli and porridge; dry substitute coffee; and baby foods other than processed cereal-based foods. This supplements the mandatory `F33` legislative class; it is not a general requirement to list every recipe ingredient for all foods. See [[contaminants-foodex2]] for the scoped overlay. Keep the correct base term and ingredient/source distinction: do not substitute `F04` for a derivative's constitutive `F27`, or invent ingredients to satisfy a recommendation.

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf p50, p56 -->
## Worked Examples

- Before: `asparagus risotto`. After: `A041F#F04.A00RT`. A composite base term plus one characterising ingredient. (EFSA guidance p56)
- Before: `mixed leaf salad` with small amounts of carrots and sunflower seeds. After: `A00KR#F04.A00QH$F04.A015L$F27.A00KV$F27.A00LN$F27.A00LB$F27.A00LG`. Same-nature leafy components use `F27`; minor foreign components use `F04`. (EFSA guidance p50)
- Before: `candied citrus peel, chocolate-coated`. After: `A01PS#F04.A034G$F27.A01QE$F28.A07HP`. `F04` records the minor ingredient `chocolate`; `F27` keeps the citrus-peel source commodity. (EFSA guidance p56)

## Relevant Policy

- [[policy-contract]] `C07` is the main policy hook for this page: composites use `F04` for characterising ingredients, while derivatives use `F27` for constitutive source and may use `F04` only for later-added minor ingredients.
- [[policy-contract]] `R-ORIGIN-001` and `R-ORIGIN-002` keep derivative source logic and composite ingredient logic separate.
- [[policy-contract]] `C08` still applies: add ingredient facets only when they materially improve the description.

## Relevant Business Rules

- `BR03` and `BR04`: composites cannot use `F01` or `F27`. See [[business-rules]].
- `BR12`: `F04` on raw or derivative terms is limited to minor added ingredients. See [[business-rules]].
