---
title: "Wiki Index"
last_updated: "2026-12-01"
---

# Index

This is the content-oriented catalog for the FoodEx2 markdown wiki layer.

## Orientation

- [README.md](README.md): Repo overview, current status, API runtime modes, directory layout, and working conventions.
- [PROJECT_CONTEXT.md](PROJECT_CONTEXT.md): What this wiki is for, why it exists, and the LLM-wiki operating model behind it.
- [KNOWLEDGE_ARCHITECTURE.md](KNOWLEDGE_ARCHITECTURE.md): Architecture stance for compiled markdown knowledge, guidance briefs, page-evidence retrieval, graph retrieval, long-source ingest, and when not to add heavier RAG infrastructure.
- [WIKI_ARCHITECTURE_FOR_MODELS.md](WIKI_ARCHITECTURE_FOR_MODELS.md): Model-facing architecture orientation covering knowledge layers, page types, runtime endpoints, retrieval modes, Qdrant, maintenance gates, and operating assumptions.
- [INGEST_WORKFLOW.md](INGEST_WORKFLOW.md): Practical playbook for turning raw PDFs into stable topic pages without collapsing into one-shot summarization.
- [MAINTENANCE_WORKFLOW.md](MAINTENANCE_WORKFLOW.md): Deterministic and LLM-assisted maintenance workflow for link checks, source checks, retrieval-health checks, and supervised wiki linting.
- [SCHEMA.md](SCHEMA.md): Page types, frontmatter fields, section conventions, and ingest schema for the FoodEx2 wiki.
- [RUNTIME_RULES.md](RUNTIME_RULES.md): Compact prompt-facing rules file always attached by `context-pack` and page-evidence prompt contexts before supporting guidance pages.
- [log.md](log.md): Chronological record of ingests and maintenance work.
- [policy-contract.md](raw/efsa-guidance/policy-contract.md): Richer control-layer page defining decision order, binding rules, tie-breaks, and anti-patterns for structured and solver-oriented flows.
- [selection-policy.md](raw/efsa-guidance/selection-policy.md): Deterministic skeleton failsafe for context-pack assembly: required base-term/facet/validation roles, backfill defaults, drop rules, and the structural-invariants-only bright line.

## Guiding Principles

- FoodEx2 is a common scientific reporting language across food-safety domains, not a marketing or culinary description system. Code the food objectively by its nature, source, and treatment rather than by local commercial assumptions.
- FoodEx2 is built top-down. Choose the correct reportable base term first, then refine it with facets. Do not try to assemble the food bottom-up from arbitrary components if a standard FoodEx2 term already captures its identity.
- FoodEx2 prefers modular description over term proliferation. Use explicit facets to add meaningful detail, but only when that detail is not already implicit in the base term and is relevant to the coding purpose.
- Coding is an input/reporting task, not an analysis task. Describe the sample in front of you at the most specific reportable level available; downstream hierarchies and legislative mappings handle aggregation later.
- When in doubt, prefer the most specific objective biological/food-identity term available, add only the necessary modular refinements, and avoid encoding unnecessary commercial wording.

## FoodEx2 Guidance

- [foodex2-overview.md](raw/efsa-guidance/foodex2-overview.md): FoodEx2 purpose, hierarchy model, Corex H/C/E/M/P roles, and coding philosophy.
- [base-term-selection.md](raw/efsa-guidance/base-term-selection.md): Base-term choice, raw plus permitted processing versus applicable derivatives, tie-breaks, the target hierarchy (Exposure for consumption data, the domain hierarchy for monitoring) and hierarchy-specific reportability, including the generic infant-food restriction.
- [facet-coding-rules.md](raw/efsa-guidance/facet-coding-rules.md): Facet-family choice, implicit-detail boundaries, F24 intended-use and F25 risky-ingredient applicability, legislative classes and vegan/vegetarian diets.
- [implicit-vs-explicit-facets.md](raw/efsa-guidance/implicit-vs-explicit-facets.md): Distinguishes inherited facet information from coder-supplied facet detail.
- [code-string-format.md](raw/efsa-guidance/code-string-format.md): Exact FoodEx2 code syntax, separators, and ordering conventions.
- [process-facets.md](raw/efsa-guidance/process-facets.md): Table 22 processes (cooking included) applied directly to raw commodities unless an existing group covers the product, physical division and grinding on raw commodities versus grain-derivative production, F28 versus F03 powder, boiling/draining and popping, and revised scalding/pressure cooking.
- [ingredient-facets.md](raw/efsa-guidance/ingredient-facets.md): Rules for characterising ingredients, mixed foods, composite coding, and minor flavouring/added-ingredient use on derivatives.
- [packaging-facets.md](raw/efsa-guidance/packaging-facets.md): When to use `F18` packaging-format and `F19` packaging-material, and how they differ from `F28` process.
- [processing-status.md](raw/efsa-guidance/processing-status.md): The normal state a base term covers: a stated raw, fresh or unprocessed, `F28` no heat treatment versus unprocessed, fresh versus dried herbs, normally dry spices, dry pulses and tea.
- [missing-terms-and-generic-fallback.md](raw/efsa-guidance/missing-terms-and-generic-fallback.md): A known food without its own term, the generic base plus origin facet, `F26` other versus unspecified, and market-based assumptions for missing detail.
- [process-descriptor-reference.md](raw/efsa-guidance/process-descriptor-reference.md): Historical Appendix A2 list of `F28` process descriptors, grouped by process family.
- [light-and-diet-products.md](raw/efsa-guidance/light-and-diet-products.md): `F10` for light, diet, low-fat, sugar-free and lactose-reduced products, and when the light descriptor is required or already implicit.
- [production-method-facets.md](raw/efsa-guidance/production-method-facets.md): `F21` and `F29` for wild or hunted, conventional versus extensive, controlled housing, household-raised animals and pig farm type.
- [animal-sampling-facets.md](raw/efsa-guidance/animal-sampling-facets.md): Sampled part, multiple organs or tissues, vector host (`F34`) and animal age class (`F31`) in animal-health sampling.
- [anses-codification-guidance.md](raw/efsa-guidance/anses-codification-guidance.md): Extracted `expert_guidance` from the ANSES FoodEx2 codification guidance v3, covering workflow, missing-term conventions, mixed-product handling, range values, and dataset QC checks without overriding authoritative EFSA or validator sources.
- [chemical-monitoring-foodex2.md](raw/efsa-guidance/chemical-monitoring-foodex2.md): Entry point for conditional chemical-monitoring overlays and routing to reporting-domain pages.
- [pesticides-foodex2.md](raw/efsa-guidance/pesticides-foodex2.md): Pesticide-residue overlay for MATRIX/MRL context, preparation assumptions, small/large radish leaves and PRIMo versus Reporting reportability.
- [contaminants-foodex2.md](raw/efsa-guidance/contaminants-foodex2.md): Contaminants overlay for OCC/chemAnalysis: acrylamide F33/F04, arsenic rice/algae, chlorate F28, PAH packaging, mycotoxin F21, and preparation assumptions.
- [domoic-acid-scallops.md](raw/efsa-guidance/domoic-acid-scallops.md): Domoic acid scallop lookup with suggested descriptions, mandatory text for Other under GBR15 and the FAREA `origFishAreaCode` recommendation.
- [vmpr-foodex2.md](raw/efsa-guidance/vmpr-foodex2.md): VMPR/VETDRUG overlay for explicit F01/F02, wild status, feed/water F23, non-food animal matrices including blood, serum, plasma, urine, hair, and retina, sheep/goat-feed F23 refinement, edible-casing F27, and Plan 3 F33.
- [vmpr-legislative-mapping.md](raw/efsa-guidance/vmpr-legislative-mapping.md): Downstream VMPR ETL/LLDB mapping from `sampMatCode` into `Game`, `Wild`, `FoodClassVMPR`, and final legislative commodity groups.
- [additives-flavourings-foodex2.md](raw/efsa-guidance/additives-flavourings-foodex2.md): Additive/flavouring F33 requirements and remapping, iced-tea classification, supplement forms, scoped F03 recommendations, infant target-consumer and excluded substance matrices.

## Validation Layer

- [business-rules.md](raw/efsa-guidance/business-rules.md): Canonical wiki target for `BR01`-`BR31`, including historical MTX 17.1 import status, BR13's seven-code disintegration boundary, BR19/BR19+ stale-data coverage, and the distinction between inactive ICT BR26 and active BR27.
- [validation-rules.md](raw/efsa-guidance/validation-rules.md): Overview of the validator's two-layer model, severities, and the most important blocking rules.
- [structural-validation.md](raw/efsa-guidance/structural-validation.md): Syntax, descriptor existence, implicit-facet cleanup, duplicates, and single-cardinality checks.
- [term-type-facet-constraints.md](raw/efsa-guidance/term-type-facet-constraints.md): Allowed and forbidden facets by term type; BR13 restrictions and repairs without assuming every powder requires a derivative base.
- [process-validation-rules.md](raw/efsa-guidance/process-validation-rules.md): Active process checks, raw-vs-derivative boundaries, BR19/BR19+ behaviour, and the inactive ICT status of BR26.
- [domain-specific-validation.md](raw/efsa-guidance/domain-specific-validation.md): Context-activated validation constraints for VMPR/VETDRUG, additives/flavourings, contaminants substance rules, packaging, infant, and other reporting overlays.

## Maintenance History

- [maintenance-history.md](raw/efsa-guidance/maintenance-history.md): Cross-year timeline of FoodEx2 changes after revision 2.
- [maintenance-2015.md](raw/efsa-guidance/maintenance-2015.md): Tea and herbal-infusion restructuring, including the marketed-dry raw exception and the Camellia sinensis derivative split.
- [maintenance-2016-2018.md](raw/efsa-guidance/maintenance-2016-2018.md): Multi-year maintenance wave with major taxonomy and mapping work.
- [maintenance-2019.md](raw/efsa-guidance/maintenance-2019.md): Feed-focused revision plus bird and implicit-facet changes.
- [maintenance-2020.md](raw/efsa-guidance/maintenance-2020.md): Honey bees, birds, SIGMA, scallops, and reportability changes.
- [maintenance-2021.md](raw/efsa-guidance/maintenance-2021.md): EPPO plant mapping, matrix-code updates, and bird/F02 changes.
- [maintenance-2022.md](raw/efsa-guidance/maintenance-2022.md): PRIMo introduction and major feed/plant revisions.
- [maintenance-2023.md](raw/efsa-guidance/maintenance-2023.md): F34 Host-sampled, exposure-hierarchy redesign, and additives/flavourings mapping.
- [maintenance-2024.md](raw/efsa-guidance/maintenance-2024.md): VetDrugRes overhaul and expanded legislative mapping.
- [maintenance-2025.md](raw/efsa-guidance/maintenance-2025.md): MTX 16.1-17.0 changes, 79 new terms, F21-to-F29 reportability, diet/cooking descriptors, additive classes and radish-leaf mapping.

## Source Layer

- [foodex2_docs](foodex2_docs): Immutable EFSA PDF source collection used to build and verify the wiki.
