# Page split (#103)

Three pages were split into nine. 59 statements moved unchanged. Compare `baseline.md` (before) with `after-split.md` (after).

| Page | Before | After |
|---|---|---|
| `process-facets.md` | 4.7k tokens | 2.4k |
| `base-term-selection.md` | 4.6k | 2.9k |
| `facet-coding-rules.md` | 4.5k | 3.0k |

| New page | Tokens | Statements | From |
|---|---|---|---|
| `processing-status.md` | 2.0k | 23 | base-term-selection, process-facets |
| `process-descriptor-reference.md` | 1.4k | 9 | process-facets |
| `missing-terms-and-generic-fallback.md` | 0.9k | 9 | base-term-selection |
| `production-method-facets.md` | 0.7k | 7 | facet-coding-rules |
| `light-and-diet-products.md` | 0.6k | 7 | facet-coding-rules |
| `animal-sampling-facets.md` | 0.4k | 4 | facet-coding-rules |

Tokens are estimated at 4 characters each.

## Checks

- The rule register was exported before and after: 752 entries, the same identifiers, evidence, scope, kind and status.
- 27 statements changed wording, all in a link or cross-reference: 9 that named a section which is now another page, 17 links on other pages, and the `derived_from` of policy item `R-F26-001`.
- `python -m wiki_api.doctor --strict-warnings` reports no errors or warnings. The test suite passes.

## Not measured

- The context-pack figure in `after-split.md` (8.9k tokens, from 11.3k) is a best case. The selection gold cases do not label the new pages, so it assumes no case needs them. A selection eval run and a review of the gold labels are needed for a real figure.
- The selector catalogue grew by six entries, about 0.5k tokens per request.
- `policy-contract.md` and `business-rules.md` were not split. Each covers one topic.
