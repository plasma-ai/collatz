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

Two lots are filed, both refuted-as-stated, both with survivors named.
Lot 1 (L619): mathematical budget and mod-4 clauses survive the independent
exact attacks; the refutation is the narrow vacuous landing-time evidence row
(`last_odd` defined as the maximum, then searched after — no input can fail
it). Lot 2 (block_compression): Lemma A, the exact infinite-IFS cover,
Lemma C with unions, min-rotation membership, and a corrected finite-net
walling scale (N_occ >= 1200537821090292873155 > 2^70.02) all survive; the
refutation is Lemma D's identification of the finite m=92 family (at most
4^91 points) with the infinite attractor interval plus the false
r_max^91·|I| truncation bound (all-(5,2) counter-witness, c_k92 < 3 <
1995/601), the horn-2 P(n) floor's reversed subset premise (n=4
countermodel), and four evidence engines that accept false-content mutations
with exit 0. Reports and harnesses live under this node's `report/`,
`harness/lot1_l619/` (8 controls), and `harness/lot2_block_compression/`
(8 controls, 6 adjudicated legs).

The next unopened docket item is lot 3, the signed residual-carry first
lemma (`signed_residual_carry`). Lots 4–6 follow in binding order. The
pool-4 report remains unread until the corner re-scope batch.
