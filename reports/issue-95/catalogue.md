# Processing status evidence for issue 95

Checked 26 December 2026 against the installed MTX 17.2 (published minor, effective 14 July 2026). The local service reported 31,705 terms. Scope notes and hierarchy flags were read from the matching catalogue database. All the following base terms are reportable in both Exposure and Reporting. Selected implicit facets are shown where they decide the construction.

| Food or group | Base | Class | Relevant evidence |
| --- | --- | --- | --- |
| Carrots | A00QH | r | No implicit F28 |
| Sage | A00YH | r | Scope identifies an aromatic fresh herb |
| Sage, dry | A017L | d | F27.A00YH and F28.A07KG |
| Turmeric roots | A01AC | r | Root or rhizome used as a spice, no implicit F28 |
| Tea leaves, dry or fermented | A04KK | d | Camellia sinensis, F27.A16GV and F28.A07KG |
| Juice, carrot | A03CK | d | F27.A00QH and F28.A07LN describe source and juicing |
| Meat balls | A03XG | c | F04.A0EYH, no heat history |
| Cherimoyas, common banana, pumpkins, tomatoes | A01LJ, A01LC, A00KH, A0DMX | r | None has implicit F28 |

The F28 process hierarchy distinguishes A07HS (no heat applied) from A0C0S (unprocessed under the applicable domain definition, potentially including treatments that leave the relevant characteristics unchanged). A07KQ records freezing and A07LA records grinding, milling or crushing. F10.A166Y belongs to the qualitative hierarchy and describes freshness with a storage-time condition. Revision 2 p. 43 specifies F28.A0C0S for atypically fresh spices.

## What validation establishes

On the sibling FoodEx2 Code Validator at `d363f6b`, the default ICT context accepted all 21 checks in each hierarchy. The checks comprised the 11 distinct proposed codes in [the coding cases](../../evals/processing-status/cases.json), the four original bases above, and six contrasts. The three contrasts `A00QH#F28.A07HS`, `A00YH#F28.A0C0S` and `A01AC#F10.A166Y` passed without material warnings despite missing the intended semantic decision.

Drying A00YH or A0D9D raised BR19. Drying A01AC raised local extension BR19+. These were LOW warnings in the local default mode. Stock ICT declares BR19 an error. The local override accommodates the dry camomile example in ChemMon 2026 p. 53. Strict parity changes the severity and disables the extension. Compare warnings separately from semantic correctness. Check CHEMON19 with the reporting context, which the bare-code validator does not receive.

The standard-state omission is a wiki interpretation. A raw classification alone does not establish an implicit process descriptor. None of these checks approves a proposed gold label.
