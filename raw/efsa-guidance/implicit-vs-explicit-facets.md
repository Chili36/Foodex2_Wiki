---
title: "Implicit vs Explicit Facets"
select_when: >-
  The case hinges on whether a detail is already inherited by the chosen base
  term or must be stated explicitly: reading the origin chain, narrowing a
  generic source with a more specific one, and avoiding redundant repetition
  of properties the base already carries.
source_tier: "mixed"
sources:
  - "EFSA Supporting Publications - 2021 -  - FoodEx2 maintenance 2020.pdf"
  - "EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf"
  - "EFSA Supporting Publications - 2026 - Chemical monitoring reporting guidance  2026 data collection.pdf"
  - "FoodEx2 codification guidance_2025_12_v3.pdf"
  - "business_rules.md"
related:
  - "[[foodex2-overview]]"
  - "[[facet-coding-rules]]"
  - "[[base-term-selection]]"
last_updated: "2026-12-30"
---

# Implicit vs Explicit Facets

## What The Base Term Already Says

A detailed FoodEx2 base term already carries much of what there is to say about a food. FoodEx2 builds a term in a fixed order, `part-nature -> source/source-commodities/ingredient -> process`, and that order explains why some information is already encoded in the base term itself. It is the same order followed in [[base-term-selection]] and [[facet-coding-rules]]. (EFSA guidance p20)

The facets a base term inherits in this way are called implicit. Do not report implicit facets in datasets: they add nothing, because they can be recovered later from the base term. (EFSA guidance p39-40)

Implicit facets are still useful evidence while coding. They identify the part, origin, or process chain already carried by the base term, and so they show which facet family can legitimately be narrowed when the base is too generic. (ANSES guidance p36, p39-41)

A facet inherited from a parent term is implicit too, even when it is harder to see. The catalogue shows it in `allFacets` but not always in `implicitFacets`; this is most common for `F02 Part-nature`. `A01YM` Pig kidney, for example, has `F02` kidney only in `allFacets`, and EFSA counts it as implicit. (ChemMon 2026 p52; MTX 17.2)

What counts as the origin of a food depends on what kind of food it is, and each kind uses its own direct origin facet: raw commodities take `source`, derivatives take `source-commodities`, composites take `ingredient`. Do not jump one level higher in the chain. The term-type-specific limits are summarised in [[term-type-facet-constraints]]. (EFSA guidance p19-20)

For derivatives this needs care. Read `F27 Source-commodities` as "from what primary commodity was this derivative obtained?" not "what was added later?" Later-added flavouring, coating, or characterising ingredients belong in `F04 Ingredient`, not `F27`; see [[ingredient-facets]] for the operational rule. (EFSA guidance p19-20, p56)

## When To Add An Explicit Facet

An explicit facet earns its place when it says something the base term does not already say. In practice that means a detailed term is missing, or something narrower is known than the base term records. The table gives the usual pattern for each food type. (EFSA guidance p19-20, p49-50, p54-56)

| Food type | Usually implicit | Add explicitly when... |
| --- | --- | --- |
| Raw commodity | `F01 Source` | the detailed term is missing or a narrower source is known |
| Derivative | `F27 Source-commodities` | the detailed derivative is missing, a narrower source raw commodity is known, or a same-nature mix must be described; do not use it for later-added characterising ingredients |
| Derivative (broad group) | `F27 Source-commodities` (broad) | the derivative group covers multiple source commodities and the specific one is known; add explicit F27 to narrow, do not fall back to raw + F28 |
| Composite | `F04 Ingredient` | characterising ingredients must be stated or a mixed-nature product is coded as composite |

The broad derivative group is where coders most often go wrong. When a derivative base term carries a broad implicit F27, narrow it with an explicit F27 pointing to the specific source commodity. Do not abandon the derivative base term and reconstruct the food from the raw commodity plus F28: that violates [[policy-contract|AP-001]] and loses the derivative classification. The explicit F27 refines the implicit one; it does not replace the base term. (EFSA guidance p48, p55; local validator notes)

Repeating an implicit facet explicitly is not always harmless. In VMPR workflows, explicit facets can override the implicit categorisation if they are reported, so unnecessary explicit repetition is not neutral. See [[vmpr-foodex2]] for the domain-specific overlay. (ChemMon 2026 p33)

The sources and the validator disagree in one rare case, and the wiki keeps both sides visible. Revision 2 and ANSES describe a rare `F01` fallback when the detailed derivative and its specific `F27` are unavailable but a single source is known. The local validator still requires exactly one resolved `F27` (implicit or explicit) for derivative `F01` under `BR06` and `BR07`. If the fallback is blocked, flag the conflict and preserve the detail in text. Never invent `F27`. Apply the 2020 `F26` condition in [[missing-terms-and-generic-fallback]]. (EFSA guidance p49, ANSES guidance p49-50, 2020 maintenance p11)

An implicit facet also cannot stand in for a facet that a reporting rule asks for by name. For ChemMon acrylamide monitoring, `CHEMON12` requires an explicit acrylamide class in `F33`, and an implicit food additives class cannot satisfy this obligation. Potato crisps `A011L` inherit `F33.A0C1A` (additives). For crisps from fresh potatoes, explicit `F33.A169D` (acrylamide) supplies different information. See [[contaminants-foodex2]]. (ChemMon 2026 p42, p91, p117, MTX 17.2)

## Worked Examples

Each example narrows or completes what the base term carries, using the origin facet that belongs to its food type.

`Adriatic sturgeon meat`, when only `sturgeon [meat]` exists, becomes `A029E#F01.A0884`. `F01` restricts the implicit generic sturgeon source to a more specific child. The 2015 example also had `F26.A07XE`; see [[missing-terms-and-generic-fallback]]. (EFSA guidance p54-55; 2020 maintenance p11)

`Glutinous rice flour` becomes `A003F#F27.A0F6M`. `F27` restricts the implicit generic rice grain source to a more specific raw commodity. The 2015 example also had `F26.A07XE`. (EFSA guidance p55; 2020 maintenance p11)

`Risotto with asparagus` becomes `A041F#F04.A00RT`. `F04` states the characterising ingredient of a composite base term. (EFSA guidance p56)

## Relevant Policy

[[policy-contract]] `C04` and `C08` govern this page directly: do not restate what the base already implies, and add only explicit facets that contribute new information. `R-IMPLICIT-001`, `R-FACET-001`, and `AP-001` cover the main failure mode here: do not rebuild a standard derivative from a raw base plus `F28`, and do not keep explicit facets that merely duplicate implicit properties. `R-ORIGIN-001` to `R-ORIGIN-003` explain why raw, derivative, and composite terms use different origin-facet families.

## Relevant Business Rules

`BR05`, `BR06`, and `BR07` set the derivative source-chain limits and the derivative use of `F01`. `BR12` keeps `F04` on raw or derivative terms to minor ingredients only. `BR16` means explicit process detail cannot be broader than what is already implicit. See [[business-rules]] for all of them.
