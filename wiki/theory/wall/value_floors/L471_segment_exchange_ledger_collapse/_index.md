---
name: theory/wall/value_floors/L471_segment_exchange_ledger_collapse
desc: |
  L471 (segment exchange + ledger collapse): the committed cap-2
  wall system is CLOSED UNDER SEGMENT EXCHANGE -- every
  reordering of a legal segment-block multiset stays legal with
  coast set == seams (Theorem X1), so order readers die: P1/P2/P3
  realize multiple values across legal streams at one pair.
  Corollary LC: committed-forced anchor-stream functionals factor
  through the lag multiset, whose forced inventory is the anchor
  count plus R_J; the reader hunt closes above the ledger. Proved;
  map: T.
tags: []
sources: []
id: L471
statement: |
  Setting as on
  [[theory/wall/value_floors/L310_blindness_boundary/_index|L310]] (the
  shortcut map T, depth v(x) = v_2(x+1), coasts = indices with
  D3 = 0, segments = coast-to-coast windows); c = log2(124/41),
  carried exactly as integer pairs a + b c with signs decided by
  one big-integer compare; R_J is the mean-lag reader of
  [[theory/wall/value_floors/L312_mean_lag_floor/_index|L312]].
  CANDIDATE: interleaving-order readers -- functionals of the
  anchor-gap stream reading the ORDER of the lag sequence beyond
  its multiset; named instances P1 = first-chain position, P2 =
  maximum consecutive inter-chain run, P3 = descent count of the
  lag sequence (class A order atoms under L310's gate). The
  verdict is a closure theorem and a kill.
  (i) LEMMA XL1 (cap-2 locality, value-exact): on any parity word
  with all 1-runs <= 2, the suffix functional D3 equals the
  3-window form D3(t) = max(3 v_t, 3 v_{t+1} - 2, 3 v_{t+2} - 4),
  and D3(t) = 0 iff (v_t, v_{t+1}, v_{t+2}) is (0,0,0) or
  (0,0,1). The run cap is load-bearing: on the uncapped word
  0000 11111 000 the 3-window form undershoots the true D3 by
  exactly 7.
  (ii) LEMMA XL2 (the seam lemma): every committed cap-2 segment
  word opens (v_0, v_1, v_2) = (0, 0, <= 1) -- the head is a
  coast, the offset after a coast is even, and a run entering at
  offset 2 obeys 3L <= 4, all committed clauses -- so at every
  seam of a block concatenation the two letters after the seam
  are (0, 0) regardless of which admissible block follows, and by
  XL1 every committed clause evaluation is determined by its own
  block plus that universal seam signature: the committed clause
  system reads NOTHING across seams.
  (iii) THEOREM X1 (SEGMENT EXCHANGE): for any finite multiset of
  admissible cap-2 segment-block words, EVERY ordering of the
  multiset concatenates to a legal certificate stream -- it
  passes every committed flat-return cap-2 wall clause -- with
  realized coast set exactly the block seams and realized lag
  sequence exactly the block-length sequence of the chosen order.
  Hence legality, the lag MULTISET, and R_J are order-invariants
  of the multiset: the committed cap-2 wall system is CLOSED
  UNDER SEGMENT EXCHANGE. Instantiated alphabet: S = the
  ramp-tight (17, 27) corridor-minimum word (L298), T = the
  (19, 30) rung, C = the chain step; the alphabet-general step
  rides exactly on XL2's committed-forced opening.
  (iv) VERDICT (order readers dead at certificate level): at the
  multiset (n_S, n_C) = (119, 17), P1 realizes (0, 119, 7), P2
  realizes (119, 119, 7), P3 realizes (0, 1, 17) across three
  fully-legal streams sharing the ONE reader pair (-9690, 6069):
  no committed wall forces any order functional (a forced
  functional takes its mandated value on every legal stream). The
  heterogeneous multiset (60, 30, 10) extends the kill to order
  patterns among distinct lag values.
  (v) COROLLARY LC (THE LEDGER COLLAPSE): within class A at the
  cap-2 corridor floor, every functional of the anchor-gap stream
  whose value or growth is FORCED by the committed wall system
  factors through the lag multiset, and the multiset's forced
  inventory is exactly (1) the anchor count -> infinity -- the
  case hypothesis itself, dead as a reader
  ([[theory/wall/value_floors/L311_cone_nesting_death/_index|L311]]) --
  and (2) R_J -> +infinity with the mean-lag floor tau (L312).
  Everything else is exhibited unforced both ways: order (X1);
  the chain count -- n_C = 0 legal AND the affordability maximum
  n_C = 17 at n_S = 119 legal, with n_C = 18 flipping the reader
  sign, so the 1-per-7 rationing quantum IS the affordability
  maximum at the corridor minimum; individual lag values above
  the corridor floor -- the O = 15 rung dead by 124^15 < 41^15
  2^24, the O = 17 and O = 19 rungs alive; and legality itself
  never reads the ledger sign -- the (102, 0, 17) multiset is
  fully legal with R negative.
  (vi) THE REDUCTION: any kill of the flat-return residual
  through anchor-stream readers at the cap-2 floor must be an
  integral UPPER wall on R_J -- force limsup inter-chain mean lag
  < tau integrally -- a segment-pricing question, recorded on
  L312's
  [[research/wall/value_floors/mean_lag_floor_l312/doors/integral_upper_wall/_index|integral_upper_wall]]
  door. The hunt space above the ledger is CLOSED.
  (vii) NOT a kill (loud): X1 and LC close the reader-SHAPE
  question and bound no integral orbit; every stream is an
  engineered word-level object with no integral realization
  claimed; deeper caps are not priced.
status: proved
tier: 0
depends_on: [L293, L294, L295, L296, L310, L311, L312]
created: 2026-07-23T23:55:00Z
updated: 2026-10-07T22:42:59Z
---

# theory/wall/value_floors/L471_segment_exchange_ledger_collapse

[[theory/wall/value_floors/_index|..]]

[[theory/wall/value_floors/L471_segment_exchange_ledger_collapse/_proof|_proof]]: Proof of L471 (segment exchange + ledger collapse): the
locality lemma from the k >= 3 cutoff, the seam lemma from
three committed clauses, the exchange theorem by seam-wise
evaluation, the order-reader kill at the pinned multisets, the
ledger collapse with its exact forced inventory and both-ways
unforced exhibits, and the reduction of the reader lane to an
integral upper wall on R_J.

[[theory/wall/value_floors/L471_segment_exchange_ledger_collapse/evidence/_index|evidence/]]: Machine evidence for L471: the locality identity exhaustive
over all 1705 capped length-12 words at 17050 offsets with the
run-cap necessity contrast, the rung-ladder alphabet with its
funded boundary and block pairs, the 1092-sequence exchange
census with negative controls, the 9-stream scale battery with
both-route signs, non-degeneracy, the order-reader kill
tuples, ledger-collapse mechanics with the affordability
maximum, and the pure-chain anchor. Quick ~1 s, full ~2 s;
exit 0 = green.

***

**Significance.** The closure row of the reader hunt: where
[[theory/wall/value_floors/L310_blindness_boundary/_index|L310]] located
the residual hunt space at the lag sequence,
[[theory/wall/value_floors/L311_cone_nesting_death/_index|L311]] killed
its counting sector, and
[[theory/wall/value_floors/L312_mean_lag_floor/_index|L312]] split its
value sector, this page closes what remains -- the ORDER of the
lag sequence -- and then collapses the whole hunt. The seam lemma
is the load-bearing step: the committed clauses themselves force
every segment word to open with one universal signature, so the
clause system cannot tell block orders apart, and forcedness
becomes an order-invariant. The ledger collapse that follows is
the sharpened blindness statement: the committed wall system
forces exactly two things of an anchor stream -- the anchor count
(the hypothesis) and R_J's growth (the floor) -- and provably
nothing else. The reduction is the page's payoff: a reader-lane
kill at the cap-2 floor is EQUIVALENT to an integral upper wall
on the surviving mean-lag reader, a corridor-lane question.

**Conventions.** As on
[[theory/wall/value_floors/L310_blindness_boundary/_index|L310]];
segments and lags read the coast-anchor stream, and everything is
on the 3n+1 side (the sign-pair convention of
[[theory/wall/value_floors/L316_entry_germ_margin_law/_index|L316]] does
not appear). A SEGMENT-BLOCK WORD is a committed cap-2 segment
word used as a concatenation block; a certificate stream is legal
when it passes the full committed clause inventory of the
flat-return cap-2 regime (offset after each coast even, odd-runs
<= 2, every run of length L entering at offset k from its coast
obeys 3L <= 2k, pd-free gaps <= 3, coast-to-first-pd <= 4). All
verdict arithmetic is exact integer-pair algebra and big-integer
compares; decimals are display only.

**Scope.** Consumed committed inputs, cited not re-derived: the flat-return
frame and clause inventory
([[theory/wall/wallb/d1/L293_manufacture_funnel/_index|L293]],
[[theory/wall/wallb/d1/L294_coast_pin/_index|L294]],
[[theory/wall/wallb/d1/L295_flat_return_ledger/_index|L295]]), the corridor strata with
the ramp and funding floor ([[theory/wall/wallb/d1/L296_recert_quantum/_index|L296]]),
the unique ramp-tight (17, 27) word
([[theory/wall/wallb/d1/L298_floor_word/_index|L298]]), and, in-cluster, L310's
classification gate, L311's anchor-count kill, and L312's Theorem ML. The
instantiated ladder (S, T, C and the rung family) is an engineered alphabet; the
alphabet-GENERAL claim rides exactly on the seam lemma's committed-forced
opening, no wider. Every stream on this page is an engineered word-level object
[no integral realization claimed]; the (102, 0, 17) legal-with-negative-R
exhibit witnesses that legality is strictly weaker than
divergence-compatibility. Deeper caps are not priced here: the cap-3 floor
stands as [[theory/wall/value_floors/L472_mean_lag_floor_cap3/_index|L472]], but no
cap-3 exchange or closure round exists, and the program lives on the
[[research/wall/value_floors/segment_exchange_ledger_collapse_l471/doors/deeper_cap_exchange/_index|deeper_cap_exchange]]
door.

**Area frame.** [[theory/wall/_index|The wall chapter's discipline of
stating each brick's class boundary is what this claim's closure
theorem delivers for the reader hunt: the committed cap-2 system
forces exactly the anchor count and the mean-lag ledger and
provably nothing else, so the lane's whole surviving question is
reduced to one integral upper wall — a walling of reader shapes,
loud that it bounds no integral orbit]].

**Standing.** Proved (see [_proof.md](_proof.md)); the assembly is
self-contained given the cited clause inventory, and every
constant is machine-certified. Machine evidence green in quick
and full modes: the locality identity and coast criterion are
exhaustive over all 1705 capped length-12 words at 17050
full-lookahead offsets with the run-cap necessity contrast; the
rung ladder, funded boundary, and block pairs are verified
big-int; the exchange theorem is exhaustive over all 1092 block
sequences of lengths up to 6 with negative controls proving the
checker has teeth; the scale battery runs 9 streams with
both-route signs; the order-reader kill tuples are pinned
exactly; the ledger-collapse mechanics (chain-count freedom both
ways, the affordability maximum, per-rung profit) and the
pure-chain convergent-side anchor close the suite. On 2026-10-07
`depends_on` was completed from [L310, L311, L312] to add L293,
L294, L295 and L296, whose committed cap-2 clause inventory the
seam lemma XL2 and Theorem X1 consume (`_proof.md`, opening
paragraph); L298 is cited for the name of the block S only.

## Roadmap

- [x] Proved: the locality and seam lemmas, Theorem X1 (segment
  exchange), the order-reader kill at pinned multisets, Corollary
  LC with its exact forced inventory, and the reduction of the
  reader lane to an integral upper wall on R_J, on
  [_proof.md](_proof.md); tier 0, author-recorded.
- [x] Machine evidence green in quick and full modes (exhaustive
  locality, the 1092-sequence exchange census with negative
  controls, the kill tuples, ledger-collapse mechanics).
- [x] The hunt space above the cap-2 ledger is closed; the surviving question is
  [[research/wall/value_floors/mean_lag_floor_l312/doors/integral_upper_wall/_index|integral_upper_wall]]
  on L312.
- [ ] The cap-3 exchange analog:
  [[research/wall/value_floors/segment_exchange_ledger_collapse_l471/doors/deeper_cap_exchange/_index|deeper_cap_exchange]]
  (dormant; waits on the cap-3 clause inventory beyond the ramp, and nothing
  downstream consumes the closure).

**Next:**
1. Effort follows the reduction this page already made: the
   integral upper wall on L312's door; the cap-3 exchange wakes
   only if the cap-3 clause inventory lands and a cap-3
   reader-lane question goes load-bearing.

## Research

Approaches and exploratory work concerning L471 are collected in
[[research/wall/value_floors/segment_exchange_ledger_collapse_l471/_index|its research collection]].
