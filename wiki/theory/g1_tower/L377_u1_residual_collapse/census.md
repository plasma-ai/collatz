---
name: theory/g1_tower/L377_u1_residual_collapse/census
desc: |
  The GU censuses of L377: the per-O criterion, the survivor tables
  at floors 2^32/2^40/2^71/2^88, the free/depth-taxed split with the
  worked ten-billion-bit example, the climb toll, and what warrant
  each table carries.
tags: []
sources: []
created: 2026-07-23T21:00:00Z
updated: 2026-10-07T19:34:24Z
---

# theory/g1_tower/L377_u1_residual_collapse/census

[[theory/g1_tower/L377_u1_residual_collapse/_index|..]]

***

## 1. The criterion

At floor X_f = 2^F, an odd count O survives THEOREM GU iff
gamma(O) ln2 <= (c - 1) ln(1 + 1/(2^F + 1)) with c = ceil(O L3) —
one exact integer computation per O (the s = 0 forcing hypothesis
ln2 > (O L3 + 1) ln(1 + 1/(2^F + 1)) holds throughout every table
below). Survival is necessity only: a row in a table is a candidate
the instrument cannot kill, not a claimed realizable return.

## 2. The tables

| floor | range | survivors |
|---|---|---|
| 2^32 | O <= 10^6 | 271 |
| 2^40 | O <= 10^7 | 107 (52 of them multiples of q_13 = 190537) |
| 2^71 | O <= 10^12 | 485 (178 free + 307 depth-taxed; min O = 72,057,431,991) |
| 2^88 | O <= 10^12 | 0 |

Every table sits against THEOREM SQ's threshold: SQ alone empties
O <= O*(F) ~ 2^{F/2}/11.4165 (O*(71) = 4,256,284,534), so a
census enumerates the population SQ cannot reach — every 2^71 row
lies above O*(71), as it must.

The zero row at 2^88 is a theorem, not a scan: the
[[theory/g1_tower/L376_no_u1_return_pw/_index|L376]] fence floor
gamma(O) > 1/(57 O) beats the threshold
(c - 1) ln(1 + 1/(2^88 + 1))/ln2 < (O L3 + 1) 2^{-88}/ln2 for every
O <= 1.54e12, so on any positive T-orbit staying >= 2^88 there is
no u = 1 mantissa return with O <= 10^12 — no other hypothesis.
`evidence/main.py` certifies the inequality chain exactly and
recomputes the 2^32 and 2^40 tables by exhaustive per-O scan.

## 3. The free/depth-taxed split

For a survivor O, E_min := the least even count the GU display
permits and E_nat := c - O the zero-net-descent even count. A row is
FREE if E_min <= E_nat (realizable without forced anchor depth);
otherwise any realization forces start depth d_A > tax :=
E_min - E_nat via the ledger, i.e. a start anchor
x_0 >= 2^{1 + tax} congruent to -1 mod 2^{tax + 1}. At the 2^71
floor the 485 rows split 178 free + 307 depth-taxed. Worked
depth-taxed example (re-verified exactly by the evidence):
O = 85,231,069,331, gamma = 3.716e-11, E_nat = 49,856,979,455,
E_min = 60,817,329,056 — tax = 10,960,349,601 bits, so any
realization starts at a ~10-billion-bit anchor. Depth-taxed rows die
against any orbit-value ceiling 2^{71 + tax}; whether such deep
anchors are reachable at all is the
[[research/g1_tower/u1_residual_collapse_l377/doors/s2_depth_taxed/_index|s2 door]].
There is no separate unbounded "deep face" below any O-cutoff:
LEMMA TOWER bounds Dd <= O - 1, folding the former deep class into
this finite per-row form.

## 4. The climb toll

Every free row carries the exact quantized dwell obligation: the
even-step points must realize SUM ln(1 + 1/y_i) = ln2 gamma(O)
exactly, with E in [E_min, E_nat + Dd_max], and the segment maximum
is forced up to >= E/Lambda - 2 — 2^71.01 to 2^79.14 across the
2^71 table. Killing a free row means dwell rigidity at one exact
target — the
[[research/g1_tower/u1_residual_collapse_l377/doors/s1_free_resonances/_index|s1 door]].
Survivors get generic at the O ~ 2^{F/2} scale (equidistribution
heuristic; the certified SQ kill reaches 2^{F/2}/11.4165); beyond
the census cutoff only the measure envelopes speak — the
[[research/g1_tower/u1_residual_collapse_l377/doors/s3_giant_o/_index|s3 door]].

## 5. Warrant

The 271-row and 107-row tables are re-derived by exhaustive scan in
`evidence/main.py`, and the 2^88 zero row is re-proved as a
certified inequality. The 485-row table at 2^71 was
triple-implemented in the earlier record from independent lattice
bases (plus fourth and fifth reproductions in its verification
passes, row-for-row); the evidence re-verifies two of its rows
exactly (the recorded minimal survivor passes the survivor
condition, and the worked example above), and the full table,
minimality included, is carried as history with that spot warrant.
The congruence in sec 3 reads mod 2^{tax + 1} (corrected 2026-10-07
from mod 2^{tax + 2}): the ledger forces d_A >= tax + d_B >= tax + 1
and no more.
Equidistribution-style count predictions (e.g. 485 vs
an expected 484.2) are heuristics and are not claims.
