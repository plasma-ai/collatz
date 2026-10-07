---
name: theory/wall/wallb/d1/L300_m3_corridor/_proof
title: Proof of L300 (the corridor at M = 3)
desc: |
  Proof of L300 (the corridor at M = 3): the kill table and
  ladder by exhaustive exact integer comparison; the O-floor by
  monotonicity of deadness in N; openness above the floor by the
  floor cell's own certificate raised to O-th powers, with the
  interval-length boundary at N = 24; the forced consequence by
  composing RM3 with FR1(b)'s eventual clauses.
tags: []
sources: []
created: 2026-07-24T02:00:00Z
updated: 2026-10-07T20:12:58Z
---

# Proof of L300 (the corridor at M = 3)

***

Inputs: L299's RM3 (the ramp cap O_max(N) = floor((3N - 6)/4) for
N >= 4 and N = 2, O_max(3) = 1) and L295's FR1(b) (a funded segment
at cell (O, N) satisfies 41^O 2^N <= 124^O, exact integers). A cell
is ALIVE if it passes both, DEAD otherwise. Funding is monotone in
both coordinates: harder as N grows (2^N increases against fixed
41^O, 124^O) and easier as O grows (124^O/41^O = (124/41)^O grows
faster than any fixed 2^N), so per N the funded O form an upward ray
[minO(N), infinity) and aliveness at N reads minO(N) <= O_max(N).

**(a), (d) Kill table and ladder.** Finite exact arithmetic, carried
by the evidence: every (O, N) with N <= 13, 0 <= O <= O_max(N) has
41^O 2^N > 124^O (O = 0 is 2^N > 1); at N = 15 the ramp cap is
O_max = 9 and 41^9 2^15 - 124^9 = 3796662914534375424 > 0 kills the
best case, hence the whole column; at N = 16, O_max = 10 and
41^10 2^16 - 124^10 = 20224849900967362560 > 0 likewise; at each
N in {14, 17, ..., 23}, minO(N) <= O_max(N) with the funded compare
verified exactly at minO(N).

**(b) The floor.** (9, 14) funds: 124^9 - 41^9 2^14 =
1567162698576281600 > 0. It is ramp-tight, 4*9 = 36 = 3*14 - 6, at
N = 14 == 2 mod 4 -- the residue where RM3's bound is tight -- and
14 = ceil((4*9 + 6)/3) is O = 9's minimal ramp-admissible N: the
first funded cell sits exactly on the ramp boundary, at the tight
residue, at its own O's admissibility edge. (The M = 2 floor
(17, 27) has the same three-fold coincidence -- both priced floors
are ramp-tight.)

**(c) The O-floor.** Fix O <= 8. At N = ceil((4O + 6)/3), the
minimal N the ramp admits for this O when O != 1, funding fails
(exact compare, eight cells). At O = 1 the exceptional N = 3
(O_max(3) = 1) is smaller still; the cell (1, 3) is dead by (a),
41 * 2^3 = 328 > 124. Deadness propagates upward in N: 41^O 2^N > 124^O
only strengthens as N grows with O fixed. So no cell with O <= 8 is
alive at any N, and O >= 9 is forced. With (a) this gives
(O, N) >= (9, 14) coordinatewise.

**(e) Open above the floor.** Claim: for every N >= 24 there is an
integer O with 14 O >= 9 N and 4 O <= 3 N - 6, and any such O is
alive at N. Aliveness: from the floor certificate
124^9 >= 41^9 2^14, raising to the O-th power gives
124^(9O) >= 41^(9O) 2^(14O) >= 41^(9O) 2^(9N), using 14 O >= 9 N in
the exponent; ninth roots preserve order on positive integers, so
124^O >= 41^O 2^N -- funded -- and 4 O <= 3 N - 6 is
ramp-admissibility. Existence: O ranges over the interval
[9N/14, (3N - 6)/4], whose length is (3N - 6)/4 - 9N/14 =
(3N - 42)/28, and (3N - 42)/28 >= 1 exactly when N >= 24 -- an
interval of length >= 1 contains an integer. The explicit witness
O = ceil(9N/14) is checked by the evidence against the ACTUAL
integer inequalities (not the certificate chain) at every N in its
table. With the ladder (d), the alive set is exactly
{14} u {N >= 17} on the checked range and provably contains every
N >= 24. QED.

**(f) The FR3 face.** 124^3 = 1906624 > 1102736 = 41^3 2^4: the
density-3/4 cell (3, 4) funds pre-ramp. But 4*3 = 12 > 6 = 3*4 - 6:
ramp-dead. The pattern continues from M = 2, where FR3's
density-2/3 cell (2, 3) funded and died on RC1's ramp -- the
narrowing is real at every priced depth.

**Forced consequence.** On a divergent integral T-orbit in the
pure-(III) regime at depth cap M = 3, L295's eventual clauses
(FR2(a) for the run hypothesis, FR1(b) for funded cells, FR1(c) for
funded recurrence) put every eventual funded segment at an alive
cell: N >= 14 and O >= 9, head cone-pinned by the constraint set
(offset-1 even; entry gates 3L <= 2k, so no length-3 run before
offset 5). RM3 itself, needing no funding, taxes every eventual
M_seg <= 3 segment with N >= 2, N != 3 the six-unit deficit
3N - 4O >= 6. "Eventually" inherits FR2's exception horizon
throughout. QED.

**Why this cannot close the regime.** A corollary of the shape
above can only narrow: the alive set is nonempty (the floor
survives) and, at this depth, provably co-finite in N -- the floor
cell's own certificate manufactures alive cells at every N >= 24.
Any hope of killing pure-(III) at M = 3 by cell arithmetic on this
pair of ledgers is therefore dead: the six-unit deficit is a
bounded tax, and a bounded deficit cannot close a corridor whose
funding margin grows without bound along the witness family
O = ceil(9N/14). What remains open above the floor is recorded on
[[research/wall/wallb/d1/m3_corridor_l300/doors/corridor_above_floor/_index|the
corridor door]].
