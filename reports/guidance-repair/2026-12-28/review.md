# FoodEx2 guidance review · 28 December 2026

This review applies the coding findings from the local source audit of `39ee417`. It covers 21 files, including 17 PDFs screened across 730 physical pages, plus the operational, validation, maintenance, selection and runtime material. See the [intake decision](../../source-intake/2026-12-28-provenance.md), [register guide](../../../docs/rule-register.md) and [previous review](../2026-10-09/review.md). The detailed original audit and local evidence remain in the separate source-audit checkout.

## What changed

| Finding | Treatment in the proposed Markdown | Where to check |
|---|---|---|
| Term type, detail and reportability | Distinguish natural sources and broad groups from non-specific and hierarchy detail. Check the target hierarchy independently. Explain the current local BR10 disagreement. | `OV-008`, `TYPE-004`, `BR-018`, `VAL-007` |
| Incorrect positive examples and repairs | Replaced the horse, obsolete pizza base, legal classes used as physical states and invalid sample-part repair. Checked positive and negative controls and preserved historic examples as such. | Code string, structural validation, term-type and business-rule pages. See [validation checks](../../../tests/test_validation_audit.py). |
| Reporting versus individual code | Distinguish text for F26 Other, sample and analysed-matrix fields, consistency within a sampling event, and domain-specific severity. Include QACs and the distinction between warnings and forecasts. | `BASE-032`, `CM-014`, `DOM-002`, `VM-009`, `OCC-016`, `OCC-022` to `OCC-024` |
| Annual changes | Connected the cumulative changes to working pages, including dry soya, air-frying, feed organism names, controlled housing and age restrictions. Keep historical guidance about deprecated terms separate. | `BASE-019`, `MA2024-006`, `PROC-023`, `MA2022-006`, `FAC-015`, `MA2020-005` |
| Mixed foods | Check product scope first. Separate negligible additions from a significant minority of a different nature. Meat priority cannot establish that meat predominates in an infant meal. | `BASE-012`, `BASE-030`, `BASE-031` |
| Processed VMPR products | Preserve the Plan 3 examples and explain when explicit F01 is possible. Dried egg can take F01 and F33. Avoid inventing F27 for whey or adding F01 to composites. Keep the source tension visible. | `VM-004` to `VM-006`, `VM-022` to `VM-032` |
| Interpretation and scope | Distinguish normal raw status and milk heat status, the supplied turmeric reply and extrapolation, scallop lookup conditions and packaging layers. Retain all 60 workbook rows. | `BASE-014`, `PROC-007`, `PROC-021`, `SCA-005`, `SCA-011`, `PKG-004` |

## What remains unsettled

The register contains **eight conflict entries**. Some concern the same underlying problem. They are searchable with `--kind conflict`.

- `AN-031` and `IMP-010` cover the exceptional F01 fallback and its interaction with the local derivative check.
- `BR-018` records the validator's BR10 behaviour. The external checker is unchanged.
- `BR-031` preserves the dry camomile example and the BR19 discrepancy.
- `DOM-007` records the different scopes of N371A and CHEMON63.
- `MA2024-001` records two published totals for 2024 additions. The supplementary change file is absent.
- `VM-017` flags the repeated goat label code and the distinction in the checked catalogue.
- `VM-023` preserves the tension between the general processed-product instruction and Plan 3 examples.

Three forecasts require a new check against the 2027 collection. They concern CHEMON86, CHEMON90_a and CHEMON103. Existing warnings retain their current force. The source monitor can report an amendment and the linked pages. It cannot settle an ambiguity automatically.

## Evidence and limits

All 21 accepted source digests match the original audit inventory. The 19 prior resolved findings retain all 20 recorded resolution excerpts in the current pages. The saved audit preserves those original records. Conflict entries and pending forecasts are tracked separately in Markdown. A clean doctor run indicates structural consistency and a current saved review. It does not imply that these disagreements have disappeared.

The 752 register entries include policy, examples and grouped tables. They are not a count of distinct EFSA obligations. The review concerns classification and reporting consequences. It does not reproduce the controlled terminology, reconstruct missing historical releases, certify every OCR cell or cover absent supplementary files. The deterministic delivery and evidence tests do not measure changes in agent coding accuracy.
