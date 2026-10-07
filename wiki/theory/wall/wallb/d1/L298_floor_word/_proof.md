---
name: theory/wall/wallb/d1/L298_floor_word/_proof
title: Proof of L298 (the floor word)
desc: |
  Proof of L298 (the floor word): WD0 by the run-depth identity
  and domination of the backward D3 recursion at the end coast;
  WD1 by the disjoint block covering going tight at ramp-tight
  cells; WD2 by exact profile verification plus the affine-margin
  funding boundary; WD3 by exhaustive census within its fence;
  the forced consequence by composing the corridor constraints
  with WD1.
tags: []
sources: []
created: 2026-07-24T02:00:00Z
updated: 2026-10-07T21:17:52Z
---

# Proof of L298 (the floor word)

***

Notation as in the statement: segment from coast to coast, N steps,
O odd interior steps, interior offsets 1..N-1, m = N - 1; the ramp
constraint set is offset-1 even, maximal 1-runs <= 2, entry cone
3L <= 2k at every run entry (k, L). Lemma labels cited in prose:
RL1 (L265), FR1(b)/FR2/FR3 (L295), RC0/RC1/RC2 (L296), CP1 (L294).

**WD0 (profile collapse).** Inside a segment, v is determined by the
word: v(x) reads x + 1, so v = 0 at every even point, and along a
maximal 1-run of length L entering at offset k, RL1's identity
x_{s+j} + 1 = 3^j (x_s + 1) / 2^j gives entry depth exactly L and
depths L, L-1, ..., 1 along the run. For D3, the defining maximum
satisfies the exact per-step recursion D3(x_j) = max(3 v(x_j),
D3(x_{j+1}) - 2) on any orbit. At the end coast e, D3(x_e) = 0, and
every term of D3's defining maximum past e is dominated: for an
in-segment offset j and any k >= 0, the term at e + k contributes
3 v(x_{e+k}) - 2(e - j + k) <= D3(x_e) - 2(e - j) = -2(e - j) < 0,
while the offset-j term 3 v(x_j) is >= 0 -- so the backward recursion
started FROM 0 AT THE END COAST computes the true orbit D3 at every
in-segment offset, from the word alone. The pd set (D3 = 3v), every
cone, and every wall predicate are therefore word predicates. QED.

**WD1 (tight-cell uniqueness).** Let a word at the ramp-tight cell
(O, N), N = (3O + 3)/2 with O odd, have t maximal runs with lengths
L_i <= 2 summing to O; then t >= ceil(O/2). Each run together with
its immediately preceding even offset forms a block; the entry cone
forces every entry k >= 2, so the preceding even is interior and the
blocks are pairwise disjoint inside 1..N-1. Counting:
O + t <= N - 1 = (3O + 1)/2, i.e. t <= (O + 1)/2 = ceil(O/2). So
t = ceil(O/2), and EQUALITY in the covering: every interior offset
lies in a block. Offset 1 then lies in a block, so a run enters at
offset 2, where 3L <= 4 forces L = 1 (the isolated first arrival);
the remaining (O - 1)/2 runs all have length exactly 2 (t - 1 runs
summing to O - 1 with each <= 2 and t - 1 = (O - 1)/2), and their
blocks tile offsets 3..N-1 consecutively as (even, odd, odd). Every
entry lands at k >= 4 with 3 * 2 = 6 <= 2k: the tiling is
constraint-legal, and it is exactly W*(O) = 0 1 (011)^((O-1)/2).
Uniqueness used no funding.

Funding cuts the ladder at its floor. The margin
log2(124^O) - log2(41^O 2^((3O+3)/2)) = O log2(124/41) - (3O + 3)/2
is affine in O with slope log2(124/41) - 3/2, whose positivity is an
integer statement: 124^2 > 41^2 * 2^3 (15376 > 13448 -- FR3's
committed M = 2 aliveness compare). So alive is upward-closed along
the tight ladder, and the endpoint checks -- every odd O <= 15 dead,
O = 17..23 alive, each an exact compare -- settle every odd O: dead
at odd O <= 15, alive at odd O >= 17. QED.

**WD2 (threading).** A finite verification of one explicit profile,
carried in exact arithmetic by the evidence at each verified ladder
cell. From WD0, W*(O)'s profile has: D3 = 1 at offset 1, 4 at
interior evens, 3 or 6 at odds (all > 0: no interior coast), and the
start coast closes (D3(x_1) = 1 <= 2 makes the offset-0 recursion
0 = max(0, D3(x_1) - 2)); the first pd is at offset 2 with v = 1 =
floor(4/3) (the CP1 pin); realized pd-gaps are 1 and 2; v <= 2 at
every pd time; the RC0 hop quanta Q = 2 Delta k - 3 Delta v over
consecutive pd times take values in {1, 5}, none negative, and
telescope to Sum Q = 2N exactly (the coast-to-coast chain has
Delta v summing to 0 and Delta k summing to N). Every interior odd
point is present-dominated (pd-saturation) and the fd points are
exactly the interior evens. QED.

**WD3 (census).** Machine-exhaustive within the loud fence N <= 45:
enumerate the ramp-admissible cells (0 <= O <= (2N - 3)/3), keep the
funded ones (exact compares 41^O 2^N <= 124^O), and count full-wall
words per cell by two independent enumeration methods (an exhaustive
sweep over positions and a backtracking placement over runs; the
evidence carries both and cross-checks them). The alive list, the
floor (17, 27), the tight-cell counts (all 1), the first non-tight
cell (22, 35) with 12 words, the slack-1 arithmetic 12/13/14/15, and
the slack-2 jump to 117 at (27, 43) are the recorded outcome. The
tight-ladder count 1 is WD1 + WD2 re-verified; the non-tight counts
are counted data, not characterized structure.

**Forced consequence.** On a divergent integral T-orbit in the
pure-(III) regime at depth cap M = 2, L296's RC2 forces every
eventual funded segment to realize a funded ramp-admissible cell
(the census maps those cells only up to its N <= 45 fence -- funded
segments can be longer). If the cell is ramp-tight, WD1 leaves one
admissible word, so the segment walks exactly W*(O), whose interior
is the period-3 pattern 0 1 (011)^*: the escape at the corridor
floor is word-determined and its schedule periodic. "Eventually"
inherits FR2's exception horizon throughout. QED

**What the proof does not do.** It does not exhibit -- or exclude --
an integral orbit realizing any funded floor segment (the
realization fence; L295's realized-witness addendum exhibits five
engineered integers realizing one at (19, 30) on W*(19), and whether a
divergent tail can walk the funded M = 2 corridor stays open); it does
not characterize the non-tight words it counts; and it computes no
alive/count data beyond N = 45. The
connection the periodicity opens -- the floor word as a periodic
schedule meeting the periodic-core sign theory -- is the
schedule-cycle bridge
[[theory/wall/wallb/d1/L307_schedule_cycle_bridge/_index|L307]]'s terrain.
