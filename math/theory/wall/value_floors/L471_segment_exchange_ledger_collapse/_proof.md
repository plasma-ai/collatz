---
name: theory/wall/value_floors/L471_segment_exchange_ledger_collapse/_proof
title: L471 -- proof
desc: |
  Proof of L471 (segment exchange + ledger collapse): the
  locality lemma from the k >= 3 cutoff, the seam lemma from
  three committed clauses, the exchange theorem by seam-wise
  evaluation, the order-reader kill at the pinned multisets, the
  ledger collapse with its exact forced inventory and both-ways
  unforced exhibits, and the reduction of the reader lane to an
  integral upper wall on R_J.
tags: []
sources: []
created: 2026-07-23T23:55:00Z
updated: 2026-07-23T23:55:00Z
---

# L471 -- proof

***

Setting as on
[[theory/wall/value_floors/L310_blindness_boundary/_index|L310]]; c =
log2(124/41) exactly, as integer pairs. The committed clause
inventory of the flat-return cap-2 regime, cited throughout as on
[[theory/wall/value_floors/L312_mean_lag_floor/_index|L312]]: the head
of every segment is a coast, the offset after each coast is even,
odd-runs are <= 2, a run of length L entering at offset k from
its coast obeys 3L <= 2k, pd-free gaps are <= 3, and
coast-to-first-pd distances are <= 4 (L293, L294, L295, L296).

## Gate: classification before evaluation

Order functionals of the anchor stream have unbounded horizon
(the stage-J value of P1, P2, or P3 changes under events
arbitrarily deep in the stream), no per-point factorization, and
no bounded window. Class A under L310's boundary; the windowed
and column kills do not apply; evaluation proceeds.

## Lemma XL1: cap-2 locality, value-exact

On any parity word with all 1-runs <= 2 (equivalently all depths
<= 2), for every offset t with three letters of lookahead,
D3(t) = max(3 v_t, 3 v_{t+1} - 2, 3 v_{t+2} - 4), and D3(t) = 0
iff (v_t, v_{t+1}, v_{t+2}) is (0,0,0) or (0,0,1).

*Proof.* D3(t) = sup_k (3 v_{t+k} - 2k). Under the cap every
k >= 3 term obeys 3 v_{t+k} - 2k <= 6 - 2k <= 0 <= 3 v_t, so the
sup restricts to k <= 2, which is the displayed 3-window form.
The zero criterion reads it off: 3 v_t = 0 forces v_t = 0,
3 v_{t+1} - 2 <= 0 forces v_{t+1} = 0, and 3 v_{t+2} - 4 <= 0
forces v_{t+2} <= 1. QED

The run cap is load-bearing, not cosmetic: on the uncapped word
0000 11111 000 the k = 4 term contributes 3 x 5 - 8 = 7 at
offset 0 while the 3-window form reads 0 -- an undershoot of
exactly 7. Machine leg A checks both the value identity and the
coast criterion exhaustively over all 1705 capped length-12 words
at all 17050 full-lookahead offsets, plus the contrast.

## Lemma XL2: the seam lemma

Every committed cap-2 segment word opens (v_0, v_1, v_2) =
(0, 0, <= 1), and therefore the committed clause system evaluates
nothing across the seams of a block concatenation.

*Proof.* The head of a segment is a coast, hence even: v_0 = 0.
The offset after a coast is even: v_1 = 0. A run entering at
offset k = 2 obeys 3L <= 4, i.e. L <= 1: v_2 <= 1. So at every
seam of a concatenation of admissible blocks, the two letters
following the seam are (0, 0) regardless of which block follows
(and the third letter is <= 1). By XL1 every D3 value inside a
block is determined by at most three letters of lookahead, and
the lookahead of the block's final offsets is exactly the
universal (0, 0) seam signature; hence every position's D3 value
-- and with it every committed clause evaluation, the coast set,
and the pd set -- is determined by the position's own block plus
that signature. QED

## The block alphabet

The instantiated alphabet is the ramp-tight rung ladder plus the
chain step. The rung word R(k) = 0 0 1 0 (1 1 0)^k 1 1 carries
(O, N) = (2k + 3, 3k + 6), which is ramp-tight: 3O = 2N - 3
exactly (machine leg B builds k = 1..40). S = R(7) is the unique
ramp-tight (17, 27) corridor-minimum word (L298); T = R(8) is the
(19, 30) rung; C is the single even letter. Funded boundary on
the ladder: O = 15 is dead (124^15 < 41^15 2^24) while O = 17 and
O = 19 are alive (124^17 > 41^17 2^27, 124^19 > 41^19 2^30) --
the corridor floor re-read on the ladder. Per-block reader
contributions, as pairs a + b c: an inter-chain block of lag l
contributes (2c - 3) l - 3c = (-3l, 2l - 3), so S carries
(-81, 51), T carries (-90, 57), and a chain carries (-3, 0).

## Theorem X1: segment exchange

Fix a finite multiset of admissible cap-2 segment-block words.
Every ordering of the multiset, concatenated, is a legal
certificate stream; its realized coast set is exactly the block
seams; its realized lag sequence is exactly the block-length
sequence of the chosen order. Consequently legality, the realized
lag multiset, and R_J are order-invariants of the multiset.

*Proof.* By XL2, each block's clause evaluations are computed
against the universal seam signature, independently of the
neighboring blocks. Each block is a committed segment word, so it
passes its own clauses in isolation with its head as its only
coast; under concatenation those evaluations are unchanged, so
the stream passes every committed clause, and its coasts are
exactly the seams (block heads), in every order. The lag sequence
between consecutive seams is the block-length sequence by
construction. Legality and the realized lag multiset therefore
depend only on the multiset; and R_J is a function of the lag
multiset (L312's ledger sums per-lag terms), hence also an
order-invariant. QED

Machine legs C-E instantiate the theorem exhaustively: all 1092
block sequences over {S, T, C} of lengths 1..6 pass every
committed clause with coast set == seams and the route identity
(realized lag list vs multiset formula) on each; two negative
controls -- a 01-head block (violating the offset-1 clause) and a
run-3 block (violating the run cap) -- are REJECTED inside
otherwise-legal streams, so the checker has teeth; and the scale
battery runs (n_S, n_T, n_C) = (119, 0, 17), (102, 0, 17),
(60, 30, 10) in three orderings each (chains-first, chains-last,
evenly spread; pairwise-distinct words), all nine streams legal
with reader signs (+, -, +) by the pair route AND by direct
big-integer compares (124^6069 > 41^6069 2^9690, 124^5202 <
41^5202 2^8313, 124^4770 > 41^4770 2^7590).

## The verdict on order readers: dead

At the rationing-boundary multiset (n_S, n_C) = (119, 17), the
three orderings realize P1 = (0, 119, 7), P2 = (119, 119, 7),
P3 = (0, 1, 17) -- each registered order instance takes multiple
values across fully-legal streams sharing the ONE reader pair
(-9690, 6069). A committed-forced functional takes its mandated
value on every legal divergence-compatible stream; none of P1,
P2, P3 does, so no committed wall forces any of them. The
heterogeneous multiset (60, 30, 10) repeats the exhibit with
distinct lag values (27 vs 30) in play, extending the kill to
order patterns among distinct lags. Certificate-level separation
is impossible for order data; this cannot work, because the wall
system provably cannot read order. QED

## Corollary LC: the ledger collapse

Within class A at the cap-2 corridor floor, every functional of
the anchor-gap stream whose value or growth is forced by the
committed wall system factors through the lag multiset, and the
multiset's forced inventory is exactly the anchor count and R_J.

*Proof.* Every cap-2 certificate stream IS its segment-block
sequence: segments are coast-to-coast by definition, and XL2's
opening signature is committed-forced on every segment word. A
forced functional takes one value on all legal streams with a
given multiset (X1), hence factors through the multiset. The
inventory: the anchor count tending to infinity is the cofinal
coast hypothesis itself, and it is dead as a reader --
[[theory/wall/value_floors/L311_cone_nesting_death/_index|L311]]'s
no-wall lemma exhibits the convergent-side family 2^j realizing
arbitrary anchor counts. R_J's forced growth is L312's Theorem
ML. Nothing else in the multiset is forced, by the both-ways
exhibits: the chain count is free from n_C = 0 up to the exact
affordability maximum -- at n_S = 119 the pair
(-9639 - 3 n_C, 6069) stays positive through n_C = 17 and flips
at n_C = 18 (big-integer scan), so the 1-per-7 rationing quantum
of L312(iii) IS the affordability maximum at the corridor
minimum; individual lag values are free above the corridor floor
(the O = 17 and O = 19 rungs both funded, per-rung profit
T - S = (-9, 6) positive iff 2c > 3 iff 15376 > 13448, while
O = 15 is dead); and legality never reads the ledger sign (the
(102, 0, 17) streams are fully legal with R negative). QED

The convergent-side in-model anchor (machine leg H): the
pure-chain stream of 40 C-blocks is legal, every position a
coast, all lags 1, reader pair (-120, 0) negative -- the ledger
correctly prices pure coasting as convergent-compatible.

## The reduction

For a divergent T-orbit in the pure flat-return regime at cap 2 (cofinal coasts,
eventual depth cap, past the exception horizons), the committed system forces
exactly: cofinal anchors (hypothesis), R_J >= 3
log2(x_{s_J}/x_{s_0}) -> +infinity with the mean-lag floor tau (L312), and
nothing about the order or the residual multiset freedom (X1 + LC). Therefore
any kill of this regime through anchor-stream readers must produce an integral
UPPER wall on a multiset functional, and by LC's inventory the binding one is
R_J: force limsup inter-chain mean lag < tau on integral orbits. That is a
segment-pricing question -- corridor terrain -- recorded on L312's
[[research/wall/value_floors/mean_lag_floor_l312/doors/integral_upper_wall/_index|integral_upper_wall]]
door. The hunt space above the ledger is closed.

## What is not claimed

No kill: X1 and LC close the reader-shape question and bound no integral orbit.
Every stream above is an engineered word-level object; the (102, 0, 17) exhibit
in particular shows legality is strictly weaker than divergence-compatibility.
The alphabet-general step rides exactly on XL2's committed-clause derivation, no
wider. Deeper caps are not priced: the cap-3 analog of X1 + LC would need the
cap-3 clause inventory beyond the ramp, and no such round exists (see the
[[research/wall/value_floors/segment_exchange_ledger_collapse_l471/doors/deeper_cap_exchange/_index|deeper_cap_exchange]]
door).
