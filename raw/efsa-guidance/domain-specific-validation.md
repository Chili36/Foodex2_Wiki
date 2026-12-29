---
title: "Domain-Specific Validation"
select_when: >-
  The case needs the contextual validation checks that activate only inside a
  specific reporting domain: which explicit facets are mandatory or recommended
  for veterinary residues, additives, non-food animal matrices, acrylamide, or
  similar contexts — supplementing, never replacing, the core structural and
  business-rule validation of the construction itself.
source_tier: "mixed"
sources:
  - "EFSA Supporting Publications - 2026 - Chemical monitoring reporting guidance  2026 data collection.pdf"
  - "Guidance VMPR mapping to legislative products.pdf"
  - "Reportable Scallops list of FoodEx2 codes - MTX.xlsx"
  - "EFSA Supporting Publications - 2025 - Chemical monitoring reporting guidance  2025 data collection.pdf"
  - "business_rules.md"
related:
  - "[[business-rules]]"
  - "[[chemical-monitoring-foodex2]]"
  - "[[pesticides-foodex2]]"
  - "[[contaminants-foodex2]]"
  - "[[domoic-acid-scallops]]"
  - "[[vmpr-foodex2]]"
  - "[[additives-flavourings-foodex2]]"
  - "[[facet-coding-rules]]"
  - "[[validation-rules]]"
  - "[[vmpr-legislative-mapping]]"
last_updated: "2026-12-28"
---

# Domain-Specific Validation

## ChemMon 2026 record checks

<!-- rule: DOM-001 wiki+cm2026:99 chemmon policy -->
These checks apply to submissions in the indicated domains. A structurally valid FoodEx2 code can still lack required fields. Do not apply these submission checks to ordinary food identification.

<!-- rule: DOM-002 cm2026:56,103 chemmon requirement severity=error topic=matrix-text depends=CM-014 -->
- GBR15 and GBR16 are errors when `F26.A07XE` Other lacks corresponding text. Pair `sampMatCode` with `sampMatText` and `anMatCode` with `anMatText`. They do not impose that condition for `F26.A07XD` Unspecified. (ChemMon 2026 p56, p103)
<!-- rule: DOM-034 cm2026:83-84+cm2025:77-78 chemmon definition collection=2026 topic=matrix-text -->
- E.03 `sampMatText` and G.02 `anMatText` are 250-character text fields. E.02 `sampMatCode` and G.01 `anMatCode` are `CompoundType`. These tables state no corresponding length limit on the FoodEx2 code. (ChemMon 2025 p77-78, ChemMon 2026 p83-84)
<!-- rule: DOM-033 cm2026:56 chemmon guidance topic=matrix-text -->
- When all three analysed-sample fields (`sampAnId`, `anMatCode`, `anMatText`) are empty, they default to those of the sample taken. State analysed-matrix differences explicitly. (ChemMon 2026 p56)
<!-- rule: DOM-003 cm2026:120 chemmon check severity=warning topic=sampled-analysed -->
- CHEMON27 warns for VMPR or pesticides when `sampMatCode` and `anMatCode` differ. (ChemMon 2026 p120)
<!-- rule: DOM-004 cm2026:133 vmpr requirement severity=error topic=origin depends=VM-009 -->
- CHEMON76 is a VMPR error if multiple samples in one `sampEventId` have different `sampMatCode` F01 codes. (ChemMon 2026 p133)
<!-- rule: DOM-005 cm2026:138 vmpr requirement severity=error topic=matrix depends=VM-008 -->
- CHEMON92 requires both VMPR matrix bases in VetDrugRes (error). See [[vmpr-legislative-mapping]] for subsequent grouping. (ChemMon 2026 p138)
<!-- rule: DOM-006 cm2026:129 chemmon requirement severity=error topic=baby-food -->
- CHEMON55 requires an `A03PV` descendant for `progLegalRef` N028A or N318A (error). (ChemMon 2026 p129)
<!-- rule: DOM-007 cm2026:87,131 vmpr conflict severity=error topic=baby-food -->
- For the VMPR exclusion N371A, p87 covers baby foods under `A03PV` while the CHEMON63 error names only `A03PZ` (infant formulae, powder). Flag the discrepancy. Annual-report inclusion and record validation are separate. See [[pesticides-foodex2]]. (ChemMon 2026 p87, p131)
<!-- rule: DOM-008 cm2026:131 chemmon requirement severity=error topic=origin-country -->
- CHEMON64 is an error for an invalid `origCountry` and `sampMatCode` combination under N317A. Verify the pair using the reported origin. (ChemMon 2026 p131)

## Common Mandatory Or Recommended Facets

<!-- rule: DOM-009 cm2026:33 vmpr requirement topic=origin depends=VM-004,VM-005 -->
- For ordinary VMPR animal products, `F01` and `F02` must be present, implicit or explicit. Write out only what the base term lacks. Derivatives such as dried hen egg need the missing source added when allowed. Feed, water and processed composites have separate rules. (ChemMon 2026 p33)
<!-- rule: DOM-010 wiki+cm2026:33,37-38+br vmpr interpretation topic=origin depends=VM-006,VM-024 -->
- Wiki interpretation, not EFSA text: add a missing VMPR source only where permitted. A derivative needs one valid F27 to allow F01. A composite takes neither explicitly. See [[vmpr-foodex2]] for cases where the requirements conflict. (ChemMon 2026 p33, p37-38, BR03/04/06/07)
<!-- rule: DOM-011 cm2026:33 vmpr requirement topic=wild depends=VM-007 -->
- For VMPR wild or hunted samples, add explicit `F21.A07RY`. (ChemMon 2026 p33)
<!-- rule: DOM-012 cm2026:36 vmpr requirement topic=specimens depends=VM-010 -->
- For VMPR non-food animal matrices using `A0C60`, explicitly supply `F01` and `F02`. (ChemMon 2026 p36)
<!-- rule: DOM-013 cm2026:37-38,137 vmpr requirement severity=warning topic=plan-3 depends=VM-022 -->
- For VMPR Plan 3 processed imports choose one `F33` in the VMPR sublist under `A1ANN`. CHEMON91 is a warning. (ChemMon 2026 p37-38, p137)
<!-- rule: DOM-014 cm2026:36 vmpr requirement topic=feed depends=VM-016 -->
- For VMPR feed with implicit `F23.A07VF`, select the appropriate explicit sheep/goat child in [[vmpr-foodex2]]. (ChemMon 2026 p36)
<!-- rule: DOM-015 cm2026:36-37 vmpr requirement topic=casings depends=VM-020 -->
- For VMPR edible casings, use `A0F1J` with explicit `F27` when including the source commodity. (ChemMon 2026 p36-37)
<!-- rule: DOM-016 cm2026:38-39,123 additives requirement severity=error topic=legislative-class depends=ADD-004 -->
- Food additives/flavourings require the relevant `F33`, explicit if missing (CHEMON39). (ChemMon 2026 p38-39, p123)
<!-- rule: DOM-017 cm2026:38-39,135-136 additives recommendation severity=warning review=2027 topic=physical-state depends=ADD-012,ADD-014 -->
- In the listed [[additives-flavourings-foodex2]] categories, `F03` is highly recommended when missing (CHEMON86). (ChemMon 2026 p38-39, p135-136)
<!-- rule: DOM-018 cm2026:42,91,117 contaminants requirement severity=error topic=acrylamide depends=OCC-007 -->
- For acrylamide (`RF-00000410-ORG`), CHEMON12 requires explicit acrylamide `F33` (error). An implicit additive class is a different sublist. (ChemMon 2026 p42, p91, p117)
<!-- rule: DOM-019 cm2026:58,103+scallops contaminants guidance topic=scallops depends=SCA-004,SCA-005,SCA-008 -->
- See [[domoic-acid-scallops]] for the matrix and recommended text. GBR15 requires text for Other. Report `origFishAreaCode` from FAREA where possible. (ChemMon 2026 p58, p103)
<!-- rule: DOM-020 cm2026:45 contaminants requirement topic=cooking-extent depends=OCC-009 -->
- For furans and acrylamide, Table 4 requires heat-treatment information under `F17`. Flag missing cooking extent without guessing. (ChemMon 2026 p45)
<!-- rule: DOM-021 cm2026:98,117 contaminants requirement severity=error topic=packaging depends=OCC-012 -->
- Bisphenol analysis requires `F19` (CHEMON14, error). (ChemMon 2026 p98, p117)
<!-- rule: DOM-022 cm2026:45-46 contaminants recommendation topic=packaging -->
- For phthalates, report `F19` packaging material on packed food. For food sold unpacked, use `F10.A18PX` instead. (ChemMon 2026 p45-46)
<!-- rule: DOM-023 cm2026:41,137 chemmon check severity=warning review=2027 topic=copper depends=OCC-022 -->
- For copper (`RF-0102-001-PPP`), CHEMON90_a warns if both `F20` and `F28` are missing. Confirm the planned 2027 error in the next edition. See [[contaminants-foodex2]] and [[pesticides-foodex2]]. (ChemMon 2026 p41, p137)
<!-- rule: DOM-024 cm2026:134 chemmon check severity=warning topic=packaging -->
- CHEMON83 warns if food reported as unpacked (`F10.A18PX`) includes `F18` or `F19`. (ChemMon 2026 p134)
<!-- rule: DOM-025 cm2026:45 contaminants requirement topic=fat-weight depends=OCC-010 -->
- For contaminants, report `F07` fat content with fat-weight results (B003A). (ChemMon 2026 p45)
<!-- rule: DOM-026 cm2026:39,137 additives recommendation severity=warning topic=target-consumer depends=ADD-015 -->
- For additives or flavourings in category 13, `F23` is highly recommended when missing. CHEMON89 warns. Include the known target consumer, including infants under 12 months where applicable. (ChemMon 2026 p39, p137)

<!-- Source: ChemMon 2026 Table 8 p91, p93, p95-97 -->
<!-- rule: DOM-027 cm2026:91,93,95-97,118 contaminants recommendation depends=OCC-015,OCC-016 -->
The substance-specific `F04` (selected acrylamide product groups), `F28` (arsenic in rice, chlorates, perchlorates and quaternary ammonium compounds), `F19` (PAH marketed packaging), and `F21` (mycotoxins) recommendations are detailed in [[contaminants-foodex2]]. Preserve their recommended status and their matrix/domain scope; the guidance does not make every omitted recommendation a blocking FoodEx2 error. Ordinary descriptor membership, term-type and cardinality checks still apply.

## Worked Examples

<!-- rule: DOM-028 cm2026:36 vmpr example topic=specimens depends=VM-033 -->
- VMPR cow hair `A0C60#F02.A0ESP` lacks the animal source. Complete it as `A0C60#F02.A0ESP$F01.A057E`. (ChemMon 2026 p36)
<!-- rule: DOM-029 wiki+cm2026:33,37+observed+br vmpr interpretation topic=plan-3 depends=VM-028 -->
- VMPR whey protein in Plan 3 is printed as `A02PS#F33.A1ANY`. Adding F01 alone fails BR06 with MTX 17.2. Flag the conflict without inventing F27. (ChemMon 2026 p33, p37)
<!-- rule: DOM-030 map:5-6 vmpr example topic=wild depends=MAP-013 -->
- Hunted VMPR game without `F21.A07RY` cannot trigger the downstream wild flag. (VMPR mapping p5-6)
<!-- rule: DOM-031 cm2026:39-40 additives example topic=legislative-class depends=ADD-018 -->
- For additives, red wine `A03MX` already has an implicit legislative category. Plain omelette needs `A03YN#F33.A0C33` when that class is absent. (ChemMon 2026 p39-40)
<!-- rule: DOM-032 cm2026:42,91,117 contaminants example topic=acrylamide depends=OCC-007 -->
- For acrylamide on potato crisps made from fresh potatoes use `A011L#F33.A169D`. The implicit additive class `A0C1A` in MTX 17.2 does not cover the acrylamide class. (ChemMon 2026 p42, p91, p117)

## Relevant Policy

- [[policy-contract]] `C07` and `C08` still govern domain overlays: even when a workflow requires explicit facets, the facet family and duplication logic must stay consistent with the chosen food type.
- [[policy-contract]] Decision Procedure step 5 is the main hook for this page. Apply these checks as a final domain overlay after ordinary FoodEx2 coding decisions have already been made.

## Relevant Business Rules

- `BR14` and `BR15`: context-specific validation paths such as ICT / DCF. See [[business-rules]].
- Domain overlays here should still be read alongside the core `BRxx` validator rules. Use [[business-rules]] as the canonical rule index when a domain case activates validation constraints.
