# Prose pilot: implicit-vs-explicit-facets.md

30 December 2026 · issue #110

`implicit-vs-explicit-facets.md` was rewritten from tagged bullets into connected prose. This was a change of form, not a semantic review of the sources.

## Checked
- Every code, business-rule and policy identifier on the old page is on the new page (31 of 31).
- Every wikilink (10 of 10) and every source citation (12 of 12) is kept.
- Two citations were added from the removed tags, where the old text had none: the table (EFSA guidance p19-20, p49-50, p54-56) and the broad-derivative paragraph (EFSA guidance p48, p55; local validator notes).
- One link was corrected: the 2020 `F26` condition is on `missing-terms-and-generic-fallback.md` since the page split, not on `base-term-selection.md`.

## Changed elsewhere
- `anses-codification-guidance.md` and `facet-coding-rules.md`: one tag each lost its `depends=` reference to a removed identifier. No visible text changed.

## Consequences
- The 14 statements of this page are no longer in the rule register (752 to 738). The `F01` fallback conflict is still stated on the page but is no longer counted as a registered conflict (7 to 6).
- The page's model-facing text is 6.5k characters, against 5.5k before plus about 0.8k of rendered labels.

## Not done
- No model run compares coding results on the old and new page.
