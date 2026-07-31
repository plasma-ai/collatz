---
name: state
desc: |
  Present verification state for the six-lot corner pool: the frozen pin,
  isolation invariant, delivered lots, and next docket item.
tags: []
sources: []
created: 2026-07-31T01:34:35Z
updated: 2026-07-31T05:15:50Z
---

# state

The verifier is blind and unsubscribed. Its immutable merge-base against
`main.collatz.g0` is
`af14b43655ed4bcb77f5093f0f2a4a09d7467dcf`; the frozen artifact pin is
`95fc8d11302a29f2171f09b9a0c0d9e8fedb5c4d`. Lot content is read only from
the node-local `git archive` extraction. The sole live read is the parent
branch's committed `math/lemmas.md` for dependency standing.

Five lots are filed, all refuted-as-stated, all with survivors named.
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
with exit 0. Lot 3 (signed_residual_carry): the exact lift, two-branch
dynamics, grammar injectivity with binomial cardinality, block event map,
corner anchor, both supplied facts, and the demand-only sign scope survive;
the refutation is the evidence coverage gates (zeroed prefix/closure
inventories, 14/15 twin representatives, and a doubled printed count all
reach the terminal pass with exit 0; the bad_v2 row checks denominator
parity, not the promised first-even valuation). Lot 4 (demand_set): theorem
(D), identities (1)–(9) including the H_d determinant decision, the finite
110-level certificate with independently re-certified CF digits, and the
sign-scope fence all survive; the refutation is the title/H1 assigning the
three-clause theorem to DE(b) while the body assigns it to DE_sel and drops
CP from DE_b, the dangling `average_failure_and_correction.md` citation
(absent from the whole frozen tree), and ten false-content mutations
accepted with exit 0 by the two advertised evidence engines (four source,
six payload). Reports and harnesses live under this node's `report/` and
`harness/lot1_l619/` (8 controls), `harness/lot2_block_compression/`
(8 controls, 6 adjudicated legs), `harness/lot3_signed_residual_carry/`
(14 controls), `harness/lot4_demand_set/` (12 verifier controls, 7 author
controls, 16-case engine screen).

Lot 5 (the HR pair): the ladder-growth reframing, sharp c_φ,
geometric-gap sufficient condition, norm theorem, sigma* bracket, finite
Perron rows, WR boundary, base witness-period facts, Cond_3 scope, and sign
fence survive. The refutation is exact: a density-5/9 word above 7/13 still
loses HR; at (r,j)=(15,24) a W/G survivor has d=13263 and H_d=1 against the
ten-level prose census; the natural infimum crossover equals sigma*, not a
point strictly above it; and the pure-position “exactly” sentence lacks a
reverse implication. Thirteen false-content engine mutations retain exit 0,
cap exhaustion is silently reported as exact, and canonical main.py invokes
none of the four engines. Its harness has 6 legs, 10 findings, 13 verifier
controls, and 7 author controls.

The next unopened docket item is lot 6, the narrow corner re-scope batch. The
pool-4 report remains unread until that pass.
