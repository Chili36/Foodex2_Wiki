---
title: "Policy Contract"
select_when: >-
  The case needs an explicit decision order and priority ranking when rules
  pull in different directions: which constraint wins, how to sequence
  food-type, base-term, origin, and validation steps, and which anti-patterns
  to reject before composing the final code.
source_tier: "local_policy"
sources:
  - "EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf"
  - "EFSA Supporting Publications - 2018 -  - Training on FoodEx2.pdf"
  - "EFSA Supporting Publications - 2021 -  - FoodEx2 maintenance 2020.pdf"
  - "EFSA Supporting Publications - 2026 - Chemical monitoring reporting guidance  2026 data collection.pdf"
  - "EFSA IDATA reply - turmeric powder.txt"
  - "EFSA Supporting Publications - 2020 -  - FoodEx2 maintenance 2019.pdf"
  - "business_rules.md"
  - "EFSA Supporting Publications - 2025 - Chemical monitoring reporting guidance  2025 data collection.pdf"
related:
  - "[[foodex2-overview]]"
  - "[[base-term-selection]]"
  - "[[process-facets]]"
  - "[[implicit-vs-explicit-facets]]"
last_updated: "2026-12-29"
---

# Policy Contract

This page does not create a second body of FoodEx2 law.

Use it as the solver-facing execution order for authorities that live elsewhere:

- [[business-rules]] for validator constraints and `BRxx` authority
- the ordinary guidance pages for FoodEx2 interpretation and coding practice

Apply this page before the other wiki pages when a model needs decision order rather than background explanation.

Every `Cxx`, `R-xxx`, `TB-xxx`, and `AP-xxx` item below includes a `{derived_from: ...}` tag.
If this page and a cited `BRxx` rule or guidance page ever disagree, the cited source wins and this page must be corrected.

## Reading Order

Apply this page in the following order:

1. Constitution
2. Decision procedure
3. Binding rules
4. Tie-break rules
5. Anti-patterns

Use the cited business rules and guidance pages as the controlling sources under this execution order.

## Policy Version

`2026-12-29-v0.14`

## Constitution

<!-- rule: POL-001 wiki+core:14-15,40-41+training:5 general policy -->
- `C01` [priority 100]: Determine food type before choosing the base term. {derived_from: foodex2-overview.md; base-term-selection.md; term-type-facet-constraints.md}
<!-- rule: POL-002 wiki+core:24-25 general policy -->
- `C02` [priority 95]: Evaluate specificity only within the chosen food type. {derived_from: base-term-selection.md; term-type-facet-constraints.md}
<!-- rule: POL-003 wiki+core:43-44,58 general policy depends=BR-027 -->
- `C03` [priority 95]: Prefer an existing derivative base over reconstructing the food from a raw commodity plus `F28` when FoodEx2 already has the processed group. {derived_from: base-term-selection.md; process-facets.md; business-rules.md BR19}
<!-- rule: POL-004 wiki+core:39-40 general policy -->
- `C04` [priority 90]: Do not restate a process already implicit in the chosen base term. {derived_from: implicit-vs-explicit-facets.md; process-facets.md; business-rules.md BR16}
<!-- rule: POL-005 wiki general policy -->
- `C05` [priority 85]: Examples illustrate rules and never override higher-priority binding rules. {derived_from: execution-layer}
<!-- rule: POL-006 wiki+core:24-25,28+m2019:8 general policy depends=TYPE-001,TYPE-003,BR-015 -->
- `C06` [priority 92]: Choose the most detailed supported non-hierarchy term reportable in the target hierarchy. Check detail level separately from term type. Both `g` (broad or mixed) and `n` (natural source) can qualify. {derived_from: foodex2-overview.md; base-term-selection.md; business-rules.md BR08; business-rules.md BR23; business-rules.md BR24}
<!-- rule: POL-007 wiki+core:19-20,23,48-49+br general policy depends=TYPE-005,TYPE-006,TYPE-010 -->
- `C07` [priority 92]: Raw commodities normally carry `F01` implicitly. Explicit `F01` can supply a missing source or narrow a generic one. Derivatives use `F27` for the source commodity. Composites use `F04` for characterising ingredients. On raw foods and derivatives use `F04` only for minor added ingredients. {derived_from: term-type-facet-constraints.md; implicit-vs-explicit-facets.md; ingredient-facets.md; business-rules.md BR03; business-rules.md BR04; business-rules.md BR05; business-rules.md BR06; business-rules.md BR07; business-rules.md BR12}
<!-- rule: POL-008 wiki+core:20,39-40 general policy -->
- `C08` [priority 90]: Add only explicit facets that contribute information not already implicit in the chosen base term. {derived_from: implicit-vs-explicit-facets.md; facet-coding-rules.md}
<!-- rule: POL-009 wiki+core:8-9,37-40 general policy -->
- `C09` [priority 94]: Read the candidate wording and any available coverage text before finalising the base term and reject terms that do not truly cover the product. {derived_from: base-term-selection.md}
<!-- rule: POL-010 wiki general policy -->
- `C10` [priority 95]: Distinguish general guidance and applicable maintenance changes from collection-specific requirements. Check domain, conditions and edition before applying a reporting rule. Label recommendations, examples and wiki interpretations as such. Keep forecasts separate from effective rules. Report unresolved conflicts. {derived_from: RUNTIME_RULES.md; chemical-monitoring-foodex2.md; execution-layer}

## Decision Procedure

<!-- rule: POL-011 wiki+core:40-41 general policy depends=POL-001 -->
1. `determine_food_type`: Classify the food as raw commodity, derivative, composite, or unclear. {derived_from: foodex2-overview.md; base-term-selection.md; term-type-facet-constraints.md}
<!-- rule: POL-012 wiki+core:24-25 general policy depends=POL-002,POL-006,POL-009 -->
2. `read_candidate_wording_and_select_candidates_within_type`: Read candidate names and any available coverage text, then compare candidates primarily within the selected food type and prefer the most detailed reportable non-hierarchy term within that type. {derived_from: base-term-selection.md}
<!-- rule: POL-013 wiki+core:17-20 general policy depends=POL-003,POL-007 -->
3. `apply_origin_and_tie_break_rules`: Use origin-facet family, processed-term priority, and anti-pattern rejection before local specificity. {derived_from: implicit-vs-explicit-facets.md; ingredient-facets.md; process-facets.md; business-rules.md BR19}
<!-- rule: POL-014 wiki+core:39-40 general policy depends=POL-008 -->
4. `compose_code`: Choose the base term, then add only justified explicit facets. {derived_from: facet-coding-rules.md; code-string-format.md; implicit-vs-explicit-facets.md}
<!-- rule: POL-015 wiki+br validation policy depends=VAL-001 -->
5. `validate_output`: Check syntax, hierarchy/reportability, facet compatibility, and process/cardinality conflicts before accepting the final code. {derived_from: validation-rules.md; structural-validation.md; business-rules.md}

## Binding Rules

<!-- rule: POL-016 wiki+core:43-44,58 general policy depends=POL-003 -->
- `R-DERIV-001` when `food_type=derivative and derivative_base_exists=true`: must select the derivative base rather than reconstructing the food from a raw commodity base plus `F28`. {derived_from: base-term-selection.md; process-facets.md; business-rules.md BR19}

<!-- rule: POL-017 wiki+core:39-40 general policy depends=POL-004 -->
- `R-IMPLICIT-001` when `chosen_base_already_implies_process=true`: must not add the same process again as explicit `F28`. {derived_from: implicit-vs-explicit-facets.md; process-facets.md; business-rules.md BR16}

<!-- rule: POL-018 wiki+core:24-25,57+br general policy depends=POL-006,BR-036,BR-037 -->
- `R-HIER-001` when `a reportable non-hierarchy candidate exists`: must not select a hierarchy term as the coding base. {derived_from: base-term-selection.md; business-rules.md BR08; business-rules.md BR23; business-rules.md BR24}

<!-- rule: POL-019 wiki+br+core:19-20,56 general policy depends=TYPE-006,BR-013,BR-014 -->
- `R-ORIGIN-001` when `food_type=derivative`: must use `F27` for the source commodity, taking implicit facets into account. Supplementary `F01` requires exactly one `F27`, implicit or explicit (BR06–07). Never invent an `F27` to permit `F01`. Reserve `F04` for minor additions. {derived_from: term-type-facet-constraints.md; implicit-vs-explicit-facets.md; ingredient-facets.md; business-rules.md BR05; business-rules.md BR06; business-rules.md BR07}

<!-- rule: POL-020 wiki+br+core:19-20 general policy depends=TYPE-010 -->
- `R-ORIGIN-002` when `food_type=composite`: must express characterising origin with `F04` rather than `F27` or `F01`. {derived_from: ingredient-facets.md; term-type-facet-constraints.md; business-rules.md BR03; business-rules.md BR04}

<!-- rule: POL-021 wiki+core:19-20,39-40 general policy depends=TYPE-005 -->
- `R-ORIGIN-003` when `food_type=raw_primary_commodity`: must not add explicit `F01` merely to restate the selected raw base commodity. {derived_from: implicit-vs-explicit-facets.md; term-type-facet-constraints.md}

<!-- rule: POL-022 wiki+core:48-49,54-56 general policy depends=TYPE-005 -->
- `R-ORIGIN-004` when `food_type=raw_primary_commodity and a known source is absent or more specific than the inherited source`: may add explicit `F01` as a restriction to the more detailed source or to supply a missing source on a matching generic raw base. Check inherited facets first. {derived_from: implicit-vs-explicit-facets.md; base-term-selection.md; term-type-facet-constraints.md}

<!-- rule: POL-023 wiki+core:23+br general policy depends=BR-020 -->
- `R-INGREDIENT-001` when `food_type=raw_primary_commodity or food_type=derivative and explicit F04 is present`: must use `F04` only for a minor later-added ingredient, coating, flavouring, or decoration; it must not encode the constitutive source. {derived_from: ingredient-facets.md; term-type-facet-constraints.md; business-rules.md BR12}

<!-- rule: POL-024 wiki+core:20,39-40 general policy depends=POL-008 -->
- `R-FACET-001` when `an explicit facet only repeats an implicit property of the chosen base`: must not keep that explicit facet in the final code. {derived_from: implicit-vs-explicit-facets.md; facet-coding-rules.md}

<!-- rule: POL-025 wiki+core:8-9,37-40 general policy depends=POL-009 -->
- `R-SCOPE-001` when `candidate wording or any available coverage text excludes the described product or narrows it away from the query`: must not select that candidate as the base term. {derived_from: base-term-selection.md}

<!-- rule: POL-026 wiki+core:18-19,23-24,50 general policy topic=mixed_products depends=POL-025 -->
- `R-MIX-001` when `a mixture has ingredients of different natures`: must check applicable specific groups and intended use first. A non-negligible component of a different generic nature can make a composite even as a minority. Apply ingredient priority only among fitting composite groups when no principal ingredient is clear. A named ingredient alone cannot establish predominance. (EFSA guidance p18-19, p23-24, p50) {derived_from: base-term-selection.md; ingredient-facets.md}

<!-- rule: POL-027 wiki+m2020:11+core:25 general policy topic=F26 -->
- `R-F26-001` when `a detailed food term is unavailable or detail is unknown`: must distinguish a known food missing from the list (Other, `F26.A07XE`, only if origin facets cannot specify it) from genuinely unknown detail (Unspecified, `F26.A07XD`). Generic detail level alone establishes neither. (EFSA guidance p25, 2020 maintenance p11) {derived_from: missing-terms-and-generic-fallback.md; facet-coding-rules.md}

<!-- rule: POL-028 wiki+core:36,47 general policy depends=POL-008 -->
- `R-DESC-001` when `F10 or F21 information is present and not already implicit in a reportable base term`: may add the descriptive facet explicitly. {derived_from: facet-coding-rules.md}

<!-- rule: POL-029 wiki+core:17-19,47 general policy depends=PVAL-001 -->
- `R-PROC-001` when `the sample states one or more processes`: must preserve every stated process. Rank applicable processed base groups and record other meaningful treatments through legal `F28` descriptors. If details conflict, retain the evidence and flag the conflict. (EFSA guidance p17-19, p47) {derived_from: base-term-selection.md; process-validation-rules.md; process-facets.md}

<!-- rule: POL-030 wiki+br validation policy depends=BR-025 -->
- `R-PROC-002` when `the chosen base already implies a process`: must ensure any remaining explicit `F28` is at least as specific as the implicit process. {derived_from: process-facets.md; process-validation-rules.md; business-rules.md BR16}

<!-- rule: POL-031 wiki+observed validation policy depends=BR-039,BR-041,BR-043 -->
- `R-PROC-003` when `process validation is needed`: must distinguish active validation from dormant rule definitions. BR26 is inactive in the observed ICT call path: do not require it, reject a code solely on its dormant definition, or report a routine BR26 deferral. Only consider BR26 when the workflow explicitly requires the sibling validator's local check. For applicable BR27 validation, use root-scoped catalogue evidence or a verified validator result; if unavailable, leave BR27 unverified rather than infer the result. {derived_from: business-rules.md BR26; business-rules.md BR27; process-validation-rules.md}

<!-- rule: POL-032 wiki+observed+br validation policy depends=BR-038 -->
- `R-CARD-001` when `using F01, F02, F03, F07, F11, F22, F24, F26, F30, F32, or F34`: must keep only one value for that facet family. {derived_from: business-rules.md BR25; structural-validation.md}

<!-- rule: POL-033 wiki+core:36+cm2026:42,117 reporting policy topic=F33 depends=STR-007,STR-008 -->
- `R-F33-001` when `a legislative class is relevant`: must check the applicable reporting rule and distinguish sublists. Use one descriptor per sublist, with repetition across applicable sublists (EFSA guidance p36). In ChemMon 2026 acrylamide monitoring, an implicit additive class does not satisfy the explicit acrylamide class requirement (CHEMON12 p42, p117). {derived_from: facet-coding-rules.md; structural-validation.md; contaminants-foodex2.md}

<!-- rule: POL-034 wiki+core:23-24,48-49+br validation policy depends=BR-009,BR-012 -->
- `R-F27-001` when `an explicit F27 is used`: must check the commodity chain. For a raw mixture use children of the base or implicit source commodity. For a derivative supply missing origin or refine the inherited source commodity. {derived_from: term-type-facet-constraints.md; business-rules.md BR01; business-rules.md BR05}

<!-- rule: POL-035 wiki+idata+core:43-44+observed general interpretation topic=powder depends=TYPE-007,TYPE-008,TYPE-009 -->
- `R-F03-001` when `food_type=raw_primary_commodity and F03 descriptor is in the BR13 disintegration list`: must not add that `F03` to the final code. BR13 rejection alone does not determine the base-term class. Check scope and processing. If available, use an applicable derivative base, including a suitable generic derivative. Otherwise retain a raw base that covers the product and record known permitted grinding as `F28.A07LA` when it is not already implicit. Do not infer catalogue absence from missing search results. The EFSA IDATA reply concerned turmeric powder. Wiki interpretation, not EFSA text: "Powder" counts as grinding evidence when the food is identified and the raw base covers the product, unless the source states another process. {derived_from: term-type-facet-constraints.md; process-facets.md; base-term-selection.md; business-rules.md BR13}

<!-- rule: POL-036 wiki+br validation policy depends=BR-013,BR-014 -->
- `R-F01-004` when `food_type=derivative and explicit F01 is present`: must use `F01` only when the derivative rules permit it, including the single-`F27` dependency. {derived_from: term-type-facet-constraints.md; business-rules.md BR06; business-rules.md BR07}

<!-- rule: POL-037 wiki+core:39-40+br general policy depends=STR-001,STR-002 -->
- `R-SYNTAX-001` when `composing the final code`: must use the syntax `base#facetType.code($facetType2.code2...)`. {derived_from: code-string-format.md; business-rules.md BR29}

<!-- rule: POL-038 wiki+core:40 reporting policy topic=field_length -->
- `R-LENGTH-001` when `composing the facet string`: must check any documented length limit for the receiving field and flag an overflow without silently cutting the code. FoodEx2 specifies no fixed number of descriptors in principle (EFSA guidance p40). {derived_from: code-string-format.md; execution-layer}

## Tie-Break Rules

<!-- rule: POL-039 wiki+core:43-44,58 general policy depends=POL-003 -->
- `TB-001` when `candidate_A is a derivative base and candidate_B is raw+F28 for the same described food`: prefer `candidate_A`. {derived_from: base-term-selection.md; process-facets.md; business-rules.md BR19}
<!-- rule: POL-040 wiki+core:43-44,58 general policy depends=POL-003 -->
- `TB-002` when `a raw candidate is more specific but a derivative candidate better matches the already-selected food type`: prefer the derivative candidate. {derived_from: base-term-selection.md; term-type-facet-constraints.md}

## Anti-Patterns

<!-- rule: POL-041 wiki+core:43-44,58 general policy depends=POL-003 -->
- `AP-001`: raw base + `F28` used to recreate a standard derivative group. Reject. {derived_from: base-term-selection.md; process-facets.md; business-rules.md BR19}

## Ground Rules

<!-- rule: POL-042 wiki general policy -->
These are the practical ground rules the solver should always keep in view:

<!-- rule: POL-043 wiki+core:40-41 general policy depends=POL-001 -->
1. Identify the food type first: raw primary commodity, derivative, or composite.
<!-- rule: POL-044 wiki+core:24-25 general policy depends=POL-006 -->
2. Avoid hierarchy terms as coding bases when a reportable non-hierarchy term exists.
<!-- rule: POL-045 wiki+core:19-20 general policy depends=POL-007 -->
3. Specify origin precisely with the facet family that matches the chosen food type.
<!-- rule: POL-046 wiki+core:39-40 general policy depends=POL-008 -->
4. Add only explicit facets that contribute information not already implicit in the base term.

## Operational Rules

<!-- rule: POL-047 wiki+core:8-9,37-40 general policy depends=POL-009 -->
- Read the candidate wording first and use any available coverage text to verify that the candidate truly covers the product before selecting it as the base term.
<!-- rule: POL-048 wiki+core:24-25,57 general policy depends=POL-006 -->
- Check target-hierarchy reportability and detail independently. When a core term cannot be supported, a non-specific `P` term can offer more detail than a generic `M`. Avoid hierarchy `H` if a suitable reportable alternative exists. (EFSA guidance p24-25, p57)
<!-- rule: POL-049 wiki+core:43-44,58 general policy depends=POL-003 -->
- Processed term priority is binding: if a derivative or composite term already captures the processed state, use that term instead of reconstructing the product from a raw commodity plus `F28`.
<!-- rule: POL-050 wiki+core:19-20+m2019:8+br general policy depends=POL-006,POL-007 -->
- Apply term-type-specific facet focus:
  - `r`: use explicit `F01` for a missing or narrower source when supported and `F04` only for minor added ingredients.
  - `d`: focus on constitutive source with `F27`, minor later-added ingredients with `F04`, and new treatments not already implicit.
  - `c` / `s`: focus on characterising recipe ingredients with `F04` and relevant treatments.
  - `g` / `n`: assess the actual scope and eligibility of broad or mixed terms and natural sources.
<!-- rule: POL-051 wiki+core:36,47 general policy depends=POL-028 -->
- `F10 qualitative-info` and `F21 production-method` are descriptive facets and may be used on reportable base terms when the information is present and not already implicit.
<!-- rule: POL-052 wiki+core:39-40 general policy depends=POL-024 -->
- Implicit facets are already present. Never duplicate them explicitly.
<!-- rule: POL-053 wiki+core:17-19,47+observed general policy depends=POL-029,POL-031 -->
- Preserve every process stated by the sample through the base term or justified explicit facets. Do not invent ordinal groups or discard sample information to satisfy an assumed conflict. Apply the active process rules described in [[process-validation-rules]]; BR26 is not a default coding requirement because its observed ICT invocation is inactive.
<!-- rule: POL-054 wiki+br validation policy depends=POL-032 -->
- Single-cardinality facet families allow only one value: `F01`, `F02`, `F03`, `F07`, `F11`, `F22`, `F24`, `F26`, `F30`, `F32`, and `F34`.
<!-- rule: POL-055 wiki+core:36 reporting policy depends=POL-033 -->
- Check `F33` separately per legislative sublist under `R-F33-001`. Confirm any collection-specific limitation.
<!-- rule: POL-056 wiki+br validation policy depends=POL-034 -->
- `F27` must follow the source commodity chain under `R-F27-001`.
<!-- rule: POL-057 wiki+observed+core:43-44 validation policy depends=POL-035 -->
- On raw commodities, do not use the BR13 disintegration-family `F03` descriptors: `A06JD`, `A06JE`, `A06JF`, `A06JG`, `A07Y2`, `A07Y3`, or `A07Y4`. Non-disintegration physical-state descriptors are not blocked by BR13 merely because they are `F03`. Reassess the base and known processing under `R-F03-001`; a BR13 rejection does not by itself require a derivative or justify adding grinding.
<!-- rule: POL-058 wiki+br validation policy depends=POL-019,POL-021,POL-022 -->
- Never add `F01` merely to restate a raw commodity. On derivatives, check the single-`F27` condition under `R-ORIGIN-001`.
<!-- rule: POL-059 wiki+core:23+br general policy depends=POL-023 -->
- On raw or derivative terms, use `F04` only for minor later-added ingredients such as coatings, flavourings, or decorations; do not use it for the constitutive source.
<!-- rule: POL-060 wiki+core:39-40 general policy depends=POL-037 -->
- Code syntax is `base#facetType.code($facetType2.code2...)`.
<!-- rule: POL-061 wiki+cm2025:77-78+cm2026:83-84 chemmon policy topic=field_length depends=POL-038 -->
- Check the receiving field's documented limit. In ChemMon 2025 and 2026 the matrix codes are compound fields. Do not apply a text field's length limit to a matrix code. (ChemMon 2025 p77-78, ChemMon 2026 p83-84)

## Relevant Policy

- This page is the execution-order layer. Apply it before the ordinary guidance pages whenever a solver or coder needs decision order rather than only background knowledge.
- Read it in the order already defined here: constitution, decision procedure, binding rules, tie-break rules, then anti-patterns.

## Relevant Business Rules

- [[business-rules]] is a source authority for many items on this page, not merely a post-hoc validator reference.
- When a cited `BRxx` already blocks a construction, treat that `BRxx` rule as the controlling authority; this page only makes the solver apply it earlier and more consistently.
- The most common handoff points are reportability and hierarchy issues (`BR08`, `BR23`, `BR24`), facet/cardinality checks (`BR25`), and structural validity (`BR29-BR31`).
