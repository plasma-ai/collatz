---
name: state
desc: |
  Present verification state for the six-lot corner pool: the frozen pin,
  isolation invariant, delivered lot, and next docket item.
tags: []
sources: []
created: 2026-07-31T01:34:35Z
updated: 2026-07-31T01:34:35Z
---

# state

The verifier is blind and unsubscribed. Its immutable merge-base against
`main.collatz.g0` is
`af14b43655ed4bcb77f5093f0f2a4a09d7467dcf`; the frozen artifact pin is
`95fc8d11302a29f2171f09b9a0c0d9e8fedb5c4d`. Lot content is read only from
the node-local `git archive` extraction. The sole live read is the parent
branch's committed `math/lemmas.md` for dependency standing.

L619's mathematical budget and mod-4 clauses survive the independent exact
attacks, but the pinned artifact is refuted-as-stated on a narrow evidence
surface: the advertised landing-time row defines `last_odd` as a maximum and
then searches for an odd after that maximum, so no binary-word input can make
the row fail. The report and runnable witness live under this node's `report/`
and `harness/lot1_l619/`.

The next unopened docket item is the cover-pricing walling brick,
`block_compression`. The pool-4 report remains unread until the corner re-scope
batch.
