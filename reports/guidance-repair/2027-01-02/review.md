# Where #101 made FoodEx2 guidance stricter

## What changed for yoghurt

The [decision behind #94](../../../log.md#2026-12-25-decision--missing-details-code-the-normal-option-for-the-market-93) asked the coder to use an overwhelmingly normal market default and disclose the assumption. In #101 I added a separate reason to avoid that choice whenever the market was unknown. The content test then protected my addition. It could steer a coder away from cow's milk for ordinary yoghurt solely because the description omitted the country.

The [repaired page](../../../raw/efsa-guidance/missing-terms-and-generic-fallback.md#unknown-detail-and-market-assumptions) restores the two decision sentences from #94. The coder still needs a sound basis for the default. A description specifying goat's milk settles the question. If the species is genuinely unresolved and a generic term is needed for that reason, use `F26.A07XD`. EFSA revision 2, pp. 25 and 57, informs this interpretation. The extension to ordinary products is the wiki's judgement.

## Five further corrections

The five corrections below preserve the distinction between source guidance and local interpretation. For “goose or duck”, the page presents the ANSES convention and explains the risk of implying a mixture. It no longer requires a collection to opt in. The validator and catalogue are unchanged.

| Passage | Change in #101 | Source check and recommendation |
|---|---|---|
| [Grain samples tested for mycotoxins](../../../raw/efsa-guidance/contaminants-foodex2.md#high-impact-rules) | Added a statement that detailed grain classification is mandatory. | ChemMon 2026, Table 8, p. 94 marks the coded matrix field E.02 mandatory. Its comment calls detailed grain coding important. Require E.02 and choose the most specific grain term the evidence supports. I found no separate rejection rule for insufficient depth in that row. |
| [Packaging material, F19](../../../raw/efsa-guidance/packaging-facets.md#f18-vs-f19) | Added the one-descriptor wording from the MTX attribute without the exception. | EFSA revision 2, Table 20, p. 36 lists F19 as repeatable. MTX 17.2's F19 attribute says one, while root term `A0B98` allows exceptions for distinct parts of a primary container, such as a metal can with plastic ends. Keep the combined descriptor for laminated layers and explain the separate-parts exception. |
| [Goose or duck confit](../../../raw/efsa-guidance/anses-codification-guidance.md#special-cases-and-checks) | Added a condition that the collection must adopt the ANSES convention before the coder uses both alternatives. Otherwise preserve the alternatives in text. | ANSES, December 2025, p. 58 gives both `F27` values directly. EFSA revision 2, p. 36 explains why multiple values could suggest a mixture. Keep the warning. Whether to require explicit adoption is a local policy choice. |
| [Derivative origin](../../../RUNTIME_RULES.md#always-on-rules) | Dropped “normally” from the short F27 guidance and added the single-F27 condition for F01. | The local validator already had the condition. EFSA revision 2, p. 49 describes a rare F01 fallback for dried kangaroo meat. Qualify the short version and point to the [existing explanation of the conflict](../../../raw/efsa-guidance/implicit-vs-explicit-facets.md#when-to-add-an-explicit-facet). Keep the validator check. |
| [Phthalates](../../../raw/efsa-guidance/domain-specific-validation.md#contaminants) | Changed “should be present” to a direct instruction. The recommendation label in #101 disappeared in the later prose conversion. | ChemMon 2026, pp. 45–46 calls F19 crucial for packed food and recommends F10.A18PX for unpacked food. CHEMON14 concerns bisphenols, pp. 98 and 117. Repeat the distinction already made on the [packaging page](../../../raw/efsa-guidance/packaging-facets.md#substances-where-packaging-matters). |

## Scope and limits

I compared the 36 guidance, maintenance, policy, runtime and index files touched by #101 (`39ee417` to `663cca9`) and traced changes through the page splits, prose revisions and policy retirement up to `edf2a51`. I checked candidate restrictions against the relevant passages in [the local sources](../../../foodex2_docs/) and MTX 17.2 where applicable. This review concerns changes in meaning. It does not measure how often a model follows a passage.

I found support for keeping the narrower advice on processed VMPR origin facets, mixed infant meals, pesticide production methods and bitter chocolate. The powder condition already existed before #101. I found no second general prohibition on market assumptions.

The [first guiding principle](../../../index.md#guiding-principles) used to caution against local commercial assumptions. That wording dated to April 2026 (`e3129c9`) and was unchanged by #101. The revised index gives priority to stated facts, distinguishes marketing language from composition and explains when to use and disclose a market default.
