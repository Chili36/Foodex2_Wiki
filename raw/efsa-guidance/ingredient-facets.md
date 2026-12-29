---
title: "Ingredient Facets"
select_when: >-
  The case codes a composite dish, a mixture, or a food with added components
  — characterising ingredients, flavourings, coatings, or fillings — and must
  decide which ingredient descriptors to state and when ingredient facets
  apply rather than constitutive-source ones.
source_tier: "mixed"
sources:
  - "EFSA Supporting Publications - 2026 - Chemical monitoring reporting guidance  2026 data collection.pdf"
  - "EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf"
  - "EFSA Supporting Publications - 2018 -  - Training on FoodEx2.pdf"
  - "FoodEx2 codification guidance_2025_12_v3.pdf"
  - "EFSA Supporting Publications - 2016 -  - FoodEx2 annual maintenance 2015.pdf"
related:
  - "[[facet-coding-rules]]"
  - "[[base-term-selection]]"
  - "[[implicit-vs-explicit-facets]]"
last_updated: "2026-12-28"
---

# Ingredient Facets

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf p19-20, p23, p45, p56, p58-59; EFSA Supporting Publications - 2018 -  - Training on FoodEx2.pdf p5-6 -->
## Core Rule

<!-- rule: ING-001 core:19-20,56+training:5 general guidance -->
- `F04 Ingredient` is the origin facet for composite foods. Use it to name the characterising ingredient or ingredients that distinguish one composite product from another. The composite-vs-derivative choice still comes first in [[base-term-selection]]. (EFSA guidance p19-20, p56; Training p5)
<!-- rule: ING-002 core:56 general guidance -->
- It is not a full recipe field. Only one or a few ingredient descriptors are expected, not every component. Recipes belong in an external database if needed, and the same "few facets, high signal" rule is summarized in [[facet-coding-rules]]. (EFSA guidance p56)
<!-- rule: ING-003 core:56 general guidance -->
- When the ingredient is used mainly for flavour identity, code it as the raw commodity term for consistency. (EFSA guidance p56)
<!-- rule: ING-004 core:58-59 general guidance -->
- A flavoured product can be flavoured with a food ingredient (strawberries), with a regulated flavouring (strawberry flavour), or with both. Name all ingredients that contribute to the characterising flavour with `F04`; if information is limited, name at least the food ingredient. Use a flavouring descriptor on its own only when no food ingredient contributes to the flavour, as in some soft drinks and some yoghurts. (EFSA guidance p58-59)
<!-- rule: ING-005 wiki+core:58-59 general interpretation -->
- Wiki interpretation, not EFSA text: a product that gets its flavour from an added food can take a flavoured base term. Check the scope notes, since a plain term may exclude added ingredients.
<!-- rule: ING-006 core:23,59 general guidance -->
- On raw commodities and derivatives, `F04` is only for minor ingredients: added in very small proportions, mostly for flavouring or decoration, and not changing the nature of the food. If a specific group already covers the product, use that group as the base term. Where none exists, examples of a raw or derivative base with a minor `F04` ingredient are salted, sweetened or chocolate-coated nuts, meat or fish prepared with some oil or spices, cheese, oil or butter with herbs, and flour with seeds. (EFSA guidance p23, Table 10; p59)
<!-- rule: ING-007 wiki+anses:42+core:56 general observation topic=chocolate -->
- `F04.A034G` means bitter chocolate. The printed citrus peel example names only a chocolate coating. Check that the subtype is known before using its code. For unspecified chocolate consider `F04.A0EQD` Chocolate and similar. (EFSA guidance p56, ANSES guidance p42, MTX 17.2 scope notes)
<!-- rule: ING-008 core:19-20,56 general guidance -->
- On derivative base terms, use `F04` for minor added ingredients that characterise or flavour the product, not for the constitutive source of the derivative itself. Ask: was the food obtained from that commodity, or was the commodity added later? This is the same origin-chain distinction described in [[implicit-vs-explicit-facets]] and constrained in [[term-type-facet-constraints]]. (EFSA guidance p19-20, p56)

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf p45, p49-50, p56; EFSA Supporting Publications - 2018 -  - Training on FoodEx2.pdf p6 -->
## Common Combinations

<!-- rule: ING-009 core:45-46,50+training:6 general guidance topic=mixtures -->
| Situation | Base term | Added facets |
| --- | --- | --- |
| Composite dish | Composite non-hierarchy term | One or a few `F04` characterising ingredients |
| Same generic group, e.g. several leafy vegetables | Shared raw or derivative term | Multiple `F27` for constituent commodities |
| Same mix plus a negligible garnish of carrot | Shared raw or derivative term | Multiple `F27` plus minor `F04` for carrot |
| Balanced different natures or a non-negligible minority of another nature, e.g. substantial carrot among leaves | Composite chosen by use | Characterising `F04` ingredients |

<!-- rule: ING-010 m2015:7,9+core:45-46,50 general example topic=mixtures -->
- Check specific product groups before the general mixture pattern. Prepared mixed vegetables for soup (`A16GB`) and mixed roasted flours for porridge (`A16GM`) have composite groups. A majority alone does not make the other ingredients negligible. EFSA gives no universal percentage threshold. (2015 maintenance p7, p9, EFSA guidance p45-46, p50)
<!-- rule: ING-011 core:56 general guidance -->
- `F04` can also be used outside composites for minor ingredients such as flavourings or coatings on an otherwise raw or derivative product. In those cases `F27` still answers what the derivative was obtained from, while `F04` records what was added to characterise it. Use [[implicit-vs-explicit-facets]] to keep that distinction straight. (EFSA guidance p56)

<!-- Source: ChemMon 2026 Table 8 p91 -->
## Acrylamide Reporting Recommendation

<!-- rule: ING-012 cm2026:91,117 contaminants recommendation topic=acrylamide -->
In acrylamide monitoring, ChemMon recommends `F04` ingredient detail for potato crisps; pre-cooked French fries/potato products for home cooking; breakfast cereals excluding muesli and porridge; dry substitute coffee; and baby foods other than processed cereal-based foods. This supplements the mandatory `F33` legislative class; it is not a general requirement to list every recipe ingredient for all foods. See [[contaminants-foodex2]] for the scoped overlay. Keep the correct base term and ingredient/source distinction: do not substitute `F04` for a derivative's constitutive `F27`, or invent ingredients to satisfy a recommendation.

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf p50, p56 -->
## Worked Examples

<!-- rule: ING-013 core:56 general example -->
- Before: `asparagus risotto`. After: `A041F#F04.A00RT`. A composite base term plus one characterising ingredient. (EFSA guidance p56)
<!-- rule: ING-014 core:50 general example topic=mixtures -->
- Before: `mixed leaf salad` with small amounts of carrots and sunflower seeds. After: `A00KR#F04.A00QH$F04.A015L$F27.A00KV$F27.A00LN$F27.A00LB$F27.A00LG`. Same-nature leafy components use `F27`; minor foreign components use `F04`. (EFSA guidance p50)
<!-- rule: ING-015 wiki+core:56+anses:42 general example topic=chocolate depends=ING-007 -->
- Adapted example with known bitter chocolate coating on candied citrus peel — `A01PS#F04.A034G$F27.A01QE$F28.A07HP`. The coating ingredient uses `F04`, the source peel uses `F27` and the coating process uses `F28`. (EFSA guidance p56, ANSES guidance p42)

## Relevant Policy

- [[policy-contract]] `C07` is the main policy hook for this page: composites use `F04` for characterising ingredients, while derivatives use `F27` for constitutive source and may use `F04` only for later-added minor ingredients.
- [[policy-contract]] `R-ORIGIN-001` and `R-ORIGIN-002` keep derivative source logic and composite ingredient logic separate.
- [[policy-contract]] `C08` still applies: add ingredient facets only when they materially improve the description.

## Relevant Business Rules

- `BR03` and `BR04`: composites cannot use `F01` or `F27`. See [[business-rules]].
- `BR12`: `F04` on raw or derivative terms is limited to minor added ingredients. See [[business-rules]].
