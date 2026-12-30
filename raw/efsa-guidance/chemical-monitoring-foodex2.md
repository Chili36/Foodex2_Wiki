---
title: "FoodEx2 In Chemical Monitoring"
select_when: >-
  The case needs the umbrella chemical-monitoring reporting overlay that sits
  on top of ordinary coding — cross-domain sampling detail, mandatory explicit
  facets, and legislative grouping — because the question spans several
  monitoring domains or no domain-specific overlay covers the collection.
source_tier: "mixed"
sources:
  - "EFSA Supporting Publications - 2025 - Chemical monitoring reporting guidance  2025 data collection.pdf"
  - "EFSA Supporting Publications - 2026 - Chemical monitoring reporting guidance  2026 data collection.pdf"
  - "Guidance VMPR mapping to legislative products.pdf"
  - "EFSA Supporting Publications - 2022 -  - FoodEx2 maintenance 2021.pdf"
  - "Reportable Scallops list of FoodEx2 codes - MTX.xlsx"
  - "business_rules.md"
related:
  - "[[foodex2-overview]]"
  - "[[facet-coding-rules]]"
  - "[[implicit-vs-explicit-facets]]"
  - "[[pesticides-foodex2]]"
  - "[[contaminants-foodex2]]"
  - "[[domoic-acid-scallops]]"
  - "[[vmpr-foodex2]]"
  - "[[additives-flavourings-foodex2]]"
  - "[[maintenance-2024]]"
  - "[[domain-specific-validation]]"
  - "[[vmpr-legislative-mapping]]"
last_updated: "2026-12-30"
---

# FoodEx2 In Chemical Monitoring

## Scope

Chemical monitoring (ChemMon) is EFSA's reporting framework for residues, contaminants and additives in food and feed. ChemMon does not redefine FoodEx2. It adds reporting constraints for chemical-monitoring workflows. Use this page as a domain-specific overlay, not as the core coding model described in [[foodex2-overview]]. (ChemMon 2025 p33-36; ChemMon 2026 p33-36)

Use the most specific supported term in MTX Reporting, for example tomatoes instead of Solanaceae. Apply the edition for the collection being submitted. (ChemMon 2025 p33, ChemMon 2026 p32)

Domain overlays are conditional. Apply pesticide, contaminants, VMPR, additives, or flavourings rules only when the reporting domain is explicit, the parameter/legal context identifies it, or the candidate universe has already been filtered to that domain. (ChemMon 2026 FoodEx2 mapping and reporting flags sections; ChemMon 2026 p41-42, p150-151)

## Domain Pages

Each reporting domain has its own page, and the reporting context says which one applies. (ChemMon 2026 p150-151)

Use [[pesticides-foodex2]] for pesticide residue monitoring, Regulation (EC) No 396/2005, `PEST`, `pestParam`, or `MATRIX` contexts. (ChemMon 2026 p41)

Use [[contaminants-foodex2]] for contaminants or occurrence monitoring, `OCC`, `chemAnalysis`, acrylamide, domoic acid, pyrrolizidine alkaloids, metals, packaging migrants, and similar contaminant contexts. (ChemMon 2026 p87-98) Use [[domoic-acid-scallops]] when the contaminant is domoic acid and the matrix is scallop; that overlay carries the source-provided `sampMatCode` / `sampMatText` lookup and the `origFishAreaCode` recommendation. (ChemMon 2026 p58)

Use [[vmpr-foodex2]] for veterinary medicinal product residues, `VMPR`, `VETDRUG`, `vmprParam`, `vmprCls`, VetDrugRes, and Plan 3 contexts. (ChemMon 2026 p33-38)

Use [[additives-flavourings-foodex2]] for additive and flavouring monitoring, `ADD`, `FLAV`, `addAnalysis`, `flavAnalysis`, and Regulation (EC) No 1333/2008 contexts. (ChemMon 2026 p38-40)

If no reporting domain is known, stay with all-domain FoodEx2 pages and the returned candidate list. Do not guess a domain from the food name alone.

## General Rules

The ordinary FoodEx2 logic carries over. A base term is always mandatory. If implicit facets are enough, a base-term-only code is valid. The baseline rule set for that is still [[facet-coding-rules]]. Explicit facets should only add information not already covered by implicit facets. The default logic is the same as [[implicit-vs-explicit-facets]], even when ChemMon later adds reporting exceptions. (ChemMon 2025 p33; ChemMon 2026 p33)

The code matters beyond the sample itself. EFSA uses base terms and both implicit and explicit facets for downstream grouping. The same result can serve several domains when identified by the parameter and legal context. (ChemMon 2026 p32, p150)

EFSA rule: if the sample is not yet declared or intended for use as either food or feed, report it as food. (ChemMon 2025 p33; ChemMon 2026 p32)

For feed, specify the target species in F23 if known and missing from the base. VMPR has specific provisions for generic and multi-species feed. (ChemMon 2026 p33-36, p48)

In ChemMon, `F26.A07XE` Other requires the corresponding description. Use `sampMatText` for `sampMatCode` (GBR15) and `anMatText` for `anMatCode` (GBR16). Missing text is an error. This condition does not apply to `F26.A07XD` Unspecified. (ChemMon 2026 p56, p103)

Wiki interpretation, not EFSA text: a generic base alone does not establish missing detail. EFSA gives processed cereal-based infant food `A03QX` and baked crispbread `A0CHT#F28.A07GX` without Unspecified. See [[missing-terms-and-generic-fallback]]. (ChemMon 2026 p52-53)

CHEMON103 warns in 2026 if `F21.A07SE` organic and `F21.A0C6Y` conventional non-organic are both reported. The announced change from a CHEMON103 warning to an error for 2027 awaits confirmation in that collection's guidance. (ChemMon 2026 p141)

## VMPR-Specific Rules

Veterinary residue monitoring leans on FoodEx2 more heavily than the other domains, because the code decides which legal commodity group a sample falls into. The full treatment is in [[vmpr-foodex2]]; these are the points that most often change a code.

For VMPR, `F01 Source` and `F02 Part-nature` must be present, implicit or explicit, except for the feed/water and processed-composite cases described by ChemMon. Most base terms already carry both; write out only what the base term lacks, as described in [[vmpr-foodex2]]. (ChemMon 2025 p33-36; ChemMon 2026 p33-36)

Wiki interpretation, not EFSA text: for derivatives such as dried egg or milk powder, add missing `F01` only with a supported source and exactly one valid implicit or explicit `F27`. Never force either facet onto a composite. Check the Plan 3 exceptions and conflicts in [[vmpr-foodex2]]. (ChemMon 2026 p33, p37-38, BR03/04/06/07)

Wild-animal VMPR samples require `F21.A07RY` (`Wild, gathered or hunted`). In the downstream ETL mapping this sets `Wild=1`, and that wild route supersedes the ordinary game route in the final legislative grouping. See [[vmpr-legislative-mapping]]. (ChemMon 2025 p34; ChemMon 2026 p33; VMPR mapping p5-6)

Feed and water VMPR coding depends on `F23 Target-consumer`; conflicting explicit `F23` values can force classification to `Other`. (ChemMon 2025 p34-36; ChemMon 2026 p33-36)

Non-food animal matrices such as hair, retina, urine and blood serum use `A0C60` plus explicit `F02` and `F01`. See [[vmpr-foodex2]] for our interpretation for whole blood and plasma and the food-chain exception. (ChemMon 2026 p36, p52)

For Plan 3 processed imports select one VMPR `F33` class under `A1ANN`. CHEMON91 is a warning concerning this sublist. See [[domain-specific-validation]] for event and matrix checks. (ChemMon 2026 p37-38, p137)

EFSA's downstream VMPR mapping derives `Game`, `Wild`, `FoodClassVMPR`, and `FoodClassVMPR_report` from the final `sampMatCode`. In that layer, `F21.A07RY`, `F23`, `F20.A0F4V`, and explicit `F33` can change the legislative outcome even when the FoodEx2 code already passes normal syntax checks. See [[vmpr-legislative-mapping]]. (VMPR mapping p3-6)

## Worked Examples

Feed for pigs is coded `A0BBB#F23.A07VC`. This keeps the feed sample out of the generic `Other` bucket. (ChemMon 2025 p34-35; ChemMon 2026 p34-35)

A cow hair sample is coded `A0C60#F02.A0ESP$F01.A057E`. ChemMon expects explicit source and part-nature for this non-food case, even though the generic-base strategy still follows [[facet-coding-rules]]. (ChemMon 2025 p36-37, ChemMon 2026 p36)

Serum from sheep for meat production in VMPR uses `A0C60#F01.A0CDE$F02.A0CEY`. (ChemMon 2026 p52)

Hunted deer fresh meat in VMPR uses `A01SA#F21.A07RY`. (ChemMon 2026 p53)

For acrylamide results on French fries from fresh potatoes, use `A0BYV#F33.A169H`. CHEMON12 requires an explicit acrylamide class. An additive class cannot fulfil that requirement. See [[contaminants-foodex2]]. (ChemMon 2026 p42, p91, p117)

## Relevant Policy

[[policy-contract]] `C01`, `C07`, and `C08` still govern the coding core here: choose the right food type and facet family first, then add only the domain-mandated explicit descriptors. Decision Procedure step 5 of the [[policy-contract]] is the main handoff point for this page. Use it as a domain overlay after ordinary FoodEx2 coding structure is in place, not instead of it.

## Relevant Business Rules

Under `BR14` and `BR15`, contextual validation paths activate only in the relevant reporting workflows. Under `BR25`, domain-mandated explicit facets still have to respect single-cardinality limits. `BR20` and `BR21` remain blocking in ChemMon workflows when returned by the validator. Deprecation is global; dismissal can be hierarchy-specific. Check the reporting context and implementation boundary in [[business-rules]].
