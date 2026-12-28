---
title: "Process Facets"
select_when: >-
  The case involves a treatment or process: whether it belongs in the base term
  or an explicit F28 facet, whether a cooked or treated raw commodity keeps its
  raw base or an existing processed group covers it, and which descriptor
  applies (heating, preservation, drying, fermentation, coating, grinding or
  milling, powder by process rather than F03, draining, popping).
source_tier: "mixed"
sources:
  - "EFSA Supporting Publications - 2019 -  - FoodEx2 maintenance 2016‐2018.pdf"
  - "reports/issue-95/catalogue.md"
  - "EFSA Supporting Publications - 2026 - Chemical monitoring reporting guidance  2026 data collection.pdf"
  - "EFSA Supporting Publications - 2016 -  - FoodEx2 annual maintenance 2015.pdf"
  - "EFSA Supporting Publications - 2021 -  - FoodEx2 maintenance 2020.pdf"
  - "EFSA Supporting Publications - 2026 -  - FoodEx2 maintenance 2025.pdf"
  - "EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf"
  - "EFSA IDATA reply - turmeric powder.txt"
  - "EFSA Supporting Publications - 2023 -  - FoodEx2 maintenance 2022.pdf"
  - "FoodEx2 codification guidance_2025_12_v3.pdf"
  - "business_rules.md"
related:
  - "[[facet-coding-rules]]"
  - "[[base-term-selection]]"
  - "[[code-string-format]]"
  - "[[maintenance-2025]]"
last_updated: "2026-12-28"
---

# Process Facets

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf p20, p44, p46-47, p58, p78-83 -->
## Rule Of Use

<!-- rule: PROC-001 core:44,46-47,58 general guidance -->
- Add `F28` only when the treatment makes the difference. If the derivative base term already implies the process, do not restate it. Read this together with [[base-term-selection]] when deciding whether the process belongs in the base term or in an explicit facet. (EFSA guidance p44, p46-47, p58)
<!-- rule: PROC-002 core:46-47 general guidance -->
- `F13-F16` are largely deprecated; use `F28`. The general "implicit vs explicit" boundary is summarized in [[implicit-vs-explicit-facets]], and the string syntax is in [[code-string-format]]. (EFSA guidance p46-47)

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf pp41-44, p78 Table A2; EFSA Supporting Publications - 2026 - Chemical monitoring reporting guidance  2026 data collection.pdf p33, pp49-50, p97, p118; reports/issue-95/catalogue.md MTX 17.2 scope notes -->
## Raw, Unprocessed And Default Processing Status

<!-- rule: PROC-003 core:41-44+cm2026:33,49-50 general guidance topic=processing-status -->
- Start with the unprocessed primary commodity. A raw commodity (`termType r`) can keep its base after a permitted treatment. Decide what the base covers from its scope, the normal form of the food and the reporting domain. A base term alone can be sufficient when its implicit information describes the sample. (EFSA guidance p41-44; ChemMon 2026 p33, p49-50)
<!-- rule: PROC-004 wiki+core:41-44+cm2026:33,49-50 general interpretation topic=processing-status depends=BASE-014 -->
- Wiki interpretation, not EFSA text: omit a redundant `F28` when a stated `raw`, `uncooked`, `fresh` or `unprocessed` merely confirms the normal state of the chosen base. For ordinary raw carrots, use `A00QH` alone. Keep each genuine treatment, such as freezing in `A00QH#F28.A07KQ`. This follows the starting-point and implicit-information principles above.
<!-- rule: PROC-005 wiki+core:78 general interpretation topic=processing-status -->
- Wiki interpretation, not EFSA text: `F28.A07HS` (Raw, no heat treatment) records absence of heat. Use it when that fact is known, relevant and otherwise missing, including on an appropriate derivative or composite. Grinding can coexist with absence of heat. Neither grinding nor the word “uncooked” alone proves that no heat was applied. (EFSA guidance p78, MTX 17.2 scope notes)
<!-- rule: PROC-006 wiki+core:78 general observation topic=processing-status -->
- `F28.A0C0S` (Unprocessed) uses the reporting domain’s definition. A treatment may leave the characteristics relevant to that domain unchanged. Absence of heat alone does not establish unprocessed status. (EFSA guidance p78, Table A2; MTX 17.2 scope notes)
<!-- rule: PROC-007 wiki+core:78 general interpretation topic=processing-status depends=PROC-005,PROC-006 -->
- Wiki interpretation, not EFSA text: plain cow milk `A02LV` has no implicit heat status. If raw milk explicitly means no heat treatment and that distinction matters, `A02LV#F28.A07HS` preserves it. Use `A02LV#F28.A0C0S` only when the evidence supports the domain’s separate unprocessed definition. (MTX 17.2 scope notes and inherited facets)
<!-- rule: PROC-008 cm2026:97,118 chemmon recommendation severity=warning -->
- In ChemMon for chlorate, perchlorate and quaternary ammonium compounds (QACs) including their children, CHEMON19 recommends reporting at least processed or unprocessed status. Omitting it triggers a warning. Prefer a more specific treatment when known. See [[contaminants-foodex2]] and [[domain-specific-validation]]. (ChemMon 2026 p97, p118)

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf pp42-43; EFSA Supporting Publications - 2016 -  - FoodEx2 annual maintenance 2015.pdf p15; reports/issue-95/catalogue.md MTX 17.2 -->
## Fresh Herbs And Normally Dried Spices

<!-- rule: PROC-009 core:42-43 general example -->
- For culinary herbs sold both fresh and dried, use the raw base for the fresh herb and a derivative for the dried herb. Fresh sage is `A00YH`. Dried sage is `A017L`, which already carries drying.
<!-- rule: PROC-010 core:42-43 general guidance -->
- For spices and herbal infusion materials normally marketed dry or semi-dry, the raw base covers ordinary drying. Dried turmeric root is `A01AC`. Fresh turmeric root departs from that default and requires `A01AC#F28.A0C0S`. Neither `F28.A07HS` nor the qualitative freshness descriptor `F10.A166Y` substitutes for this process descriptor.
<!-- rule: PROC-011 m2015:15+core:42-43+cm2026:53 general guidance topic=tea -->
- See [[base-term-selection]] for the separate tea rule and the ChemMon dry camomile example. (EFSA guidance p42-43; 2015 maintenance p15)

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf p43-44 Table 22, p52 section 5.9 -->
## Processes Applied Directly To Raw Commodities

<!-- rule: PROC-012 core:43-44+m2015:17+m2016-2018:16 general guidance -->
- A treatment that does not create a new derivative nature is added to a raw-commodity base as an explicit `F28`; the base stays a raw primary commodity. Table 22 lists the processes normally applied this way. It is explicitly non-exhaustive, and only in rare, mostly legacy cases does a specific group for one of these processes exist (EFSA named boiled and baked potato; both groups have since been dismissed). The generic descriptors processed, preserved and semi-preserved name no specific process and are outside this rule. (EFSA guidance p43-44, Table 22)
<!-- rule: PROC-013 core:44 general guidance -->
- Table 22 covers physical division and dimension reduction (`A07KT` portioning, `A07KV` slicing, `A07KX` dicing/stripe-cutting, `A07KY` mincing/chopping/cutting, `A07KZ` grating, `A07LA` grinding/milling/crushing, `A0C6N` pulping/mashing), physical decontamination, lowering temperature, thermal preservation, **cooking and similar thermal preparation (`A0BA1` and its children: blanching, boiling, steaming, stewing, frying, baking, roasting, grilling, toasting)**, aseptic filling, vacuum-packing, and breading, battering, glazing/icing, sugar, chocolate or nut coating. Cooking is therefore not a derivative-creating process by default: a roasted, boiled or baked raw commodity normally keeps its raw base with the cooking descriptor in `F28`, unless an existing group covers the cooked product (see below). (EFSA guidance p44, Table 22)
<!-- rule: PROC-014 core:43-44 general guidance -->
- Table 22 names where derivative groups exist for these processes: some minced-meat groups; grain milling with separation, which creates grain derivatives with their own milling descriptors; mashing with separation and cooking, which leads to purée groups in some plant derivatives; frying or roasting potatoes; cooking eggs; and caramelisation/browning, e.g. in sugar and milk. These are examples, not a closed list: the table is titled as examples for which groups have "generally" not been created, its cooking row reads "with some exceptions", and a few legacy groups existed. (EFSA guidance p43-44, Table 22)
<!-- rule: PROC-015 m2015:17+m2016-2018:16 general change -->
- EFSA rule: boiled potatoes are coded as `A00ZT#F28.A07GL`, because boiling does not create a new nature. The groups `A011P` Potato boiled, `A011R` Potato baked and `A003E` Rice grain, parboiled were dismissed. Baked potatoes are `A00ZT#F28.A07GX` (MTX 17.2 scope note of `A011R`). French fries keep their own group, `A0BYV`. (2015 maintenance p17; 2016-2018 maintenance p16 Table 7)
<!-- rule: PROC-016 core:43-44,58+br general guidance -->
- So check the catalogue rather than the list. When an existing group's scope covers the processed product, select it and do not reconstruct the food from a raw commodity plus `F28`; step back to [[base-term-selection]]. When no applicable group covers it, keep the raw base and add the known process. (EFSA guidance p43-44, p58; Business Rules `BR19`)
<!-- rule: PROC-017 core:52 general recommendation -->
- When wording can be represented either as a changed physical state or as the treatment that produced it, give priority to the treatment when in doubt. Where both add information and are legal, the guidance suggests reporting both. (EFSA guidance p52, section 5.9)

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf p15-16, p43-44 Table 22, p48, p58-59; EFSA IDATA reply - turmeric powder.txt -->
## Physical Division And Derivative Production

<!-- rule: PROC-018 core:43-44 general guidance topic=grinding -->
- Physical division or size reduction does not automatically require a derivative base. EFSA lists grinding/milling/crushing (`F28.A07LA`) among processes normally applied directly to raw commodities. Where the raw base covers the food and no applicable derivative group covers the resulting product, retain the raw base and add the known, permitted process if it is not already implicit. Some physical-division products have their own groups; check the actual catalogue scope rather than inferring food type from the word "ground" or "powder". (EFSA guidance p43-44, Table 22)
<!-- rule: PROC-019 core:15-16,44,48,58-59 general guidance topic=grinding -->
- Distinguish simple grinding from grain milling associated with separation and production of recognised derivatives such as flours, bran or groats. Those products use an applicable derivative base; the specific grain-milling descriptors (`A0C03`, `A0C09`, `A0C0A`) are distinct from physical division `A07LA`. A missing species-specific derivative does not justify raw plus grinding when a suitable generic derivative covers the product; use the appropriate origin facets. (EFSA guidance p15-16, p44, p48, p58-59)
<!-- rule: PROC-020 wiki+core:43-44+br general interpretation topic=grinding -->
- Wiki interpretation, not EFSA text: `F03` powder describes a physical state. Ground food supplies evidence of grinding, a process (`F28.A07LA`). A `BR13` rejection alone does not require a derivative base or justify replacing `F03` with `F28`. Check [[term-type-facet-constraints]] and [[base-term-selection]]. (EFSA guidance p43-44, Business Rules `BR13`, `BR19`)
<!-- rule: PROC-021 idata general example topic=grinding -->
- EFSA IDATA clarification for turmeric powder — turmeric roots plus grinding, `A01AC#F28.A07LA`. (EFSA IDATA reply, turmeric powder)
<!-- rule: PROC-022 wiki+idata+core:43-44 general interpretation topic=grinding depends=PROC-018,PROC-021 -->
- Wiki interpretation, not EFSA text: extend the turmeric example to another identified food described as powder only when the raw base covers it, no applicable derivative group exists and the source gives no other process. A spray-dried extract, for example, needs separate assessment.

## Air-Frying

<!-- rule: PROC-023 m2022:12 general change topic=air-frying -->
- `F28.A18TD` Air-frying uses circulating hot air without immersion in oil. It belongs under `A0BA1` Cooking and similar thermal preparation processes. Use this specific treatment when documented, relevant and not already implicit. (2022 maintenance p12 Figure 2)

<!-- Source: EFSA Supporting Publications - 2026 -  - FoodEx2 maintenance 2025.pdf p14, Tables 3-4 -->
## Cooking Detail Added Or Revised In Maintenance 2025

<!-- rule: PROC-024 m2025:14 general change -->
| Descriptor | Interpretation |
| --- | --- |
| `F28.A1B1L Boiling and draining` | Boiling followed by draining; a child of `A07GL Boiling`. |
| `F28.A1B1M Boiling and undraining` | Boiling without draining; a child of `A07GL Boiling`. |
| `F28.A1B1K Popping` | Dry high-heat agitation that bursts the grain's outer skin and changes its shape. |
| `F28.A07GK Scalding` | Revised to a core term directly under `A0BA1 Cooking and similar thermal preparation processes`. |
| `F28.A07GQ Pressure cooking` | Revised to a core term directly under `A0BA1`; do not restrict its meaning to the old steaming grouping. |

<!-- rule: PROC-025 m2025:14+core:43-44,58 general guidance -->
Use the specific descriptor only when the treatment is known, relevant and not already implicit. These changes do not permit rebuilding a standard derivative from a raw base plus F28. Current catalogue scope and [[process-validation-rules]] govern the finished code. `A07GP` is named `Steaming without pressure`. (2025 maintenance p14)

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf p78-83 -->
## Appendix A2 Codes

<!-- rule: PROC-026 core:78-83+m2025:14 history guidance status=historical -->
This is a historical reference to the 2015 Appendix A2. Later name and hierarchy changes, including scalding and pressure cooking above, take precedence when interpreting current candidates. Use the current catalogue for exact membership and scope.

<!-- rule: PROC-027 core:78 history definition status=historical -->
- Generic: `A07HS raw`, `A0C0S unprocessed`, `A0C0R processed`, `A0CHR batch`, `A0CHS continuous`, `A0CHV preserved`, `A066E semi-preserved`.
<!-- rule: PROC-028 core:78 history definition status=historical -->
- Physical division: `A07KT portioning`, `A07KV slicing`, `A07KX dicing`, `A07KY mincing/chopping/cutting`, `A07KZ grating`, `A07LA grinding/milling/crushing`, `A0C6N pulping/mashing`, `A0C0K maceration`.
<!-- rule: PROC-029 core:78-79 history definition status=historical -->
- Non-nature-changing preservation:
  - Cleaning: `A07JB physical decontamination`, `A0BZG aspiration`, `A0BZL desliming`, `A07JE cleaning`, `A07JF brushing`, `A07JG washing`, `A07JH centrifugal clean`, `A0CSQ sanitizing`
  - Pressure and filtration: `A07JC pascalisation`, `A07JD micro-filtering`
  - Irradiation: `A07JJ irradiation`
  - Cold: `A07KP chilling`, `A07KQ freezing`, `A07KR IQF`
  - Thermal: `A07HT thermisation`, `A07HV pasteurisation`, `A07HX high pasteurisation`, `A07HY UHT`, `A07HZ sterilisation`, `A07JA hot fill`
<!-- rule: PROC-030 core:79 history definition status=historical -->
- Cooking and thermal prep (normally applied directly to the raw commodity; see Processes Applied Directly To Raw Commodities):
  - Water: `A07GF blanching`, `A07GG/GH/GJ/GK/GL` water-cooking, `A07GM stewing`, `A07GP/GQ` steaming
  - Dry heat: `A07GR/GS/GT/GV` frying, `A07GX baking`, `A07GY roasting`, `A0EJY/A07GZ/A07HA` grilling, `A07HC toasting`
  - Other: `A07HB microwave-cooking`, `A0CRA infra-red micronisation`, `A07HD-A07HH` reheating, `A07HJ caramelization/browning`
<!-- rule: PROC-031 core:79-80 history definition status=historical -->
- Packing and preservation with substances: `A0BYN aseptic filling`, `A0BYP canning/jarring`, `A07JK vacuum-packing`, `A07JP salt`, `A0F2N brining`, `A07JQ/A07JR` sugar-preserving/candying, `A07JS` preserving additives, `A0CER` alcohol, `A07JV` smoking
<!-- rule: PROC-032 core:80-81 history definition status=historical -->
- Chemical, biological, phase and water change:
  - Chemical: `A07LQ alkalizing`, `A07JM acidifying`, `A07LR bleaching`, `A07JN carbonating`, `A07JT marinating`, `A07KC` pickling, `A0CRH seasoning`
  - Biological: `A07LX hydrolysis`, `A07LT hydrogenation`, `A0CQZ/A07JY/A07JZ/A07KA` fermentation family, `A07KB enzyme treatment`, `A07KD curing`, `A0C6F ripening`, `A0C0L malting`
  - Phase and mechanical: `A07LE aerating`, `A07LY aerosol pressurizing`, `A0CRK stirring`, `A0C0J liquefying`, `A0BZJ condensation`, `A0C0H melting`, `A07LF extrusion`, `A07LG flaking`, `A07LH flattening`, `A07LJ homogenizing`, `A07LK parboiling`, `A07LL puffing`, `A07LM texturing`, `A07XZ instantisation`, `A0C0G gelling`, `A0C0F micronisation`, `A07XY granulation`, `A0BZX pelleting`, `A07LN juicing`, `A07LP coagulating`
  - Drying: `A07KL semi-drying`, `A07KG drying`, `A07KH freeze-drying`, `A07KJ air/heat drying`, `A0C0C spray drying`, `A07KK sun drying`
  - Concentration and dilution: `A07KF concentration`, `A07KM condensed milk`, `A07MQ dilution`, `A07MR reconstitution`, `A07MS soaking`, `A07LV liquid injection`
<!-- rule: PROC-033 core:81-83 history definition status=historical -->
- Separation, extraction, coating and whole production:
  - Separation: `A0BZY fractionation`, `A0BZH air fractionation`, `A07LB sifting`, `A0EKQ/A07MC/A0C0D` separation, `A0BZN pressing`, `A0BZP filtration`, `A07MD ultrafiltration`, `A07ME reverse osmosis`, `A07MF distillation`, `A07MG fat fractioning`, `A07MH churning`
  - Extraction and refining: `A07MJ/A0BZS/A0BZR/A0BZQ` extraction, `A07MK brewing/infusion`, `A0BZT refining`, `A0CRC rectification`, `A07ML crystallization`, `A07MM lactose reduction`, `A07MN decaffeinating`, `A0BZK depectinising`, `A0CQY degermination`, `A0BZM desugaring`
  - Removal: `A07LC removal of external layer`, `A0BZV polishing`, `A0C0M detoxification`, `A0F0A deodorization`
  - Mixing and coating: `A0CRJ blending`, `A0CRL mixing`, `A07MA filling`, `A07HK breading`, `A07HL battering`, `A07HM glazing/icing`, `A07HN sugar coating`, `A07HP chocolate coating`, `A07HQ nuts coating`
  - Whole production: `A0C00 winemaking`, `A0C01 beer production`, `A0C6E cheesemaking`, `A0C02/A0C06/A0C08/A0C07` oil production, `A0C03/A0C09/A0C0A` grain milling, `A0C0B starch production`, `A0C04 sugar production`, `A0C05 fodder production`, `A0CRB ensiling`, `A0C0E rumen protection`

<!-- rule: PROC-034 core:44,58+br general guidance -->
- When one of these treatments already defines a standard derivative group, do not reconstruct the food from a raw commodity plus `F28`; see Processes Applied Directly To Raw Commodities and [[base-term-selection]]. If multiple explicit processes remain plausible, check [[process-validation-rules]] before composing the final code. (EFSA guidance p44, p58; Business Rules `BR16`, `BR19`, `BR27-BR28`)

<!-- Source: EFSA Supporting Publications - 2015 -  - The food classification and description system FoodEx 2  revision 2.pdf pp42-43, p56; reports/issue-95/catalogue.md -->
## Worked Examples

<!-- rule: PROC-035 core:42-43 general example -->
- Before: `fresh sage`. After: `A00YH`. The fresh culinary herb is the raw commodity.
<!-- rule: PROC-036 core:42-43 general example -->
- Before: `dried sage`. After: `A017L`. The derivative includes drying.
<!-- rule: PROC-037 core:42-43 general example -->
- Before: `fresh turmeric root`. After: `A01AC#F28.A0C0S`. Freshness here departs from the normal dried state of the spice.
<!-- rule: PROC-038 core:42-43 general example -->
- Before: `dried turmeric root`. After: `A01AC`. Ordinary drying is the standard state. (EFSA guidance p42-43, Table 21; MTX 17.2)
<!-- rule: PROC-039 wiki+core:56+anses:42 general example topic=chocolate depends=ING-007 -->
- Adapted example with known bitter chocolate coating on candied citrus peel — `A01PS#F04.A034G$F27.A01QE$F28.A07HP`. The printed example specifies only chocolate. `F04.A034G` requires bitter chocolate. `F28.A07HP` identifies the coating process. (EFSA guidance p56, ANSES guidance p42)
<!-- rule: PROC-040 wiki+core:49+m2020:11 general example -->
- Before: `dried kangaroo meat`. After: `A04MP#F27.A01RS`. Drying is implicit in `A04MP`, so no `F28.A07KG` is added; the derivative-base choice comes from [[base-term-selection]]. The 2015 example used `F01.A0F2G` with `F26.A07XE` because kangaroo meat was not listed as a source commodity; `A01RS` Kangaroo fresh meat now is. (EFSA guidance p49; 2020 maintenance p11)

## Relevant Policy

- [[policy-contract]] `C03`, `C04`, and `C08` govern this page directly: prefer derivative bases when a standard processed group exists, do not restate implicit processes, and add only process detail that contributes new information.
- [[policy-contract]] `R-DERIV-001`, `R-PROC-001`, `R-PROC-002`, `R-PROC-003`, `TB-001`, and `AP-001` cover the main decision pattern here: raw plus `F28` is not an acceptable reconstruction when the derivative base already exists, and explicit processes must respect implicit/detail ordering and root-scoped ordinal validation.

## Relevant Business Rules

- `BR11`: generic process descriptors are weak and should be replaced with more specific process terms when possible. See [[business-rules]].
- `BR16`: explicit processes cannot be broader than implicit ones. See [[business-rules]].
- `BR19` checks derivative-creating processes on raw bases. The local ICT profile can return a LOW warning where strict parity blocks. See [[business-rules]] and the [processing status checks](../../reports/issue-95/catalogue.md).
- `BR26`, `BR27`, and `BR28`: process ordinal conflicts and reconstitution restrictions. See [[business-rules]].
