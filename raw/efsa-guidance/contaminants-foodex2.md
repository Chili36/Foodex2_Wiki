---
title: "FoodEx2 In Contaminants Monitoring"
select_when: >-
  The case is reported under contaminants or occurrence monitoring and needs
  substance-specific facets: arsenic/rice or chlorate processing, PAH packaging,
  acrylamide ingredients and legislative class, mycotoxin production method,
  cooking extent, fat content, target consumer, or sample preparation that
  differs from the pesticide interpretation.
source_tier: "mixed"
sources:
  - "EFSA Supporting Publications - 2026 - Chemical monitoring reporting guidance  2026 data collection.pdf"
  - "EFSA Supporting Publications - 2025 - Chemical monitoring reporting guidance  2025 data collection.pdf"
  - "Reportable Scallops list of FoodEx2 codes - MTX.xlsx"
  - "business_rules.md"
  - "domoic_acid_scallops_mtx.csv"
related:
  - "[[chemical-monitoring-foodex2]]"
  - "[[pesticides-foodex2]]"
  - "[[domoic-acid-scallops]]"
  - "[[domain-specific-validation]]"
  - "[[facet-coding-rules]]"
  - "[[implicit-vs-explicit-facets]]"
last_updated: "2026-12-28"
---

# FoodEx2 In Contaminants Monitoring

<!-- Source: ChemMon 2026 FoodEx2 mapping section; ChemMon 2026 Table 8 introduction; ChemMon 2026 CHEMON12; ChemMon 2026 p13, p41, p137 copper sample preparation -->
## Use Only When Contaminants Context Is Active

<!-- rule: OCC-001 wiki+cm2026:87-98,150-151 contaminants policy -->
- This page is a conditional domain overlay. Use it when the request, reporting context, legal reference, parameter hierarchy, or candidate collection indicates contaminants monitoring.
<!-- rule: OCC-002 wiki+cm2026:87-98,150-151 contaminants policy -->
- Typical activation signals include contaminants, occurrence, `OCC`, `chemAnalysis`, pyrrolizidine alkaloids, acrylamide, domoic acid, furans, bisphenols, phthalates, heavy metals, or a contaminants-domain candidate set.
<!-- rule: OCC-003 wiki+cm2026:150-151 contaminants policy -->
- Do not apply pesticide MATRIX constraints to contaminants cases unless the request explicitly says the result is also being reported in the pesticide domain.

## Domain Boundary

<!-- rule: OCC-004 cm2026:32 contaminants guidance -->
- Contaminants coding still starts with ordinary FoodEx2 base-term selection from the MTX reporting hierarchy.
<!-- rule: OCC-005 cm2026:87-98 contaminants guidance -->
- Contaminants workflows can add substance-specific mandatory or recommended details. These requirements are updated in ChemMon guidance and should be treated as reporting overlays, not as universal FoodEx2 syntax.
<!-- rule: OCC-006 wiki+cm2026:32,56 contaminants policy -->
- If a contaminant case names a botanical species or variety that is not available as a returned FoodEx2 candidate, use the best valid FoodEx2 candidate for the contaminants context and preserve the extra detail outside the code where the reporting workflow allows free text.

## High-Impact Rules

<!-- rule: OCC-007 cm2026:42,91,117 contaminants requirement severity=error topic=acrylamide -->
- CHEMON12 requires an explicit `F33` acrylamide class for acrylamide (`RF-00000410-ORG`, error if missing). An implicit additive class does not satisfy this. For potato crisps made from fresh potatoes, `A011L#F33.A169D` adds the AC class alongside implicit FA class `A0C1A` in MTX 17.2. (ChemMon 2026 p42, p91, p117)
<!-- rule: OCC-008 cm2026:58,103+scallops contaminants guidance topic=scallops depends=SCA-004,SCA-005,SCA-008 -->
- For domoic acid in scallops, use [[domoic-acid-scallops]] for the matrix and recommended text. GBR15 requires `sampMatText` for `F26.A07XE` Other. Include `origFishAreaCode` from FAREA where possible. (ChemMon 2026 p58, p103)
<!-- rule: OCC-009 cm2026:45 contaminants requirement topic=cooking-extent -->
- For furans and acrylamide, Table 4 requires heat-treatment information under `F17`. Flag missing cooking extent without inferring it from a method alone. (ChemMon 2026 p45)
<!-- rule: OCC-010 cm2026:45 contaminants requirement topic=fat-weight -->
- For results expressed as fat weight (`B003A`), report `F07` fat content. (ChemMon 2026 p45)
<!-- rule: OCC-011 cm2026:94 contaminants requirement topic=mycotoxins -->
- For mycotoxins, detailed grain classification is mandatory for food and feed. Choose the most specific supported matrix, especially for cereals and infant foods. (ChemMon 2026 p94)
<!-- rule: OCC-012 cm2026:45-46,98,117 contaminants requirement severity=error topic=packaging -->
- Bisphenol analysis requires `F19 Packaging-material` (CHEMON14, an error when missing). Phthalate analysis relies on it for packed food; food that was not packed takes `F10.A18PX` instead. See [[packaging-facets]]. (ChemMon 2026 p45-46, p98, p117)
<!-- rule: OCC-013 cm2026:48-49 contaminants guidance topic=target-consumer -->
- `F23` can indicate the age of the target consumer, e.g. infants. (ChemMon 2026 p48-49)

<!-- Source: ChemMon 2026 Table 8 p91, p93, p95-97 -->
## Substance-Specific Recommended Detail

<!-- rule: OCC-014 wiki+cm2026:91,93,95-97,118 contaminants policy -->
These recommendations apply only to the named substance and matrix context. They supplement the ordinary base-term and facet rules; they are not universal requirements or automatic grounds for rejecting an otherwise valid code. Retain the mandatory acrylamide `F33` requirement separately.

<!-- rule: OCC-015 cm2026:91,93,95-97,117-118 contaminants recommendation -->
| Context | Recommended FoodEx2 detail | Source |
| --- | --- | --- |
| Arsenic and derivatives: rice grains for human consumption | `F28` should distinguish unprocessed from processed rice; describe known treatment and whether the sample is dehydrated. Preserve the type of rice. | ChemMon 2026 Table 8 p95-96, CHEMON18 |
| Arsenic and derivatives: rice-based products or algae | Use `F04` to identify rice in rice-based products, and describe the algae in algae-based foods for special nutritional use. For seaweed, identify the presence of Hijiki when known. | ChemMon 2026 Table 8 p95-96 |
| Chlorates and perchlorates | Report `F28` with at least processed/unprocessed information, or the most appropriate known treatment, such as blanching or deep-freezing. | ChemMon 2026 Table 8 p97, CHEMON19 |
| Polycyclic aromatic hydrocarbons (PAH) | Report `F19` for the material of the container or wrapper holding the product as marketed. The laboratory sample container is a separate matter. See [[packaging-facets]]. | ChemMon 2026 Table 8 p93, CHEMON15 |
| Acrylamide: potato crisps; pre-cooked French fries/potato products for home cooking; breakfast cereals excluding muesli and porridge; dry substitute coffee; baby foods other than processed cereal-based foods | Provide ingredient detail in `F04` for these listed groups, in addition to the required `F33`. See [[ingredient-facets]] for ingredient-versus-source legality. | ChemMon 2026 Table 8 p91 |
| Mycotoxins | Report whether the product comes from traditional (non-organic) or organic farming using `F21`, when known. | ChemMon 2026 Table 8 p95, CHEMON17 |

<!-- rule: OCC-016 cm2026:118 contaminants recommendation severity=warning topic=qacs -->
- For quaternary ammonium compounds (QACs), `RF-1078-001-PPP` and its children, missing process F28 also triggers the CHEMON19 warning. (ChemMon 2026 p118)
<!-- rule: OCC-017 cm2026:92 contaminants recommendation topic=acrylamide -->
- For acrylamide, recommended sample text includes frying mode for crisps, fresh or frozen state and starting material for home-cooked potato products, fermentation for crispbread and roasting degree for coffee. Include relevant preparation or reconstitution conditions with the result. (ChemMon 2026 p92)
<!-- rule: OCC-018 cm2026:92-93 contaminants recommendation topic=furan -->
- For furan, if analysed as consumed, describe that state in the analysed matrix. Report cooking time, temperature and handling where available. These details are recommended. (ChemMon 2026 p92-93)
<!-- rule: OCC-019 cm2026:44 contaminants recommendation topic=ingredients -->
- For compound infant foods, ready-made meals, supplements and herb or spice mixes, Table 4 recommends F04 ingredient detail. (ChemMon 2026 p44)
<!-- rule: OCC-020 wiki+cm2026:56 contaminants policy -->
- These recommendations do not justify inventing a treatment, ingredient, species or production method. Use available sample information and catalogue-confirmed descriptors; retain otherwise uncodeable detail in the appropriate text field.
<!-- rule: OCC-021 wiki+br+cm2026:33 contaminants policy -->
- Preserve the correct food type and ordinary facet legality. Do not add a broad `processed` descriptor over a more specific implicit process, change a derivative into a raw commodity to attach `F28`, or use `F04` to replace the constitutive `F27` source of a derivative. For a source recommendation that cannot be expressed legally on the chosen term, retain the detail for reporting review rather than manufacture an invalid code.

## Pesticide Contrast

<!-- rule: OCC-022 cm2026:41,137 chemmon check severity=warning collection=2026 topic=copper review=2027 replaces=OCC-023 -->
- EFSA rule: copper results (`RF-0102-001-PPP`) require sample preparation detail by domain. CHEMON90_a is a warning in 2026 when both `F20` and `F28` are missing. An error is announced for 2027, subject to confirmation in that edition. (ChemMon 2026 p41, p137)
<!-- rule: OCC-023 cm2025:129+cm2026:137 chemmon forecast status=superseded collection=2025 review=2026 topic=copper -->
- Historical forecast for CHEMON90_a in the 2025 edition: the predicted escalation to an error for 2026 was superseded by the warning in the 2026 collection. (ChemMon 2025 p129, ChemMon 2026 p137)
<!-- rule: OCC-024 cm2026:137 chemmon forecast status=pending collection=2026 review=2027 topic=copper depends=OCC-022 -->
- The proposed CHEMON90_a change to an error for 2027 awaits confirmation in that collection's guidance. (ChemMon 2026 p137)
<!-- rule: OCC-025 cm2026:137 chemmon requirement severity=error topic=copper -->
- CHEMON90_b is a separate error in 2026 for missing measurement uncertainty when `resType=VAL`. (ChemMon 2026 p137)

<!-- rule: OCC-026 cm2026:41 chemmon guidance topic=copper depends=OCC-022 -->
| Copper in | Contaminants | Pesticide residues |
| --- | --- | --- |
| Citrus, potatoes, and miscellaneous fruits and cucurbits with inedible peel | without peel `F20.A07QF` | with peel `F20.A07QE` |
| Chestnuts | without shell `F20.A07QD` | with shell `F20.A07QC` |
| Stone fruits | without stone `F20.A07QK` | with stone `F20.A07QJ` |
| Sweet corn | kernels without cob `F20.A07RF` | kernels with cob `F20.A07RE` |
| Coffee beans | roasted `F28.A07GY` | green beans |
| Muscle of animal origin | with fat `F20.A0F4T` | trimmable fat removed `F20.A0F4V` |
| Fruits, roots and tubers, bulbs, fruiting, brassica, leafy, legume and stem vegetables, and fungi | washed `F28.A07JG` | not washed, no code |

<!-- rule: OCC-027 wiki+cm2026:41 chemmon interpretation topic=copper depends=OCC-026 -->
- Wiki interpretation, not EFSA text: the facet records what was done to the sample. If a potato was both peeled and washed, retain both facts. If the source states a different preparation, code what it states. The table is for copper only.
<!-- rule: OCC-028 wiki+cm2026:41 contaminants policy topic=copper depends=OCC-026 -->
- These contrasts are domain-specific. If the domain is contaminants, do not borrow pesticide preparation assumptions merely because the substance also appears in pesticide legislation.

## Worked Signals

<!-- rule: OCC-029 cm2026:42,91,117 contaminants example topic=acrylamide depends=OCC-007 -->
- French fries from fresh potatoes analysed for acrylamide take the AC class in `A0BYV#F33.A169H`. (ChemMon 2026 p42, p91, p117)
<!-- rule: OCC-030 scallops+csv contaminants example topic=scallops depends=SCA-004 -->
- Domoic acid in scallops should use the species-and-part row from [[domoic-acid-scallops]] instead of a generic scallop code when the source sample identifies the analysed matrix.
<!-- rule: OCC-031 cm2026:41 contaminants example topic=copper depends=OCC-026 -->
- Copper in citrus fruit under contaminants should follow the contaminants preparation assumption, not the pesticide-residue with-peel assumption.
<!-- rule: OCC-032 wiki+cm2026:150-151 contaminants example -->
- Pyrrolizidine alkaloids in herbal infusion material should use the contaminants-context candidate set. Do not force the term into a pesticide Annex I MATRIX result unless pesticide reporting is explicit.

## Relevant Policy

- [[domain-specific-validation]] lists the contextual validation checks that turn these recommendations into blocking or warning behavior.
- [[pesticides-foodex2]] is separate because legal MATRIX mapping and sample-preparation assumptions can differ.
- [[implicit-vs-explicit-facets]] still applies unless a contaminants rule explicitly overrides it.
