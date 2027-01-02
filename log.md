---
title: "Wiki Log"
last_updated: "2027-01-02"
---

# Log

## [2027-01-02] maintenance | Clarify five passages reviewed after #101

- The index puts stated facts first and distinguishes marketing claims from a disclosed market assumption. The [review](reports/guidance-repair/2027-01-02/review.md) records the source checks.
- ANSES uses both alternatives for “goose or duck”. EFSA describes repeated `F27` values for mixtures. The wiki explains the ambiguity. The runtime and term-type pages distinguish EFSA's rare derivative `F01` fallback from the local validator check.
- ChemMon requires the coded matrix field for mycotoxins and encourages detailed grain coding. Phthalate advice is distinct from the bisphenol error. The packaging page explains when separate container parts can justify several `F19` descriptors.
- Updated the saved iced tea quotation for M25-004 after checking the 2025 maintenance report and MTX 17.2. The earlier audit retains its original scope.

## [2027-01-02] maintenance | Restore the market assumption agreed in #93 and #94

- Restored the original decision in `missing-terms-and-generic-fallback.md`. Use the overwhelmingly normal option and disclose the assumption. The absence of a named market alone does not rule it out. The content review now checks the default and the conditions for falling back to `F26.A07XD`.

## [2026-12-31] maintenance | Remaining points from the EFSA rule comparison (#90, #91)

- `process-facets.md` gains a section on smoking: cold smoking `A16ES`, hot smoking `A16ET`, and smoke flavour `A06TK` in the Process facet, with its not-reportable flag in MTX 17.2.
- `pesticides-foodex2.md` explains that matrix codes were removed from derivatives and simple composites, that the match to Regulation (EC) No 396/2005 goes through `F27`, and that some derivatives received `P1300000` in 2024.
- `processing-status.md` names the iced tea base term `A1B3Y` for consumption data as well.
- `foodex2-overview.md`, `SCHEMA.md` and `INGEST_WORKFLOW.md` state that the later EFSA text applies where two texts with the same scope differ.
- The maintenance pages for 2015, 2016-2018, 2024 and 2025 point to these passages.

## [2026-12-30] maintenance | The policy contract and the rule register are retired (#119)

- `policy-contract.md` is deleted. An inventory of its 61 statements found the knowledge on the guidance pages; the one gap and the two reading principles were added there first.
- The `policy_contract` field is gone from `/wiki/context-pack` and `/wiki/policy-pack` responses, and `/wiki/policy-pack` no longer puts the policy page first. `GET /wiki/rules` and the `show_rules` option on `GET /wiki/pages/{page_name}` are removed.
- The rule register code, its command, `docs/rule-register.md` and `docs/rule-sources.json` are removed. No page carries statement tags.
- Breaking for callers that read those fields or endpoints; the API version goes from 0.3.0 to 0.4.0.
- The publication monitor no longer links changes to registered statements. It still lists the pages that cite a changed edition and the matching passages.
- `RUNTIME_RULES.md` loses its three references to the deleted page and is otherwise unchanged.

## [2026-12-30] maintenance | Guidance pages no longer depend on the policy contract (#119)

- The 55 links from 34 guidance pages to `policy-contract.md` are replaced with the explanation in plain words and links to the guidance pages that hold it. The `Relevant Policy` headings stay.
- `code-string-format.md` gains the one statement that existed only in the contract: the number of added facet descriptors is in principle not limited (EFSA guidance p40), and a code longer than a receiving field is flagged, never cut.
- `foodex2-overview.md` gains a section "Reading The Sources" with the two reading principles: an example does not override a rule, and general guidance is separate from what one data collection requires.
- `policy-contract.md` itself and the API are unchanged.

## [2026-12-30] maintenance | The solve endpoint is removed (#119)

- `POST /wiki/solve`, its solver model role and `WIKI_SOLVER_MODEL` are removed. The wiki explains and the caller decides the code.
- This is a breaking change for any caller of that endpoint; the API version goes from 0.2.0 to 0.3.0.
- `/wiki/context-pack`, `/wiki/policy-pack`, `/wiki/ask` and `/wiki/ask-rag` are unchanged, including the policy contract in their responses.

## [2026-12-30] maintenance | Runtime rules and selection policy no longer tagged (#110)

- `RUNTIME_RULES.md` and `selection-policy.md` lose their statement tags. No statement was reworded.
- Fourteen statements whose source reference lived only in a tag now state it in the text, for example `(EFSA guidance p24-25, p28; 2019 maintenance p8)`.
- The 19 `depends=` links from these statements to `policy-contract.md` statements are gone with the tags. `RUNTIME_RULES.md` still names `policy-contract.md` as the fuller page under Authority.
- The parsed selection policy is identical before and after. `policy-contract.md` is now the only tagged file; the register covers its 61 statements.

## [2026-12-30] maintenance | A reworded page no longer fails the tests (#110)

- Tests that read the wording of wiki pages are marked `content` and left out of the default test run. `pytest -m content` runs them as a review after an edit, and CI reports the result without failing.
- Software tests that quoted page wording now take what they expect from the live page (`tests/wiki_samples.py`), and `tests/test_page_delivery.py` checks that every surface keeps the codes, sources and tables of every page.
- `SCHEMA.md`, `INGEST_WORKFLOW.md` and `MAINTENANCE_WORKFLOW.md` no longer tell an author to tag or identify each statement. They say to write prose with the source in the sentence. `README.md`, the architecture notes and `docs/rule-register.md` say the register covers only the three tagged policy files.

## [2026-12-30] maintenance | Business rules list no longer tagged (#110)

- `business-rules.md` keeps its form as a list of `BR01`-`BR31` and loses its statement tags. Five rules whose EFSA page reference lived only in a tag now state it (`BR03`, `BR04`, `BR12`, `BR23`, `BR24`).
- Every guidance page is now plain Markdown. Tags remain only on `policy-contract.md`, `selection-policy.md` and `RUNTIME_RULES.md`, which the service reads; the register covers those 87 statements.
- The doctor no longer lists active conflicts or pending forecasts, because both lists were built from tags. The conflicts are still stated on their pages: BR10 and BR19 on `business-rules.md`, N371A on `domain-specific-validation.md`, Plan 3 on `vmpr-foodex2.md`.

## [2026-12-30] maintenance | Maintenance history pages rewritten as prose (#110)

- `maintenance-history.md` and the nine year pages from 2015 to 2025 no longer carry statement tags. They are chronologies, so the rewrite is light: statements from the same report page are joined into paragraphs, and the tables stay.
- Every code, link and citation of the old pages is kept. Where a statement had its source only in a tag, the source is now in the sentence.

## [2026-12-30] maintenance | Validation pages rewritten as prose (#110)

- Five pages are now connected explanation without statement tags: `validation-rules.md`, `structural-validation.md`, `term-type-facet-constraints.md`, `process-validation-rules.md` and `domain-specific-validation.md`. The severity table, the term-type matrix and the validation order stay as they were.
- `domain-specific-validation.md` groups its facet checks by domain (veterinary residues, additives and flavourings, contaminants). No check was added or removed.
- Every code, rule identifier, link and citation of the old pages is kept. Where a statement had its source only in a tag, the source is now in the sentence.
- The rule register covers 239 statements on 14 pages, down from 345 on 19. Fifteen tags on `policy-contract.md`, `selection-policy.md` and `RUNTIME_RULES.md` lose a `depends=` link to statements that no longer have an ID; their text is unchanged.

## [2026-12-30] maintenance | Chemical monitoring pages rewritten as prose (#110)

- Seven pages are now connected explanation without statement tags: `chemical-monitoring-foodex2.md`, `pesticides-foodex2.md`, `contaminants-foodex2.md`, `domoic-acid-scallops.md`, `vmpr-foodex2.md`, `vmpr-legislative-mapping.md` and `additives-flavourings-foodex2.md`. Tables and the two numbered mapping procedures stay as they were.
- Every code, rule identifier, link and citation of the old pages is kept. Where a statement had its source only in a tag, the source is now in the sentence.
- The forecasts that await the 2027 edition (CHEMON90_a, CHEMON103, CHEMON86) are still stated on the pages, but the doctor no longer lists them as pending entries, because that list was built from tags.
- The rule register covers 345 statements on 19 pages, down from 523 on 26.

## [2026-12-30] maintenance | General guidance pages rewritten as prose (#110)

- Fourteen pages are now connected explanation without statement tags: `base-term-selection.md`, `missing-terms-and-generic-fallback.md`, `foodex2-overview.md`, `processing-status.md`, `process-facets.md`, `packaging-facets.md`, `facet-coding-rules.md`, `ingredient-facets.md`, `light-and-diet-products.md`, `production-method-facets.md`, `animal-sampling-facets.md`, `code-string-format.md`, `anses-codification-guidance.md` and `process-descriptor-reference.md`, which stays a list.
- Every code, rule identifier, link and citation of the old pages is kept. Where a statement had its source only in a tag, the source is now in the sentence. `processing-status.md` lost the duplicate statements left by the page split.
- The rule register covers 523 statements on 26 pages, down from 738 on 40.

## [2026-12-30] maintenance | First page rewritten as prose (#110)

- `implicit-vs-explicit-facets.md` is now connected explanation without statement tags. Every identifier, link and citation of the old page is kept; two citations came from the removed tags and one link now points at `missing-terms-and-generic-fallback.md`.
- `SCHEMA.md` states the principle: a wiki page is prose a person can edit. The rule register skips a page that carries no tags, so its 14 statements left the register (752 to 738).
- Editing or adding a page no longer raises a stale-audit warning. Only a changed source file does; the doctor reports how many pages were edited since the last review.

## [2026-12-29] maintenance | Split three overgrown pages into single-topic pages (#103)

- Moved 59 statements, unchanged, out of `base-term-selection.md`, `facet-coding-rules.md` and `process-facets.md` into six new pages: `processing-status.md`, `missing-terms-and-generic-fallback.md`, `process-descriptor-reference.md`, `light-and-diet-products.md`, `production-method-facets.md` and `animal-sampling-facets.md`. Rule identifiers, sources, scope and status are the same. The register still holds 752 entries.
- Reworded nine cross-references that pointed at a section which is now another page, and repointed links from 15 other pages. Policy contract `R-F26-001` now cites the missing-terms page (version `2026-12-29-v0.14`).
- `policy-contract.md` and `business-rules.md` are unchanged. Each covers one topic; see #103.
- The selection gold cases do not label the new pages yet. Rebuild derived indexes before using vector search.

## [2026-12-28] maintenance | Source identity, audit corrections and complete evidence

- Registered the sources, locations, scope and status of statements across 35 Markdown files. The [December review](reports/guidance-repair/2026-12-28/review.md) records the affected guidance, disagreements and pending 2027 checks.
- Added an offline register, source labels in coding packs, search by rule and publication checks that trace changed evidence to affected statements. The catalogue and validator remain separate.
- Removed default page and text cutoffs from wiki delivery. Selected pages keep their worked examples and appendices. Intake compares complete ranges, and lint and intake support the full log on request. The experimental index groups intact rules and rows. Future provider costs can increase with more evidence.

## [2026-12-28] maintenance | VMPR: F01 and F02 may be implicit or explicit (#98)

- `vmpr-foodex2.md`, `chemical-monitoring-foodex2.md` and `domain-specific-validation.md` said that `F01` and `F02` must be present without saying that an implicit facet is enough (ChemMon 2026 p33, p52, p53). A coder then repeated facets the base term already has.
- They now say: present, implicit or explicit, and write out only what the base term lacks. Still written out: `F01` on derivatives and processed products, and both on `A0C60`.
- `implicit-vs-explicit-facets.md` says that a facet inherited from a parent term is implicit, also when the catalogue shows it only in `allFacets`.
- Selection hints, retrieval and policy are unchanged.

## [2026-12-26] maintenance | Remaining EFSA corrections (#90, #91)

- Added or corrected nine rules, each marked `EFSA rule:` with its page: light products need `F10.A0CRG`; boiled and baked potato are raw potato with the process, since their groups are dismissed; dry pulses are raw commodities; `F21.A07RY` is explicit for wild game; conventional and extensive production are separate descriptors; foods for sporting people are coded as the food itself; `F10.A18PX` for food that is not packed, and when `F19` is required; sample preparation for copper in the two domains; a sample not yet declared as food or feed is reported as food.
- Conclusions that EFSA does not state are marked `Wiki interpretation, not EFSA text:`. They cover low-fat and sugar-free versions that are not called light, lactose-free and naturally lean products, bisphenols in unpacked food, game species names, missing packaging information, copper samples prepared in another way, and the orange nectar example.
- Added [34 proposed coding cases](evals/efsa-corrections/README.md), positive and negative for each rule. Selection hints, retrieval and policy are unchanged. The meaning of term type `n` is handled separately.

## [2026-12-26] maintenance | Processing status and fresh herbs (#95)

- Clarified when a normal status adds no new information. Kept no heat treatment distinct from domain-defined unprocessed status. Retained the reporting caveat for dry camomile and the recommendation under CHEMON19.
- Put the decision and the fresh sage and turmeric contrasts in prompt-visible sections. Added [catalogue checks](reports/issue-95/catalogue.md) and [15 proposed coding cases](evals/processing-status/README.md) for review.

## [2026-12-25] maintenance | A stated `raw` on a raw commodity, and the fresh sage example (#95)

- `base-term-selection.md` now says that a raw commodity base term already covers a stated `raw`, and names the three cases where the state is added. Marked as a wiki interpretation: EFSA gives the parts (2015 guidance p41, p43; ChemMon 2026 p33, p49) but does not state the conclusion for `raw`.
- Corrected the example `fresh sage` → `A00YH#F28.A0C0S` in `process-facets.md`, present since the first version. The marketed-dry exception covers spices and infusion materials; for herbs the fresh form is the raw commodity (2015 guidance p42, Table 21). The example is now fresh turmeric root, a spice in Table 21.

## [2026-12-25] decision | Missing details: code the normal option for the market (#93)

- Closes the open question of 2026-12-24 (cow milk for yoghurt when the species is not stated). Maintainer decision: an explicit EFSA rule is not needed; when you hear hooves, think horse, not zebra.
- `base-term-selection.md` gains a general principle, marked as a wiki interpretation: when the source does not state a detail and one option is overwhelmingly the normal one in the sample's market, code it and say that it was assumed. A generic term with `F26.A07XD` is for when no such default exists or the text points elsewhere.
- It rests on EFSA guidance p57 (market-based assumptions to reach a more detailed term) and p25 (`unspecified` is for details the coder does not know). EFSA states neither for this case, hence the label.
- No per-food defaults are listed; the market knowledge is the coder's. The effect on coding results has not been measured.

## [2026-12-24] maintenance | Follow the latest EFSA text for F26, and restore rules lost from the 2015 guidance (#90, #91)

- `F26.A07XE` (`other`) is added only when `F01`, `F27` or `F04` cannot specify a food that is not listed (2020 maintenance p11). The 2015 guidance added it every time. Changed in the rule text and the worked examples; the domoic-acid scallop list is a fixed code list and is unchanged. `F26.A07XD` (`unspecified`) is now described (2015 guidance p25).
- `process-facets.md`: dried kangaroo meat is `A04MP#F27.A01RS`. `A01RS` Kangaroo fresh meat is now a source commodity, so the `F01` fallback of 2015 is not needed.
- `base-term-selection.md`: when a lower ingredient outranks the composite priority order (p19), when a product is a composite (p45), what to do when no composite group fits (p49), assumptions from the national market when a hierarchy term would otherwise be needed (p57), and the later camomile example. The treatment order for meat comes from the process ordinals in EFSA's `BR_Data.csv` (group `A0EYH`), not from the 2015 guidance.
- `ingredient-facets.md`: reporting of flavoured products is now cited to 2015 p58-59, and minor ingredients are defined (p23). That a product flavoured with a food can take a flavoured base term is marked as the wiki's interpretation; `SCHEMA.md` describes the label.
- `INGEST_WORKFLOW.md`: the latest EFSA text applies, and maintenance reports are read for coding rules.
- Open question: may a coder assume cow milk when the milk species of yoghurt is not stated? The market-knowledge advice on p57 is about avoiding hierarchy terms, and `A02NE` Yoghurt is not one, so EFSA does not settle it. No rule is added until a maintainer decides.
- Still open: the other points in #90 (sections 2 and 3, precedence in `policy-contract.md`) and #91.

## [2026-12-20] service | MCP get_coding_context: document termType as the one-letter term type (#86)

- `candidate_hints[].termType` in the MCP adapter (`wiki_mcp/server.py`) was an undocumented string of 1 to 20 characters, so a catalogue type name passed for six term types and failed only for "Derivative/ingredient" (21 characters).
- The schema description and the tool description now say it is the one-letter type (`r`, `d`, `c`, `s`, `h`, `g`, `f` or `n`, the set in `selection-policy.md`), not its name.
- Accepted values are unchanged. Rejecting everything but the letters would break callers that work today, so it is deferred to the next breaking version of the adapter (#88).
- The wiki API (`/wiki/context-pack`) is unchanged.

## [2026-12-01] decision | Code "powder" as grinding on an identified raw base (#82)

- Source conflict: EFSA's IDATA helpdesk codes turmeric powder as `A01AC#F28.A07LA`, while `process-facets.md` said "powder" alone does not establish grinding (the wiki's own inference; revision 2 p43-44 does not address it).
- Maintainer decision: adopt EFSA's practical approach. When the food is identified and its raw base covers the powdered product, "powder" is grinding evidence unless the source states another process; an applicable derivative group still takes precedence.
- The IDATA reply is now a cited source of `process-facets.md`. DIV-006's reference answer now attributes the "no" to the unknown plant identity, not to the word "powder".
- The binding rule `R-F03-001` (policy `2026-12-01-v0.12`) and `term-type-facet-constraints.md` carry the same rule, so `/wiki/policy-pack`, `/wiki/solve` and context packs no longer say "do not infer grinding from powder alone".

## [2026-12-01] cleanup | Lint P3 findings (#80)

- `base-term-selection.md`: the 2020 Reporting/Exposure divergence is cited to 2020 maintenance p13, where the 74/6 split and `A01QD` appear; the Corex detail-level preference also cites revision 2 p24-25 Table 12.
- `process-facets.md`: the fresh-sage example now says `unprocessed` applies where dried is the market default (spices, herbal infusions; revision 2 p42-43); removed the LanguaL attribute detail from the prompt-visible 2025 cooking section.
- `docs/source-coverage.json`: classified `EFSA IDATA reply - turmeric powder.txt` (it codes turmeric powder as `A01AC#F28.A07LA`) and recorded its conflict with the "powder alone does not establish grinding" guidance as open case #82; the audit limitation now counts 21 sources.

## [2026-12-01] maintenance | Send the named domain's primary overlay in full in /wiki/ask-rag (#68)

- When a question named its reporting domain, `/wiki/ask-rag` still sent that domain's overlay as its best-ranked chunks, which could leave out the deciding rule (additives F03 category list, ADDITIVES-F03-2026-001).
- The primary overlay (first page listed for the domain in `selection-policy.md`) is now sent in full when retrieval returns it. Secondary overlays such as `domoic-acid-scallops.md` stay as chunks, and nothing is added when retrieval did not find the page. Opt out with `hydrate_domain_overlay: false`.
- Measured with domain passed for both arms (`ask-rag-domain` vs `ask-rag-overlay`, 3 repeats): additives cases 4/6 → 6/6 deterministic pass; five domain-named DMT cases unchanged. About 1.2-1.7k extra tokens per domain-named request.

## [2026-12-01] correction | Scope the Exposure rule, align the quinoa example, refresh routing text (#75)

- The Exposure-hierarchy rule (#45) could be read as requiring Exposure terms for monitoring occurrence data. `base-term-selection.md` now keeps Exposure for consumption data (revision 2 p29) and says monitoring submissions are coded from their domain reporting hierarchy (ChemMon 2025 p33). Revision 2 p9's statement that intake-assessment occurrence data use terms present in Exposure was written when Reporting and Exposure shared reportable terms (p29), so on its own it is not a reason to replace a valid monitoring term. The source's "present in" wording is kept. `foodex2-overview.md` points to the same scope.
- `foodex2-overview.md` now writes quinoa flour as `A04KS#F26.A07XE$F27.A000R`, matching `base-term-selection.md` and the increasing facet order recommended on revision 2 p40 (p48 example); the Training slide's `F27`-first order is also valid grammar.
- `select_when` for `base-term-selection.md` and `process-facets.md`, and the `index.md` lines for those pages and `facet-coding-rules.md`, now name the target-hierarchy rule, the Table 22 rule and F24/F25 applicability.

## [2026-12-01] correction | Table 22 exceptions are examples, not a closed list (#73)

- An Opus 5.5 lint pass found that `process-facets.md` told models to use a derivative group "only for Table 22's listed exceptions", and that a cooked raw commodity "keeps its raw base" with `F28`. Revision 2 does not support a closed list: Table 22 gives examples for which groups have "generally" not been created, its cooking row reads "with some exceptions", and p43 names legacy boiled and baked potato groups. The wording also conflicted with RUNTIME_RULES rule 3, `C03`/`R-DERIV-001` and BR19. Introduced by the #46 edit.
- The page now says to check the catalogue: an existing group whose scope covers the processed product is selected rather than raw plus `F28`; otherwise the raw base keeps the known process.
- The anti-reconstruction guidance now sits in the prompt-visible section; its copy in "Appendix A2 Codes" (omitted from the prompt projection) no longer cites the dormant BR26.

## [2026-11-23] correction | Source the Reporting/Exposure divergence (#45 follow-up)

- The #45 fix cites revision 2 p29, which also says Reporting and Exposure share the same reportable terms. That described the 2015 catalogue. The consumption rule itself (Exposure for consumption and intake work, p9 and p29) is unaffected.
- `base-term-selection.md` now says not to rely on that 2015 statement and cites the maintenance reports that broke it: in 2020, 74 terms were dismissed from Exposure and 6 from Reporting, and `A01QD` became non-reportable in Exposure only (2020 maintenance p10-13); in 2025, `A03PX` was dismissed from Reporting only (2025 maintenance p17). `maintenance-2020.md` records the same divergence.

## [2026-11-23] correction | Name the Exposure hierarchy for consumption data (#45)

- `/wiki/ask` told consumption questions to pick a term "in the reporting or exposure hierarchy". The two are not interchangeable: EFSA names Exposure as the preferred hierarchy for reporting consumption data, and occurrence data for intake assessment must be coded with terms present in it (revision 2 p9, p29). Lentils show the risk: `A00QD` "Lentils, fresh" is reportable in Reporting but absent from Exposure.
- `base-term-selection.md` now says to search within the target hierarchy and names Exposure for consumption and intake work. `foodex2-overview.md` adds the same preference to its Exposure entry.
- Added DMT-ASK-012 (lentils, consumption) as the regression case: the answer must name Exposure and must not use the "reporting or exposure" hedge.

## [2026-11-21] correction | Merge source-driven coverage evals with F24 and Table 22 corrections (#51, #46)

- Merged PR #52's source-driven coverage suite (`evals/coverage/`, non-blocking workflow) and its reviewed regression cases for intended use, process applicability and the additives collection-year boundary.
- Its guidance edits were written before the 2026-09-30 coverage resolutions and the 2026-10-09 BR13/physical-division repair. Where they conflicted, the newer reviewed guidance and the `2026-10-09-v0.11` policy were kept.
- Corrected `F24`/`F25`: EFSA defines `F24 Intended-use` as single-cardinality and applicable to all food types, and `F25 Risky-ingredient` as repeatable for composites. They are not microbiology-only. The F24 boundary comes from the 2016-2018 maintenance: use it when an intended-use distinction is required. Physical-state wording alone does not trigger it. (Revision 2 p35-36; maintenance 2016-2018 p18) Closes #51.
- Added Table 22's general rule to `process-facets.md`: cooking and similar thermal preparation (`A0BA1`), like the other listed treatments, is normally applied directly to the raw commodity as `F28`. Derivative groups exist only for the listed exceptions: some minced meat, grain milling with separation, purée mashing, frying/roasting potatoes, cooking eggs, and caramelisation/browning. Relabelled the cooking list so it no longer reads as the opposite of "non-nature-changing". (Revision 2 p43-44, p52) Addresses #46.

## [2026-11-21] maintenance | Apply the selection skeleton to /wiki/ask-rag (#63)

- Chunk retrieval for "sweetened tea, contaminants" returned additives and maintenance chunks and never `facet-coding-rules.md`, so answers left out `F08`. Named reporting domains were also ignored.
- `/wiki/ask-rag` (wiki mode) now puts `RUNTIME_RULES.md` first, always includes each required role's default page from `selection-policy.md` in full, and drops overlays owned by other domains when the question names a reporting domain. The new `domain_overlays` map in the policy block is an exclusion invariant only. `limit` still caps non-runtime pages. Opt out with `apply_selection_skeleton: false`.
- Retrieval-only check over 17 reviewed cases: must-have recall 0.71 → 0.96 (`legacy_topk`) and 0.76 → 0.97 (`diverse_pages`), with the four pinned pages always hydrated in full (about 19k characters per request, replacing any retrieved chunks of them). Added DMT-ASK-011 as the regression case.

## [2026-11-19] maintenance | Move RAG embeddings to voyage-context-4

- Changed the default Voyage embedding model for `/wiki/ask-rag`, the indexers and the RAG status check from `voyage-context-3` to `voyage-context-4`. Query and document vectors from different models are not comparable, so the defaults now point to new collections, `foodex2_wiki_markdown_v2` and `foodex2_source_docs_v2`, instead of re-embedding the v1 collections in place.
- Retrieval-only check on 61 labelled cases (no answerer calls): mean must-have page recall went from 0.41 to 0.47 with `legacy_topk` and from 0.52 to 0.61 with `diverse_pages`, and leak-free rate went from 0.59 to 0.84 with `legacy_topk`. A 2048-dimension variant did not beat 1024 (0.42 and 0.58 recall), so the dimension stays at 1024.
- Chunking is unchanged: the indexers still send their own chunks and leave Voyage auto-chunking off. Dimension stays at 1024.
- The v1 collections are left as they were, so an existing deployment can keep serving them, or roll back, by setting `WIKI_EMBED_MODEL`, `WIKI_QDRANT_COLLECTION`, `SOURCE_EMBED_MODEL` and `SOURCE_QDRANT_COLLECTION`.

## [2026-10-09] review correction | Align the binding BR13 policy

- PR #60 review identified a missed execution-layer rule: `R-F03-001` still prescribed a derivative after BR13 rejection, despite the repaired guidance. The first repair was incomplete for structured consumers; the earlier answer checks did not exercise this binding rule.
- Updated the canonical policy to `2026-10-09-v0.11`. Keep the forbidden F03 out, reassess processing and catalogue scope, prefer an applicable specific or generic derivative, and otherwise retain a supported raw base with known permitted grinding. Powder alone and missing search results remain insufficient evidence.
- Added regression checks on the policy actually delivered through coding context, policy packs and the solver, including the solver's full policy page. Follow-up validation and index-refresh evidence are recorded in [the repair review](reports/guidance-repair/2026-10-09/review.md#review-follow-up-binding-br13-policy).

## [2026-10-09] correction | Separate physical division from derivative production

- Reproduced the ground-turmeric failure: the answer retrieved the spice drying exception but followed a BR13 worked example that overprescribed a derivative base. Preserved the baseline, source interpretation and diagnosis in [the repair review](reports/guidance-repair/2026-10-09/review.md).
- Restored EFSA Table 22's general physical-division rule in prompt-visible guidance, distinguished simple grinding from grain-derivative production, and corrected BR13 advice without changing its forbidden facets or severity. Kept the valid August drying/tea correction; this repairs an incompletely captured grinding lesson rather than reversing that correction.
- Distinguished a missing specific derivative, a missing search result and absence of an applicable catalogue group. Corrected SEL-0036 and added source-backed answer cases and evidence-projection checks. Food-specific examples stay in evaluations, outside runtime prompts.
- Reconciled prior coverage findings and recorded the new resolutions. Deployment and validation evidence, including the curated vector-index refresh and live answer review, is retained with the repair report.

## [2026-10-01] ingest | Add FoodEx2 maintenance 2025 (EN-10069)

- Preserved the 21-page EFSA PDF unchanged and wrote a source impact report before operational edits. The report covers MTX 16.1-16.3 and MTX 17.0, with 79 new terms, 358 revised scope notes and five hierarchy-specific dismissals, not global deprecations.
- Added `maintenance-2025.md`, extended the maintenance timeline and registered the new page for retrieval. Updated index summaries and the architecture's maintenance range.
- Patched base selection, facet selection, processes, additives/flavourings and pesticides with the report's durable changes. Kept the pig farm-type F21-to-F29 distinction, PRIMo versus Reporting flags, implicit F33 mapping and domain/recommendation boundaries explicit.
- Verified promoted descriptor identities, memberships and pesticide matrix mappings against the local MTX 17.2 snapshot; retained release scope and current-validator precedence. Appendix A/B spreadsheets are separate source artifacts and were not imported as part of this PDF ingest.
- Rechecked the earlier coverage resolutions, added five resolved source-specific findings with wiki evidence, and made the evidence regression test retain the original finding IDs while allowing later ingests.
- Synced curated RAG (34 pages, 287 chunks, no drift) and added the PDF to raw-source RAG (34 chunks covering all 21 pages). Restarted the local service and verified the new maintenance page and index through the live API. Validation: 254 tests passed; doctor with RAG and strict warnings passed with zero errors/warnings.


## [2026-09-30] correction | Resolve the 11 scoped coverage findings

- Added VMPR sheep/goat-feed refinement and edible-casing guidance; checked codes and hierarchy membership in the local MTX 17.2 snapshot. Corrected the duplicated goat-feed code in the source: dairy/reproductive goats use A18EY, not the kid-feed code A18EX.
- Added the exact additive/flavouring F03 category scope and the arsenic/rice/algae, chlorate/perchlorate, PAH, acrylamide-ingredient, and mycotoxin recommendations, keeping domain and recommendation strength explicit.
- Distinguished hierarchy-specific dismissal from global deprecation without bypassing blocking BR21 validator results; documented the inspected status-Boolean implementation.
- Added Corex H/C/E/M/P definitions and the missing F08/F12/F22 facet meanings. Updated selector summaries and cross-links, reviewed resolution evidence, and retained the audit's limited scope.

## [2026-09-30] maintenance | Report actual source-to-wiki audit findings

- Replaced blanket missing-review, uncited-source and one-page warnings with evidence-backed semantic audit findings. Missing audits produce one informational status.
- Compared selected ChemMon 2026, foundational FoodEx2 and maintenance sections with the wiki and recorded 11 omissions/scope ambiguities with source passages, page locations, target wiki pages and proposed corrections.
- Classified the two 2018 presentations as historical supporting training with no mandatory ingestion. Recorded sparse-extraction and uninspected-source limitations; no full-corpus completeness claim or operational knowledge edits.
- Added source/wiki freshness checks: changed evidence yields one stale-audit warning instead of stale gap claims. Added an explicit local review-preparation command and documented the semantic review workflow.
- Follow-up on 2026-10-01: coverage warnings now resolve root-level targets such as `RUNTIME_RULES.md` through the store's page mapping instead of incorrectly prefixing the guidance directory. Added a regression check for the actual file and GitHub annotation path.

## [2026-09-11] correction | Remove dormant BR26 from the default coding workflow

- Removed mandatory BR26 validation, ordinal-evidence demands, rejection and routine deferral from policy; kept a concise distinction between the dormant ICT method and the sibling implementation.
- Kept active BR27 separate and clarified its distinct-decimal and per-family explicit-process conditions. Policy version: `2026-09-11-v0.10`.
- Corrected the status of sibling PR #24 to merged. Sibling PR #27 proposes disabling the normal BR26 invocation and fixing BR27; it is not deployed.
- Corrected the reviewed `SEL-0019` selection rubric to retain BR16 coverage without requiring BR26 or inventing frying ordinals.
- Updated index summaries, regression tests and the RAG manifest. The final audit and pinned-source reproduction are in `reports/audits/2026-09-11-br26/`.

## [2026-09-09] correction | Align BR26 guidance with root-scoped validation

- Corrected the sibling-validator status: BR26 runs there, while issue #23 identified cross-root `ordCode` resolution that could cause false-positive and false-negative results.
- Documented the single-warn-group correction in automatic-couscous PR #24 and kept missing root-scoped ordinal evidence or an unattested validator result explicitly non-authoritative.
- Aligned the operational rule with EFSA's method scope: once at least one explicit process is present, compare the combined explicit and implicit process set; do not check implicit-only sets.
- Required the experimental solver to defer BR26 and BR27 when root-scoped ordinals or an attested root-scoped validator result are unavailable rather than guessing.

## [2026-08-01] correction | Preserve the marketed-dry infusion exception

- Added the EFSA rule that spices and non-tea herbal infusion materials remain raw commodities in their normally marketed dried state, while *Camellia sinensis* follows the fresh-raw to dried/fermented-derivative path established in the 2015 maintenance.
- Clarified that `A04KK` is scoped to *Camellia sinensis* and that a `BR19` rejection of explicit drying does not by itself prove that a nearby derivative candidate covers the product.
- Kept the exception out of the always-attached runtime rules, placed one compact canonical statement in prompt-visible base-term guidance, and added varied regression coverage outside runtime prompts.

## [2026-07-31] runtime | Cache the stable Sonnet selector prefix

- Split the Anthropic page-selector request into a stable catalog block and a per-case block, with an explicit five-minute cache breakpoint after the catalog. The cached prefix includes the tool schema, selector instructions, selection guidance, and complete scope-specific page catalog; only the current coding case remains uncached.
- Kept non-Anthropic selectors on their existing prompt format and retained cache creation/read token accounting in the selector trace.
- Verified against live Sonnet 5 calls: the first request created a 4,110-token cache entry and a second request with a different coding case read the same 4,110 tokens from cache with zero cache creation tokens.

## [2026-07-31] service | Deduplicate wiki-RAG chunk metadata

- Removed the second `Page` / `File` / `Category` / `Section` / `Summary` envelope that `/wiki/ask-rag` added around chunks whose indexed content already carried the same metadata.
- Kept one canonical authority-aware header for the answerer, omitted empty `Source tier: None` fields, and moved the Qdrant similarity score out of the prompt while preserving it in retrieval trace metadata.
- Added backward-compatible normalization for the existing Qdrant collection, so the prompt shrinks immediately without requiring a reindex.

## [2026-07-30] evaluation | Add end-to-end Ragas endpoint/model harness

- Added `scripts/wiki_ragas_eval.py` to compare `/wiki/ask` and wiki-mode
  `/wiki/ask-rag` over the same reviewed DMT questions and answer models.
- Kept Sonnet 5 fixed as the default `/wiki/ask` selector so answer-model
  comparisons do not silently change retrieval policy.
- Added deterministic answer assertions and reference-page coverage alongside
  optional Ragas answer-accuracy, faithfulness, factual-correctness,
  context-precision, context-recall, and per-case rubric metrics.
- Added a call-budget dry run, full response and trace capture, a reviewed case
  schema, unit tests, and result summaries grouped by endpoint and answer model.
- Added the ten supplied DMT questions as an end-to-end pilot dataset, reusing
  existing reviewed selector gold for four cases without inventing answer gold
  for the other six.
- Ran Claude Sonnet 4.6 and local Gemma 4 12B over both endpoints. The pilot
  exposed complete but over-expanded `/wiki/ask` contexts, 41.7% must-have
  recall plus wrong-domain leakage from `/wiki/ask-rag`, and an 8192-token local
  context limit that caused eight of ten Gemma `/wiki/ask` calls to fail.

## [2026-07-30] evaluation | Run frontier ask and RAG model matrix

- Ran the ten DMT questions through `/wiki/ask` and `/wiki/ask-rag` with Claude
  Sonnet 5, Claude Haiku 4.5, GPT-5.6 Terra, and GPT-5.6 Luna.
- Added Anthropic JSON-schema structured output for answer synthesis after the
  initial Sonnet run exposed repeatable malformed-JSON integration failures.
- Added `scripts/wiki_ragas_score_results.py` so Ragas can judge frozen endpoint
  outputs without rerunning stochastic retrieval or page selection.
- Scored the canonical 80 successful answers for reference-free faithfulness
  with Claude Sonnet 4.6 as judge. Terra was the strongest `/ask-rag` answerer
  and Luna had the highest `/ask` faithfulness, while manual review rejected
  Haiku as a default because of internal answer contradictions.
- Confirmed that answer-model choice does not repair retrieval: `/wiki/ask-rag`
  retained only 41.7% reviewed must-have page recall, while `/wiki/ask` expanded
  a seven-page selection budget to roughly thirteen pages on average.

## [2026-07-30] retrieval | Enforce the ask page budget

- Changed `/wiki/ask` so `max_pages` is a strict cap on the final answer
  context, rather than only a cap on the initial selector output.
- Disabled related-page graph expansion by default.
- When explicitly enabled, expansion now ranks curated neighbours against the
  question, can fill only slots left inside `max_pages`, and cannot introduce
  domain overlays that the selector did not choose.
- Removed the legacy `index.md` placeholder from `/wiki/ask`; the selector
  already receives the catalog separately, so the index no longer consumes a
  page slot or leaks into answer context.
- Updated model-sweep, endpoint-comparison, and Ragas evaluation defaults so
  diagnostic scripts no longer silently re-enable expansion.
- On the four reviewed DMT questions, the default minimal mode returned 4.75
  pages on average with 70.8% required-page recall, 100% precision, and no
  prohibited pages. Explicit safe expansion returned exactly seven pages with
  93.8% recall, 100% precision, and no prohibited pages.

## [2026-07-30] runtime | Make Terra the default ask answerer

- Set `gpt-5.6-terra` as the default answer model for both `/wiki/ask` and
  `/wiki/ask-rag`, based on the frontier-model evaluation.
- Kept Sonnet 5 as the `/wiki/ask` page selector and preserved per-request
  answer-model overrides.
- Updated default answerer construction so a configured OpenAI model routes
  through the JSON completion client instead of the Anthropic messages client.

## [2026-07-30] evaluation | Retest Terra as ask page selector

- Extended `scripts/selection_eval.py` with a recorded `--selector-model`
  override and per-call selector wall-time scoring.
- Ran Sonnet 5 and GPT-5.6 Terra over the current eight-case ask gold at five
  repeats each.
- Both models achieved 100% must-have recall and 100% leak-free selection in
  all 40 calls. Sonnet had higher median precision (90.6% versus 86.3%); Terra
  reduced mean selector latency by 29.2% (3.778 seconds to 2.675 seconds).

## [2026-07-29] correction | Stop index.md leaking into context packs

- Added `index.md` to the deterministic context-pack drop policy. It remains available as internal selector trace metadata but can no longer consume a prompt page slot or appear as coding guidance.
- Added regression coverage for dropping it before skeleton backfills and optional-page trimming.

## [2026-07-28] correction | Fix raw-term F01 and F04 facet guidance

- Removed the overbroad matrix prohibition on `F01` and `F04` for raw commodities. The corrected rule permits explicit `F01` to narrow a generic implicit raw source while still forbidding redundant restatement, and permits `F04` on raw or derivative terms only for minor later-added ingredients, coatings, flavourings, or decorations under `BR12`.
- Updated the policy contract and term-type matrix together, and added regression coverage for both general rules so future distillation does not restore either blanket prohibition.
- Resynced the curated Qdrant wiki collection after the correction: 266 chunks across 33 pages, with zero missing, stale, or orphaned chunks. Fixed the incremental indexer so an existing collection is reused instead of failing with `409 Conflict`.

## [2026-07-28] maintenance | Upgrade the hosted page selector to Sonnet 5

- Updated the page-selector role (`WIKI_CONTEXT_MODEL`) from `claude-sonnet-4-6` to the official Sonnet 5 API identifier, `claude-sonnet-5`.
- Updated the selector's code fallback and configuration/request examples. Other wiki roles remain on their existing model assignments.

## [2026-07-27] maintenance | Add page-diverse wiki-RAG retrieval and evaluation

- Split wiki-RAG candidate retrieval from final evidence assembly: the opt-in `diverse_pages` strategy oversamples Qdrant candidates and fills the requested page budget with the highest-ranked chunk from each unique page, while the production default remains `legacy_topk` and source-document RAG retains its existing top-K chunk behavior.
- Added retrieval trace metrics for candidate limits, candidate duplication pressure, pre-assembly top-K waste, final page-slot waste, selected pages, and dropped duplicate chunks.
- Added a deterministic wiki-RAG scoring module, five reviewed retrieval seed cases, and a retrieval-only eval runner that makes embedding/search calls without invoking an answerer.
- On the five-case smoke comparison, page diversification raised mean must-have recall from 0.333 to 0.550 and mean unique pages from 3.0 to 7.0 with essentially flat retrieval latency (~316 ms). Leak-free rate fell from 0.60 to 0.20 because the newly available slots exposed the already-known lack of domain and maintenance filtering; that is the next evidence-gated phase after the wiki update.

## [2026-07-09] maintenance | Add wiki LLM cost guardrails

- Added `POST /wiki/ask/select-pages` for ask-scope selector evaluation without graph expansion or an answerer call; the shared eval runner now records selector tokens from this one-call path.
- Made context-pack `max_pages` a strict final response cap, including `RUNTIME_RULES.md` and deterministic skeleton backfills. Required base-term, facet, and validation roles are protected while optional pages are trimmed. Restored the production and gold-set default from 9 to 7; callers can still opt into 9 explicitly.
- Added preflight eval guards: more than 3 repeats requires `--allow-high-repeats`, estimated calls default to a hard cap of 200, and `--dry-run` validates the budget without network calls or report writes.
- Made adaptive thinking opt-in for routine wiki lint and source intake. Explicit thinking still uses the larger 8k/9k ceilings; routine runs stay at 4k/5k and the code now states that a larger ceiling can permit more billed output rather than calling it cost-neutral.

## [2026-07-06] maintenance | Reconcile validation-rules severity table with business-rules authority

- Fixed the `validation-rules.md` Severity Model table to mirror [[business-rules]], the single authority: moved `BR17`, `BR19`, `BR20`, `BR21`, `BR25` into the `ERROR` bucket (they were incorrectly in `HIGH`/omitted), restored `BR14` to `HIGH`, and added an explicit deferral note so the overview page tracks the canonical page instead of drifting from it (lint findings recorded in `reports/selection-evals/2026-07-05-phase2-r3/`).
- Added the missing `BR19` callout to `validation-rules.md` High-Impact Blocking Rules prose so the forbidden-processes-on-raw ERROR rule is highlighted alongside `BR17`/`BR20`/`BR21`, matching its table severity.
- Verified severities against the sibling validator (`Foodex2 Code Validator`): the runtime data file `data/warningMessages.txt` (`SemaphoreWarningLevel`) marks `BR17`, `BR19`, `BR20`, `BR21`, `BR25` as `ERROR` and `BR14` as `HIGH`, matching `business-rules.md`, which was already correct and left unchanged.
- Checked the other validation-layer pages (`structural-validation.md`, `process-validation-rules.md`, `term-type-facet-constraints.md`) for contradicting severity statements: none assert a specific severity label for the affected rules (they describe blocking behaviour, not the severity bucket), so no changes were needed there.

## [2026-07-06] maintenance | Wording-control arm verdict, budget probe, max_pages=9 adoption

- Wording-control arm (Phase 4): output-shape hint rewrites closed all 5 targeted systematic misses but displaced other pages under the fixed 7-page budget (11 new systematic pairs); the one permitted revision traded them back (oscillation confirmed — wording under a fixed budget is zero-sum).
- Budget probe at `max_pages=9` with the strong wording: recall 0.8923 -> 0.9380, systematic pairs 9 -> 4, backfill 0.128, selector tokens flat, packs ~+1.1k tokens. Confirms the page budget was the binding constraint on displacement.
- Adopted: context-pack `max_pages` default 7 -> 9 (David, 2026-07-06); gold-case requests aligned; run-1 wording kept. Selection work closes with a 4-pair accepted rump (two wording-immune sibling competitions, two term-type stragglers); no mechanism phase. `/wiki/ask` default unchanged.

## [2026-07-06] maintenance | Wording-control arm measured: NOT CLOSED, mechanism phase justified

- Measured the Phase 4 wording-control arm (design: `docs/superpowers/specs/2026-07-05-wording-control-arm-design.md`) against the phase3 baseline: 39 reviewed cases × 5 passes per run, fresh instances (ports 8015/8016, `skeleton_enforcement` probed), both permitted configurations exercised — the Task-1 wording as merged (`phase4-wording-arm`) and the single allowed revision round (`phase4-wording-arm-rev1`: `code-string-format.md` gate tightened to multi-segment constructions, Completeness Rubric sentence softened to "in addition to — never instead of").
- Run 1 closed all five Pattern A/B target pairs at 5/5 picks each but induced **11 new systematic pairs by displacement**: the widened assembly hint fired in 31/39 cases, consuming a selector slot, and `term-type-facet-constraints.md`/`implicit-vs-explicit-facets.md` fell out of packs with the validation role still covered, so the failsafe never fired (recall 0.8731 vs bar >0.8923, backfill 0.1795→0.2821). Rev1 cut displacement to 3 new pairs and restored backfill to 0.1795 but **reopened Pattern A** (csf picks 0/5, 1/5, 0/5) — the tightened gate fires on query-visible code strings (acceptable-tier cases), never on output-inferred multi-segment needs (recall 0.8795, still below bar). Pattern B (`validation-rules.md`, SEL-0038/0039) closed durably in both runs — the arm's one keepable wording win. SEL-0034 (`business-rules.md`) proved wording-immune: `process-validation-rules.md` picked 5/5 under both hint versions.
- **ARM VERDICT: NOT CLOSED — wording alone cannot close the systematic within-role ceiling; the mechanism phase is justified.** The two runs form an oscillation, not a convergence: hint strengthening reallocates ~6 fixed pack slots among must_haves instead of adding coverage (ttfc is must_have in 34/39 cases). The data specifically favours finer-grained roles (split validation into structural/business-severity/review, own role for term-type coverage) over more prompt iteration; a bounded completeness critic remains the fallback. Precision (0.9524/0.9469), leak-free (1.0/1.0), and tokens (~3560/~3587 ≤ 3,836) passed in both runs. Doctor clean, 106 tests green. Full verdict tables and caveats: `reports/selection-evals/2026-07-06-phase4-wording-arm-rev1/triage.md`.

## [2026-07-05] diagnostic | Expanded gold set + phase3 baseline: systematic recall ceiling confirmed

- Expanded the selection gold set from 15 to 39 reviewed cases (`evals/selection/gold_cases.json`): 13 DMT-mined no-domain cases with official codes and empty candidate hints, 11 synthetic cases designed so the coverage floor holds — every validation and facet page is must_have in ≥ 3 cases, including the four previously-untested pages (`structural-validation.md`, `validation-rules.md`, `business-rules.md`, `code-string-format.md`).
- Cross-check labeling (`scripts/gold_crosscheck.py`, second model, hint-only, blind to drafts) over the 24 new cases: 20 genuine must_have disagreements (glob-aware), 3 agreements once glob-expansion noise is stripped, 1 cross-check parse error (SEL-0030). All resolved by David: drafts kept (full-page grounding beats hint-only), cross-check-only must_have additions folded into `acceptable`. Report: `reports/gold-crosscheck/2026-07-05/`.
- Added the miss-frequency instrument to `scripts/selection_eval.py` (`wiki_api.selection_scoring.miss_frequency`): per-(case, page) miss counts across `--repeats` passes, split into systematic (missed in ≥ ceil(2/3·repeats) passes) vs stochastic — the gauge that separates a real selection gap from selector dice.
- Ran phase3-baseline (`reports/selection-evals/2026-07-05-phase3-baseline/`, 39 cases × 5 passes): recall median 0.8923, precision 0.9420, leak-free 1.0, backfill_case_rate 0.1795, selector tokens ~3487/case. Not comparable to phase2 rates — the denominator changed; the old 15-case subset still scores 1.0/0.9833 recall per pass.
- **Gate verdict: the systematic within-role ceiling is real** — 9 systematic (case, page) pairs, concentrated on `code-string-format.md` (0/5 picks in all 3 of its must_have cases), `validation-rules.md` (0/5 in 2 of 3), and `business-rules.md` (0/5 in 1 of 3), the role-covered-but-wrong-page failure phase 2 predicted; a follow-up mechanism phase (wording control arm first, then output-shape-aware completeness) is recommended and measured against this set, not built here. Full triage with label-review candidates: `reports/selection-evals/2026-07-05-phase3-baseline/triage.md`.

## [2026-07-05] maintenance | Candidate-aware selector: catalog, guidance, phase2 eval

- The context-pack page selector now runs on selection metadata instead of index summaries: every prompt-facing page (24 pages across runtime/guidance/validation/domain_overlay) carries a `select_when` frontmatter hint, served to the selector as a generated catalog (`WikiStore.selector_catalog()`, per-request, no build step), and `selection-policy.md` gained a service-loaded `## Selector Guidance` section injected into the selector system prompt (termType meanings, overlay activation, completeness rubric). The doctor enforces both (`selection_metadata` check: non-empty `select_when` ≤ 400 chars on all prompt-facing pages, guidance section present); `SCHEMA.md` and `INGEST_WORKFLOW.md` document the writing rules. The Phase 1 failsafe is untouched.
- Ran the Phase 2 acceptance eval (3 repeats, medians) against the phase1-r3 reference (`reports/selection-evals/2026-07-05-phase1-r3/`). The initial configuration missed the bar and both permitted revision rounds were used (wording-only changes to `select_when` hints and Selector Guidance prose; no gold-label, failsafe, or case-specific changes). Final (`reports/selection-evals/2026-07-05-phase2-r3-rev2/`): backfill_case_rate 0.8667 → 0.2000 (the ongoing scoreboard — the failsafe now fires in ~3/15 cases instead of ~13/15), recall 0.9667 (equal to reference), precision 0.9733 → 0.9889, leak-free 1.0, selector tokens ~3553/case (≈3% below reference, well under the 1.5× ceiling). Both Phase 2 target cases closed by the selector itself: SEL-0011 (`implicit-vs-explicit-facets.md`) 3/3 passes, SEL-0005 (`process-validation-rules.md`) 2/3 — at the bar, not above it.
- Supervised lint over the 5 validation pages + 3 guidance spot-checks found no bright-line violations in the hints; content findings (BR severity-table inconsistency between `business-rules.md` and `validation-rules.md`, `process-facets.md` hint promising A2-code lookup the prompt projection omits) are recorded in `reports/selection-evals/2026-07-05-phase2-r3/` for follow-up, not fixed here.
- Residual, recorded as Phase 3 evidence: with the selector covering the validation role with varied pages, the role-level failsafe no longer catches a picked-`process-validation-rules` / skipped-`term-type-facet-constraints` pack (role covered, no backfill, but ttfc is gold-must_have in 14/15 cases) — single-pass ttfc misses moved around across runs. A role-level floor guarantees *a* validation page, not *the* one. Doctor clean, 88/88 tests green. Full triage: `reports/selection-evals/2026-07-05-phase2-r3/triage.md`.

## [2026-07-05] maintenance | Selection skeleton failsafe for context-pack

- Added a selection-skeleton policy page defining the required page roles (base_term, facet, validation) as global structural invariants that apply to every code-construction pack, plus a deterministic maintenance/orientation drop rule, and registered it with the doctor so the policy block stays parseable and in sync with the wiki store. Domain overlays (e.g. reporting-domain-specific guidance) are deliberately excluded from the skeleton — that's selector judgment, queued as Phase 2, not a structural role.
- Enforcement is now live on `POST /wiki/context-pack`: after the LLM selector picks pages, a deterministic pass backfills any missing required role and drops maintenance/orientation pages from coding packs. The response trace now carries `trace.skeleton_enforcement` (`policy_version`, `backfilled`, `dropped`, `selector_covered_roles`), and selector misses are logged for future tuning.
- Extended `scripts/selection_eval.py` to report the new failsafe layer: per-case `backfilled`/`dropped` lists, and summary-level `backfill_case_rate` / `mean_backfills_per_case`.
- Ran the Phase 1 eval (`reports/selection-evals/2026-07-05-phase1/`, 15 reviewed cases) against the enforcement-enabled build. Versus baseline (`reports/selection-evals/2026-07-05-baseline/`): mean must-have recall 0.7278 → 0.9667, mean precision 0.9144 → 0.9600, leak-free rate 0.9333 → 1.0000, mean pack chars 16,031 → 18,791. New scoreboard metric: backfill_case_rate 0.9333 (14/15 cases needed at least one backfill), mean_backfills_per_case 1.067 — confirming the skeleton floor is doing real work, not a no-op. Selector token cost unchanged (~3600/case) since enforcement adds no LLM call. Residual misses: SEL-0005 (`process-validation-rules.md`) and SEL-0011 (`implicit-vs-explicit-facets.md`) remain, as anticipated — both are Phase 2 candidate-signal evidence (selector needs to read candidate termTypes), not category-skeleton gaps, and are queued behind this work rather than chased here. Caveat, per the phase1 triage: SEL-0009's leak closure and part of SEL-0014's gain reflect selector run variance this run — the drop path is unit/integration-tested but was not exercised by this eval run, so the leak-free 1.0000 should not be read as fully mechanism-earned.

## [2026-07-05] diagnostic | Page-selection gold set + baseline eval

- Added a measurement layer for `/wiki/context-pack` page selection: deterministic scorer (`wiki_api/selection_scoring.py`), a 15-case reviewed gold set with must_have/acceptable/must_not labels (`evals/selection/`), and an eval runner (`scripts/selection_eval.py`). Plan: `docs/superpowers/plans/2026-07-05-page-selection-improvement.md`.
- Baseline (`reports/selection-evals/2026-07-05-baseline/`): mean must-have recall 0.73, precision 0.91, leak-free 0.93. Dominant failure is a whole-category miss of the validation layer — `term-type-facet-constraints.md` absent from 10/15 packs. Triage opens Phase 1 (deterministic category skeleton) as top priority; Phase 2 (candidate-aware selector) queued for two residual candidate-signal misses.
- This is a diagnostic baseline, not a guidance change; no wiki page semantics were altered.

## [2026-07-04] maintenance | Add model-facing wiki architecture orientation

- Added `WIKI_ARCHITECTURE_FOR_MODELS.md` as a first-class orientation page for models and maintainers that need the full architecture, structure, runtime endpoints, retrieval modes, source tiers, Qdrant role, and maintenance philosophy in one place.
- Registered the page in the wiki store and index so it is served by the local wiki and checked by the deterministic doctor.
- Linked the page from `README.md` and `SCHEMA.md` so future handoffs can use it as the canonical architecture briefing instead of reconstructing the system from scattered files.

## [2026-06-13] maintenance | Enable thinking for offline lint and source intake

- Added Anthropic adaptive thinking support to the supervised LLM lint runner, enabled by default for offline semantic review and disabled with `--no-thinking` or `WIKI_LINT_THINKING=0`.
- Added `python -m wiki_api.source_intake` for LLM-assisted source impact reports before ingest, using `WIKI_INTAKE_MODEL` and adaptive thinking by default.
- Kept runtime wiki endpoints unchanged: `/wiki/ask`, `/wiki/context-pack`, and `/wiki/ask-rag` do not enable thinking by default.

## [2026-06-12] ingest | Extract ANSES expert guidance into operational pages

- OCR-extracted the ANSES FoodEx2 codification guidance v3 because the embedded PDF text layer omitted much of the body text.
- Expanded `anses-codification-guidance.md` from a source note into an extracted `expert_guidance` page covering base-term workflow, facet workflow, missing-term conventions, mixed products, range values, and dataset QC checks.
- Patched the core operational pages where ANSES adds reusable guidance: type-before-origin base selection, browser-order caveats, implicit facets as narrowing evidence, range-value handling for single-cardinality numeric facets, flavouring/ingredient review, and practical batch-validation filters.
- Added a sparse-PDF OCR fallback to the source Qdrant indexer so raw-source retrieval can index the ANSES PDF body text rather than the incomplete embedded text layer.
- Kept authority boundaries explicit: ANSES guidance informs conventions and examples, while current EFSA catalogue data, business rules, ChemMon/domain guidance, and validator behaviour remain higher-authority sources.

## [2026-06-12] ingest | Add retroactive ANSES source impact report

- Updated `INGEST_WORKFLOW.md` so future source ingests include a source impact report before operational page edits.
- Added `reports/source-intake/anses-codification-guidance-2025-12-v3.md` as a retroactive report for the ANSES document, covering novelty, overlap, conflicts, ingest risks, justified wiki changes, and candidate regression cases.
- Linked the report from `anses-codification-guidance.md` so the expert-guidance page keeps its intake rationale visible.

## [2026-06-11] source | Add source-tier metadata and ANSES guidance intake

- Added optional `source_tier` page metadata with deterministic doctor validation for `authoritative_rule`, `expert_guidance`, `local_policy`, and `diagnostic`.
- Added `FoodEx2 codification guidance_2025_12_v3.pdf` to `foodex2_docs/` and created `anses-codification-guidance.md` as an `expert_guidance` source note.
- Documented that ANSES guidance can support workflow, examples, conventions, and interpretation, but should not silently override EFSA catalogue data, business rules, ChemMon reporting obligations, or validator behaviour.

## [2026-06-10] guidance | Clarify VMPR blood-related biological sample default

- Tightened the VMPR non-food biological sample boundary so active VMPR biological-sample rows for blood, blood serum, and plasma default to `A0C60 Non-food animal-related matrices` with explicit `F01` source and `F02` part-nature.
- Documented whole blood as a structural grey area: FoodEx2 has food-chain blood terms, while maintenance 2021 added blood-related `F02` descriptors for ASF/WGS biological sample description. Preserve the normal edible-blood path for explicit food-chain rows, including `is_food=true`, edible products, blood ingredients, slaughterhouse food commodities, ordinary all-domain food matrices, or where VMPR biological-sample context is absent.
- Added the blood/serum/plasma `F02` descriptor signal: blood `F02.A06AL`, blood serum `F02.A0CEY`, plasma `F02.A0CEX`; source animals still come from catalogue evidence.

## [2026-06-07] maintenance | Update validator-rule guidance for MTX 17.1 and BR13/BR19/BR26

- Updated the validation layer for the sibling validator's MTX `17.1` status: imported 2026-06-06, `PUBLISHED MINOR`, 31,690 terms, last EFSA update 2026-04-28.
- Replaced broad "no F03 on raw" wording with the ICT-derived seven-code BR13 disintegration list: `A06JD`, `A06JE`, `A06JF`, `A06JG`, `A07Y2`, `A07Y3`, and `A07Y4`.
- Documented the BR19 stale-data problem: upstream `BR_Data.csv` is frozen at 2020-05-20, so the sibling validator can emit transparent `BR19+` extension warnings from `data/BR_Data.extension.csv` unless `STRICT_ICT_PARITY=1` is set.
- Added the BR26 known-divergence note: stock ICT and the sibling validator are effectively silent in the observed state, though for different implementation causes, so process-composition guidance should not rely on BR26 firing.

## [2026-06-06] policy | Treat wiki pages as coding evidence

- Updated `RUNTIME_RULES.md` so downstream classifiers treat returned wiki pages as coding knowledge, not merely background text.
- Kept the anti-invention guard by allowing only codes explicitly present in candidates, returned wiki pages, catalogue data, or validator evidence.
- Clarified that when the wiki establishes a required concept but no explicit code is present in returned evidence, the classifier should mark the candidate set incomplete instead of forcing a misleading near-match.

## [2026-06-06] guidance | Clarify VMPR non-food blood matrices

- Strengthened `vmpr-foodex2.md` so blood, blood serum, and plasma taken as VMPR non-food biological samples are routed to `A0C60 Non-food animal-related matrices` with explicit `F01` and `F02`, while preserving the ordinary FoodEx2 workflow for edible blood products outside VMPR non-food sampling.
- Grounded the rule in ChemMon 2025/2026 examples: non-food matrices use `A0C60`, and sheep blood serum is shown as `A0C60#F01.A0CDE$F02.A0CEY`.
- Updated the ChemMon overview and wiki index summary so retrieval exposes the blood/serum/plasma boundary without applying it to ordinary all-domain food coding.

## [2026-05-31] maintenance | Add deterministic wiki RAG drift checks

- Added `GET /wiki/rag/status` and `scripts/wiki_rag_status.py` to compare the current markdown-derived wiki chunks with the live `foodex2_wiki_markdown_v1` Qdrant collection.
- Added optional `python -m wiki_api.doctor --check-rag-index` coverage so missing, stale, orphaned, malformed, or embedding-mismatched chunks can fail maintenance checks when Qdrant is available.
- Extended the markdown indexer with `--delete-orphans` and `--manifest-path` so incremental rebuilds can remove stale chunks and write a reproducible manifest for the derived index.

## [2026-05-30] service | Add Qdrant-backed ask endpoint for DMT A/B tests

- Added `POST /wiki/ask-rag` as a compact guidance endpoint backed by Qdrant retrieval.
- Kept `/wiki/ask` unchanged as the service-owned page-selector synthesis path.
- Documented the DMT four-condition test contract: ask off, ask + wiki, ask + wiki RAG, and ask + source RAG.
- Added mocked API tests for both `wiki` and `source` retrieval modes.

## [2026-05-30] service | Add ask model overrides

- Added optional per-request `selector_model` and `answerer_model` fields to `POST /wiki/ask`.
- Kept the existing environment-driven defaults unchanged when callers omit the override fields.
- Updated the request contract documentation so callers can choose the cost, latency, and accuracy point for broad wiki guidance without changing service configuration.
- Added `scripts/wiki_ask_model_sweep.py` to compare `/wiki/ask` responses, citations, token totals, and timings across model choices.
- Extended `/wiki/ask` overrides beyond Anthropic so `gpt*` models route through OpenAI and `gemini*` models route through the Gemini API.

## [2026-05-30] retrieval | Add markdown Qdrant A/B index

- Added `scripts/index_wiki_qdrant.py` to build `foodex2_wiki_markdown_v1` from the curated markdown wiki using Voyage contextualized embeddings.
- Created the local Qdrant collection with 32 pages, 250 section-aware chunks, cosine vectors at 1024 dimensions, and keyword payload indexes for page/category/section filtering.
- Added `scripts/search_wiki_qdrant.py` so retrieval experiments can probe the markdown vector index before wiring it into any API path.
- Documented that the Qdrant collection is a derived A/B testing artifact; markdown remains the authored source of truth.

## [2026-05-30] retrieval | Add raw source Qdrant index

- Added `scripts/index_source_qdrant.py` to build `foodex2_source_docs_v1` from immutable source files under `foodex2_docs/`.
- Indexed 18 source files into 913 chunks using Voyage contextualized embeddings at 1024 dimensions, with keyword payload indexes for source file, source path, suffix, and location.
- Kept the source collection separate from the markdown collection so A/B tests can distinguish curated guidance retrieval from raw-source evidence retrieval.
- Updated the Qdrant probe script to display either wiki-page metadata or source-document metadata.

## [2026-05-29] documentation | Document wiki guidance and page-evidence modes

- Updated the project documentation to treat `POST /wiki/ask` as a first-class compact guidance endpoint alongside `POST /wiki/context-pack`.
- Clarified that `/wiki/ask` is useful for short strategy briefs and "what should I think about?" questions, while `/wiki/context-pack` remains the page-evidence path for downstream classifier prompts.
- Added `WIKI_ANSWERER_MODEL` to the documented environment overrides and updated the endpoint list, response summaries, architecture flow guidance, schema runtime serving rules, and index summaries.
- Recorded the practical downstream flow distinction: quick guidance can come before candidate retrieval, while full page context should be reserved for auditability, domain-sensitive cases, facet-heavy cases, or validation-sensitive prompts.

## [2026-05-24] maintenance | Add supervised LLM lint runner

- Added `python -m wiki_api.llm_lint` for manual, supervised semantic review of selected wiki pages or the full served wiki.
- The lint runner combines wiki-doctor output, index/log context, graph summary, prompt-projection policy, page backlinks, raw page text, and prompt-projected text into one LLM report payload.
- Reports are written under `reports/wiki-lint-*.md` by default and are intentionally ignored so lint findings remain review artifacts unless promoted into a deliberate PR.

## [2026-05-23] maintenance | Add wiki doctor and maintenance loop

- Added `wiki_api.doctor` for deterministic wiki health checks covering index registration, page-category registration, link resolution, prompt projection, graph orphans, and source-reference warnings.
- Added scheduled and manual GitHub Actions coverage for the wiki doctor so maintenance drift is reported outside normal feature work.
- Added `MAINTENANCE_WORKFLOW.md` to document deterministic checks, supervised LLM lint, and the maintainer loop.

## [2026-05-23] service | Add deterministic wiki find

- Added `GET /wiki/search` as a non-LLM text finder over served wiki pages, with quoted phrase support, page categories, and snippets.
- Added a Find panel to `/wiki/view` so users can verify whether a claimed rule or phrase exists in the wiki before asking an LLM to interpret it.

## [2026-05-19] ingest | Add domoic acid scallop reporting overlay

- Added the EFSA/IDATA scallop matrix workbook `Reportable Scallops list of FoodEx2 codes - MTX.xlsx` as immutable source material and generated `domoic_acid_scallops_mtx.csv` as the normalised lookup extract.
- Created `domoic-acid-scallops.md` as a contaminants-domain overlay for domoic acid in scallops, including the source-provided `sampMatCode` / `sampMatText` matrix table and the FAREA `origFishAreaCode` recommendation.
- Routed domoic-acid/scallop signals through the chemical-monitoring, contaminants, domain-validation, index, schema, README, and API page-category layers.

## [2026-05-18] guidance | Add facet category reference

- Added a compact `Facet Category Reference` table to `facet-coding-rules.md` so prompt contexts can map facet descriptor candidates to `Fxx` families without carrying a full descriptor catalog.
- Clarified that greenhouse or under-glass growing descriptors belong under `F21` production method or growing condition, while exact descriptor membership still comes from candidate or validator metadata.
- Linked `packaging-facets.md` from the facet page because the reference table now includes `F18` and `F19`.

## [2026-05-14] maintenance | Consolidate GitHub cleanup branch

- Consolidated the stale VMPR legislative-mapping PR, LaunchAgent PR, and local chemical-monitoring overlay commit onto a fresh branch from `main`.
- Replaced hard-coded local LaunchAgent paths with a rendered template installer so the service definition works across checkout locations.
- Added minimal GitHub Actions coverage for the Python test suite and ignored local Codex/Claude experiment artifacts that should not be committed.
- Normalized VMPR mapping inline citation prefixes so model-facing page cleaning strips source boilerplate correctly.

## [2026-05-14] architecture | Define knowledge architecture stance

- Added `KNOWLEDGE_ARCHITECTURE.md` to capture the repo's compiled-wiki, markdown-graph, and long-source ingest strategy.
- Recorded that separate vector or graph infrastructure should wait for observed retrieval failures, because FoodEx2 source additions are rare and source interpretation needs deliberate review.
- Registered the architecture page in the wiki index, schema, API catalog, graph categories, and tests.

## [2026-05-09] maintenance | Split chemical-monitoring reporting-domain overlays

- Added conditional domain pages for pesticide residues, contaminants, VMPR, and additives/flavourings so domain-specific FoodEx2 rules are retrieved only when the reporting context or candidate set activates them.
- Updated the chemical-monitoring entry page to route to those domain pages and state that default FoodEx2 coding remains all-domain when no reporting domain is known.
- Registered the new pages in the wiki index, schema, viewer quick links, and API page categories as `domain_overlay`.

## [2026-04-22] ingest | Add VMPR legislative mapping overlay

- Added `raw/efsa-guidance/vmpr-legislative-mapping.md` from the new EFSA VMPR guidance PDF to capture the downstream ETL / LLDB mapping from `sampMatCode` into `Game`, `Wild`, `FoodClassVMPR`, and `FoodClassVMPR_report`.
- Patched `chemical-monitoring-foodex2.md` and `domain-specific-validation.md` so the existing VMPR overlay pages now explain why `F21`, `F23`, `F20`, and `F33` matter for downstream legislative classification, not only for validation.
- Updated `index.md` so the new VMPR mapping page is visible to selectors and human readers as a first-class domain-overlay page.
- Updated the compact graph category mapping so the new VMPR page is emitted as `domain_overlay`, with uncategorized guidance pages now falling back to `guidance` instead of `unknown`.

## [2026-04-22] service | Add macOS LaunchAgent template for persistent wiki API

- Added `deploy/launchd/com.chili36.foodex2-wiki.plist` so the wiki API can run under `launchd` instead of a transient foreground Codex process.
- Documented the install, reload, health-check, and log-inspection commands in `README.md`.
- This is intended to keep `127.0.0.1:8010` alive independently of interactive Codex sessions.

## [2026-04-11] maintenance | Document the wiki relationship model

- Added an explicit relationship-model section to `SCHEMA.md` so the wiki now documents how pages relate to each other without pretending there is a separate graph database.
- Recorded the current edge types as `related` frontmatter, inline `[[...]]` links, `Relevant Policy`, `Relevant Business Rules`, and `index.md` as the hub node.
- Added a short README note so outside readers can understand that the wiki is graph-like even though it is still authored as markdown pages.

## [2026-04-11] service | Add generated graph and backlink views

- Added wiki graph extraction in `wiki_store.py`, derived from frontmatter `related`, inline links, policy references, business-rule references, and `index.md` catalog links.
- Added `GET /wiki/graph` for a generated adjacency map and `GET /wiki/pages/{page_name}/backlinks` for per-page incoming links.
- Kept the markdown files as the source of truth; the graph views are generated artifacts rather than a new manual layer.

## [2026-04-11] service | Add compact graph endpoint for visualization

- Added `GET /wiki/graph/compact` as a frontend-friendly graph view with node id, label, category, and link counts plus stripped-down edges.
- Derived compact node categories from the existing page families so browser clients can color and group the wiki without extra hard-coded logic.
- Kept the compact endpoint generated from the same markdown graph model as the full adjacency map.

## [2026-04-10] maintenance | Add runtime and schema layer documents

- Added `RUNTIME_RULES.md` as the compact prompt-facing rules file attached by `context-pack`.
- Added `SCHEMA.md` to define page types, frontmatter fields, section conventions, and the practical layer model for the repo.
- Updated `index.md` and `README.md` so the runtime layer and schema layer are visible as first-class parts of the knowledge base.

## [2026-04-10] service | Make context-pack runtime-first

- Changed `context-pack` page ordering so `RUNTIME_RULES.md` is returned first instead of `policy-contract.md`.
- Kept `context-pack` on the adaptive LLM page-selector path because page choice still needs to vary by case.
- Kept `policy-pack` and `solve` on the richer LLM-driven path, while updating retrieval tests for the runtime-first alpha `context-pack` flow.

## [2026-04-10] service | Clarify context-pack selector budget wording

- Replaced the opaque selector prompt wording about `non-index pages` with direct wording: the index is already provided, so the selector should request only the additional wiki pages it needs.
- Changed the default `context-pack` selector budget from 5 additional pages to 6 additional pages, which yields the intended default of up to 8 returned pages once `index.md` and `RUNTIME_RULES.md` are included.
- Kept the page budget request-scoped through `max_pages`, so it can be tuned later if runtime or cost proves worse than expected.

## [2026-04-09] ingest | Add cleaned validator business-rules source markdown

- Added `foodex2_docs/business_rules.md` as a cleaned source-layer markdown version of the validator's `BR01-BR31` rule set.
- Kept the content source-oriented and comprehensive, but stripped repeated severity boilerplate and formatting noise so future wiki ingests can work from a denser validator-policy artifact.

## [2026-04-09] maintenance | Add canonical business-rules wiki page and BR backlink workflow

- Added `raw/efsa-guidance/business-rules.md` as the canonical wiki target for `BR01`-`BR31`.
- Updated `index.md` so the validation layer now exposes that page directly.
- Updated `INGEST_WORKFLOW.md` to make business-rule backlinking mandatory for operational pages during ingest.
- Seeded `Relevant Business Rules` sections on the main validation pages so the pattern exists in the wiki itself, not just in process docs.

## [2026-04-09] maintenance | Backfill policy and business-rule traceability across all pages

- Added `Relevant Policy` sections across the full `raw/efsa-guidance/` set so every page now states which parts of `policy-contract.md` actually govern its use.
- Expanded `Relevant Business Rules` coverage across the full page set, including explicit "no single BRxx governs this page" language on conceptual and historical pages where that is the honest answer.
- Updated `INGEST_WORKFLOW.md` so future ingests must backfill both policy and business-rule relevance, not just validator-rule backlinks on operational pages.

## [2026-04-09] maintenance | Make the policy page prompt-first

- Removed service-layer and machine-readable framing from the top of `raw/efsa-guidance/policy-contract.md` so the first tokens seen by a downstream model are operational instructions rather than implementation notes.
- Kept the parseable policy sections intact so the API can still extract the policy contract while the visible markdown stays cleaner and more prompt-efficient.

## [2026-04-08] maintenance | Add formal ingest workflow playbook

- Added `INGEST_WORKFLOW.md` as the concrete playbook for future document ingest.
- Captured the actual working method used in this repo: structure scan first, topic-map updates second, durable-rule extraction third, and gap-patching later.
- Linked the workflow from `README.md` and `index.md` so future maintenance work has an explicit reference process.

## [2026-04-08] maintenance | Strengthen inline cross-linking on core guidance pages

- Added body-level `[[...]]` cross-links to the main rule hubs so the model-facing API sees the same knowledge graph that humans infer from frontmatter and the viewer.
- Focused the pass on `base-term-selection.md`, `process-facets.md`, `ingredient-facets.md`, `implicit-vs-explicit-facets.md`, `term-type-facet-constraints.md`, `facet-coding-rules.md`, `process-validation-rules.md`, and `chemical-monitoring-foodex2.md`.
- Kept the links procedural rather than decorative: decision pages now point directly to adjacent rule pages for term type, origin-chain, process, validation, and ChemMon exceptions.

## [2026-04-08] service | Always include policy-contract.md in API page content

- Updated all three wiki API endpoints (context-pack, policy-pack, solve) to always include `policy-contract.md` in the `pages_used` list and `pages` content.
- The policy contract was already returned as structured data but its page content was not included unless the page selector happened to pick it. Now the constitution, binding rules, tie-break rules, and anti-patterns are always visible to the consuming model.

## [2026-04-08] maintenance | Add F27 narrowing rule for broad derivative groups

- Added a general rule to `implicit-vs-explicit-facets.md`: when a derivative base term carries a broad implicit F27, narrow it with an explicit F27 to the specific source commodity instead of abandoning the derivative and reconstructing from raw + F28.
- Added a corresponding row to the "When To Add An Explicit Facet" table for the broad-group derivative case.

## [2026-04-08] maintenance | Add related project links to README

- Added direct GitHub links in `README.md` to the sibling FoodEx2 validator project, the ChemMon wiki, and DMT.
- Made the repo-level orientation clearer for readers arriving without the surrounding project context.

## [2026-04-08] maintenance | Expand the policy contract with core coding ground rules

- Strengthened `raw/efsa-guidance/policy-contract.md` so the schema layer now carries more of the real FoodEx2 coding policy instead of only a thin constitutional shell.
- Added explicit policy rules for avoiding hierarchy terms, choosing the correct origin facet family by food type, and rejecting explicit facets that merely repeat implicit base-term properties.
- Bumped the policy version so API consumers can tell they are receiving the fuller contract.

## [2026-04-08] maintenance | Add operational coding rules to the policy contract

- Expanded `policy-contract.md` again with scope-note checking, processed-term priority, term-type-specific facet focus, descriptive facet guidance, process-ordinal constraints, single-cardinality limits, F27 refinement, F03/F01 restrictions, code syntax, SSD2 length limit, and monitoring-flag carry-through.
- Kept the rules in both forms: structured frontmatter for the machine-readable API contract and a readable "Operational Rules" section for humans consuming the page directly.
- Bumped the policy version from `v0.3` to `v0.4`.

## [2026-04-08] maintenance | Make the policy page body canonical and return it first

- Removed policy-specific frontmatter from `policy-contract.md` and moved the machine-readable rule sections into the visible markdown body so ordinary wiki consumers and API consumers now read the same policy text.
- Updated the policy loader to parse the body sections instead of relying on frontmatter-only rule data.
- Changed wiki API page ordering so `policy-contract.md` is always returned first in `pages_used` and `pages`.

## [2026-04-08] service | Tighten page-selector routing cues

- Expanded the wiki page selector prompt so it now treats candidate term types, monitoring flags, packaging clues, and raw-vs-derivative ambiguity as first-class routing signals rather than relying mostly on the user query text.
- Strengthened the relevant `index.md` summaries so domain and validation pages advertise VMPR/VETDRUG, raw-vs-derivative process conflicts, and ingredient-characterisation keywords more explicitly.

## [2026-04-07] service | Add small compiled policy layer

- Added a small always-on policy contract to the API responses for `policy-pack` and `solve`.
- The contract includes a constitution, ordered decision procedure, binding rules, tie-break rules, and one explicit anti-pattern for raw-plus-`F28` reconstruction of standard derivative groups.
- Updated the solver so it treats this contract as the authoritative control layer and the wiki prose as supporting knowledge.

## [2026-04-07] maintenance | Move policy source into markdown

- Added `raw/efsa-guidance/policy-contract.md` as the source-of-truth policy page for the schema/control layer.
- Updated the API so it loads the policy contract from markdown frontmatter instead of defining it in service code.
- Linked the policy page from `index.md` so the schema layer is visible as part of the knowledge base.

## [2026-04-07] ingest | Add CHEMMON12 acrylamide F33 rule from EFSA clarification

- Added CHEMMON12 business rule detail to `domain-specific-validation.md`: paramCode trigger (`RF-00000410-ORG`), legal basis (Commission Regulation (EU) 2017/2158, Recommendation (EU) 2019/1888), and the implicit-override requirement.
- Added the implicit-facet exception to `implicit-vs-explicit-facets.md`: explicit `F33` is mandatory for acrylamide even when the base term already carries an implicit `F33`.
- Added a worked example to `chemical-monitoring-foodex2.md`: french fries `A0BYV#F33.A169H` with legislative class mapping.
- Source: EFSA official clarification on the ChemMon reporting channel, referencing CHEMMON12 and ChemMon 2026 guidance.

## [2026-04-06] maintenance | Add guiding principles to the wiki index

- Added a compact `Guiding Principles` section to `index.md` so the high-level FoodEx2 worldview is always available without consuming a separate page slot.
- Captured the key framing ideas that FoodEx2 is a scientific reporting language, is modeled top-down rather than bottom-up, prefers modular facets over term proliferation, and separates detailed input coding from downstream analytical aggregation.

## [2026-04-06] maintenance | Clarify derivative source vs added-ingredient logic

- Updated the facet and term-type pages to state the underlying origin-modeling rule explicitly: `F27` on a derivative answers what primary commodity the derivative was obtained from, while later-added characterising ingredients belong in `F04`.
- Kept the update generic and ontology-level, without adding a case-specific worked example.

## [2026-04-06] maintenance | Clarify derivative-base examples are illustrative

- Tightened the base-term selection wording so the list of nature-changing processes is explicitly illustrative rather than exhaustive.
- Added a note that the processed-base precedence rule should not be overridden just because a more specific raw commodity term exists.

## [2026-04-05] ingest | Initial FoodEx2 guidance compilation

- Created the first topic-oriented markdown pages under `raw/efsa-guidance/` from the EFSA FoodEx2 revision 2 guide, training materials, and chemical monitoring guidance.
- Seeded pages for overview, base-term selection, facet rules, implicit vs explicit facets, code-string format, process facets, and ingredient facets.
- Kept the source PDFs unchanged in `foodex2_docs/`.

## [2026-04-05] maintenance | Remove discontinued Smart Coding App references

- Deleted the standalone Smart Coding App page after confirming the app is discontinued.
- Re-checked the wiki layer to ensure no remaining `Smart Coding App` references remained.

## [2026-04-05] maintenance | Add repo context and wiki navigation

- Added `PROJECT_CONTEXT.md` to record what the project is building and why.
- Added `README.md` for repo-level orientation.
- Added `index.md` and `log.md` to support wiki navigation and chronological tracking.

## [2026-04-05] ingest | Add annual maintenance layer

- Added a cross-year maintenance timeline page.
- Added dedicated wiki pages for the annual maintenance reports covering 2015, 2016-2018, 2019, 2020, 2021, 2022, 2023 and 2024.
- Updated the index so the annual maintenance PDFs are now represented in the wiki layer instead of being left only in `foodex2_docs/`.

## [2026-04-05] ingest | Add Chemical Monitoring overlay

- Added a small page for the FoodEx2-specific rules embedded in the 2025 and 2026 Chemical Monitoring Reporting Guidance.
- Kept it separate from the core FoodEx2 guidance pages so reporting-workflow constraints do not get mixed with the base FoodEx2 model.

## [2026-04-05] ingest | Add validator rule layer

- Added dedicated wiki pages for structural validation, `BR01-BR31` overview, term-type facet constraints, process-rule conflicts, and domain-specific validation.
- Used the sibling `Foodex2 Code Validator` project as the source for the operational rule engine that had previously lived only in the coding prompt.
- Updated the index so the wiki now represents both EFSA guidance and the validator policy layer.

## [2026-04-05] ingest | Add packaging facet guidance

- Added a dedicated packaging page for `F18 Packaging-format` and `F19 Packaging-material`.
- Captured the distinction between packaging descriptors and `F28` process descriptors, including the fact that a `jar` does not by itself prove `pasteurisation`.
- Used the 2015 FoodEx2 guide and 2026 Chemical Monitoring examples as source material.

## [2026-04-05] service | Add wiki retrieval API

- Added a local FastAPI service under `wiki_api/` so external applications can call this repo for page reads and policy-pack retrieval.
- Kept the retrieval logic owned by the wiki repo instead of pushing wiki selection logic into downstream clients.
- Added tests for health, page listing, page reads, and a packaging-sensitive policy-pack case.

## [2026-04-05] service | Switch policy-pack retrieval to LLM librarian

- Replaced the deterministic page selector inside the API path with an internal Anthropic-powered wiki librarian.
- Kept the API surface stable for clients, but changed `/wiki/policy-pack` so the wiki repo now performs an actual LLM-guided read of the wiki before returning context.
- Added mocked tests for the LLM-owned policy-pack flow and included tool traces in the response metadata.
