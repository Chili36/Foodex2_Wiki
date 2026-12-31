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
  - "[[processing-status]]"
  - "[[process-descriptor-reference]]"
last_updated: "2026-12-31"
---

# Process Facets

## Rule Of Use

`F28` records what was done to a food. Add `F28` only when the treatment makes the difference. If the derivative base term already implies the process, do not restate it. Read this together with [[base-term-selection]] when deciding whether the process belongs in the base term or in an explicit facet. (EFSA guidance p44, p46-47, p58)

`F13-F16` are largely deprecated; use `F28`. The general "implicit vs explicit" boundary is summarized in [[implicit-vs-explicit-facets]], and the string syntax is in [[code-string-format]]. (EFSA guidance p46-47)

## Processes Applied Directly To Raw Commodities

The central question for any process is whether it turns the food into something of a new nature. If it does not, the raw commodity stays the base and the process is added to it.

A treatment that does not create a new derivative nature is added to a raw-commodity base as an explicit `F28`; the base stays a raw primary commodity. Table 22 lists the processes normally applied this way. It is explicitly non-exhaustive, and only in rare, mostly legacy cases does a specific group for one of these processes exist (EFSA named boiled and baked potato; both groups have since been dismissed). The generic descriptors processed, preserved and semi-preserved name no specific process and are outside this rule. (EFSA guidance p43-44, Table 22; 2015 maintenance p17; 2016-2018 maintenance p16)

Table 22 covers physical division and dimension reduction (`A07KT` portioning, `A07KV` slicing, `A07KX` dicing/stripe-cutting, `A07KY` mincing/chopping/cutting, `A07KZ` grating, `A07LA` grinding/milling/crushing, `A0C6N` pulping/mashing), physical decontamination, lowering temperature, thermal preservation, **cooking and similar thermal preparation (`A0BA1` and its children: blanching, boiling, steaming, stewing, frying, baking, roasting, grilling, toasting)**, aseptic filling, vacuum-packing, and breading, battering, glazing/icing, sugar, chocolate or nut coating. Cooking is therefore not a derivative-creating process by default: a roasted, boiled or baked raw commodity normally keeps its raw base with the cooking descriptor in `F28`, unless an existing group covers the cooked product (see below). (EFSA guidance p44, Table 22)

The table is a guide and has exceptions in both directions. Table 22 names where derivative groups exist for these processes: some minced-meat groups; grain milling with separation, which creates grain derivatives with their own milling descriptors; mashing with separation and cooking, which leads to purée groups in some plant derivatives; frying or roasting potatoes; cooking eggs; and caramelisation/browning, e.g. in sugar and milk. These are examples, not a closed list: the table is titled as examples for which groups have "generally" not been created, its cooking row reads "with some exceptions", and a few legacy groups existed. (EFSA guidance p43-44, Table 22)

Potatoes show both sides. EFSA rule: boiled potatoes are coded as `A00ZT#F28.A07GL`, because boiling does not create a new nature. The groups `A011P` Potato boiled, `A011R` Potato baked and `A003E` Rice grain, parboiled were dismissed. Baked potatoes are `A00ZT#F28.A07GX` (MTX 17.2 scope note of `A011R`). French fries keep their own group, `A0BYV`. (2015 maintenance p17; 2016-2018 maintenance p16 Table 7)

So check the catalogue rather than the list. When an existing group's scope covers the processed product, select it and do not reconstruct the food from a raw commodity plus `F28`; step back to [[base-term-selection]]. When no applicable group covers it, keep the raw base and add the known process. (EFSA guidance p43-44, p58; Business Rules `BR19`)

When wording can be represented either as a changed physical state or as the treatment that produced it, give priority to the treatment when in doubt. Where both add information and are legal, the guidance suggests reporting both. (EFSA guidance p52, section 5.9)

## Physical Division And Derivative Production

Grinding is the process most often mistaken for a change of nature, because the result is frequently called a powder or a flour.

Physical division or size reduction does not automatically require a derivative base. EFSA lists grinding/milling/crushing (`F28.A07LA`) among processes normally applied directly to raw commodities. Where the raw base covers the food and no applicable derivative group covers the resulting product, retain the raw base and add the known, permitted process if it is not already implicit. Some physical-division products have their own groups; check the actual catalogue scope rather than inferring food type from the word "ground" or "powder". (EFSA guidance p43-44, Table 22)

Distinguish simple grinding from grain milling associated with separation and production of recognised derivatives such as flours, bran or groats. Those products use an applicable derivative base; the specific grain-milling descriptors (`A0C03`, `A0C09`, `A0C0A`) are distinct from physical division `A07LA`. A missing species-specific derivative does not justify raw plus grinding when a suitable generic derivative covers the product; use the appropriate origin facets. (EFSA guidance p15-16, p44, p48, p58-59)

Wiki interpretation, not EFSA text: `F03` powder describes a physical state. Ground food supplies evidence of grinding, a process (`F28.A07LA`). A `BR13` rejection alone does not require a derivative base or justify replacing `F03` with `F28`. Check [[term-type-facet-constraints]] and [[base-term-selection]]. (EFSA guidance p43-44, Business Rules `BR13`, `BR19`)

EFSA has confirmed the pattern for one spice. The EFSA IDATA clarification for turmeric powder is turmeric roots plus grinding, `A01AC#F28.A07LA`. (EFSA IDATA reply, turmeric powder)

Wiki interpretation, not EFSA text: extend the turmeric example to another identified food described as powder only when the raw base covers it, no applicable derivative group exists and the source gives no other process. A spray-dried extract, for example, needs separate assessment. (EFSA IDATA reply, turmeric powder; EFSA guidance p43-44)

## Smoking

Whether a smoked group exists as a base term comes first; see [[base-term-selection]]. Where smoking is added as a facet, `F28.A07JV` Smoking has two narrower descriptors for the kind of smoking. `F28.A16ES` Cold smoking is smoking below 30°C, so the food is not cooked. `F28.A16ET` Hot smoking is smoking at 70-90°C, which usually cooks the food. Use one of them when the source says which kind was used and it is not already implicit in the base term; otherwise keep `A07JV`. (2015 maintenance p11; MTX 17.2 scope notes)

Some smoked products get their smoke from a flavouring and not from a smoking process. For these EFSA added `A06TK` Smoke flavour to the Process facet in 2015, as a child of `A07JV`. (2015 maintenance p18) That is no longer current. In MTX 17.2 `A06TK` is the only term in the Process hierarchy that is flagged as not reportable, so it is not used in `F28`; no maintenance report records the change. It remains reportable as an ingredient. (MTX 17.2)

Wiki interpretation, not EFSA text: name the flavouring with `F04.A06TK`, and add `F28` smoking only when the food was actually smoked.

## Air-Frying

`F28.A18TD` Air-frying uses circulating hot air without immersion in oil. It belongs under `A0BA1` Cooking and similar thermal preparation processes. Use this specific treatment when documented, relevant and not already implicit. (2022 maintenance p12 Figure 2)

## Cooking Detail Added Or Revised In Maintenance 2025

The 2025 maintenance added finer cooking descriptors and moved two existing ones. (2025 maintenance p14)

| Descriptor | Interpretation |
| --- | --- |
| `F28.A1B1L Boiling and draining` | Boiling followed by draining; a child of `A07GL Boiling`. |
| `F28.A1B1M Boiling and undraining` | Boiling without draining; a child of `A07GL Boiling`. |
| `F28.A1B1K Popping` | Dry high-heat agitation that bursts the grain's outer skin and changes its shape. |
| `F28.A07GK Scalding` | Revised to a core term directly under `A0BA1 Cooking and similar thermal preparation processes`. |
| `F28.A07GQ Pressure cooking` | Revised to a core term directly under `A0BA1`; do not restrict its meaning to the old steaming grouping. |

Use the specific descriptor only when the treatment is known, relevant and not already implicit. These changes do not permit rebuilding a standard derivative from a raw base plus F28. Current catalogue scope and [[process-validation-rules]] govern the finished code. `A07GP` is named `Steaming without pressure`. (2025 maintenance p14; EFSA guidance p43-44, p58)

## Worked Examples

An adapted example with known bitter chocolate coating on candied citrus peel is `A01PS#F04.A034G$F27.A01QE$F28.A07HP`. The printed example specifies only chocolate. `F04.A034G` requires bitter chocolate. `F28.A07HP` identifies the coating process. (EFSA guidance p56, ANSES guidance p42)

The sample `dried kangaroo meat` is coded `A04MP#F27.A01RS`. Drying is implicit in `A04MP`, so no `F28.A07KG` is added; the derivative-base choice comes from [[base-term-selection]]. The 2015 example used `F01.A0F2G` with `F26.A07XE` because kangaroo meat was not listed as a source commodity; `A01RS` Kangaroo fresh meat now is. (EFSA guidance p49; 2020 maintenance p11)

## Relevant Policy

Prefer derivative bases when a standard processed group exists, do not restate implicit processes, and add only process detail that contributes new information. Raw plus `F28` is not an acceptable reconstruction when the derivative base already exists ([[base-term-selection]]), and explicit processes must respect implicit/detail ordering and root-scoped ordinal validation ([[process-validation-rules]]).

## Relevant Business Rules

Several validator rules concern processes; see [[business-rules]] for each. Under `BR11`, generic process descriptors are weak and should be replaced with more specific process terms when possible. Under `BR16`, explicit processes cannot be broader than implicit ones. `BR19` checks derivative-creating processes on raw bases; the local ICT profile can return a LOW warning where strict parity blocks, as the [processing status checks](../../reports/issue-95/catalogue.md) show. `BR26`, `BR27`, and `BR28` cover process ordinal conflicts and reconstitution restrictions.
