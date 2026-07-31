# Lot B live-ledger dependency check

Verdict-time source was read-only parent committed bytes:
`git show main.collatz:math/lemmas.md`. The captured bytes have SHA-256
`44d5b9cda1b636e42ec37f5a7e54358227f6382d6d32910d787c91749e43bb92`.
The row query was path-scoped to that captured ledger and printed L260, L261,
L337, L527, L528, L529, L568, and L601.

## Classification of every cited/foundation row

- **L260 and L261:** proved, Tier 2, with the shortcut-map/parity-word
  convention and periodic-schedule formulas. They satisfy the commission's map
  foundations and carry no stale mark. The pinned lead re-derives its formulas;
  it does not rely on an unverified strengthening of these rows.
- **L527, L528, L529:** open kill shells with no tier. L527 is the lead's
  identification target; L528/L529 are commission foundations only. None is
  consumed as a proved premise, so their open status is not an item-(e)
  failure.
- **L601:** proved, Tier 0. The pinned page explicitly limits its use to the
  names/definitions `nu(w)`, `DIV*`, and `TIF*`, and directly proves the only
  digit fact it needs (finite 2-adic support iff nonnegative integer). No step
  invokes L601's Tier-0 equivalence theorem `L527 <=> TIF*`. Under the verify
  charter's definitional-material rule, this is not a load-bearing Tier-0
  premise. Any later reading that imports the equivalence theorem would fail
  item (e), but the frozen proof does not do so.
- **L568:** proved, Tier 0. It is cited as the structured-weld target/currency;
  the pinned page expressly denies that an unconditional L568 weld follows.
  No L568 theorem supports parts (1)--(3).
- **L337:** proved, Tier 0. It occurs only in the creature/kill-test inventory
  as a named carrier; no L337 assertion is used in the proof.

There is no batch-internal premise and no citation cycle. Thus item (e) passes
under the page's stated definitional reading, even though the package is
independently refuted by its owner-grade consequence sentence.

## Cross-lot

Not applicable by commission: Lot A and Lot B are independent, and the Lot B
page cites no Lot A result. No cross-lot verification ordering is needed.
