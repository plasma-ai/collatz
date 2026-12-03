---
name: theory/g0_cycles/L13500_fast_height_crossing_count
desc: |
  On any segment of a positive orbit of the shortcut map, at most
  e^(95 r/2) of the crossings of successive factors 16 in the bit height
  of circuit starts take at most r circuits each. The proof applies the
  2013 quantitative Subspace Theorem of Evertse and Ferretti to the deep
  runs of each crossing, counts exponent profiles of bounded variation,
  and shows that crossings at separated scales give independent vectors.
tags: []
sources: []
id: L13500
statement: |
  For the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd), let
  z_0, z_1, ..., z_M (M >= 0) be the first terms of M + 1 consecutive
  maximal odd runs (maximal blocks of consecutive odd terms) of the
  T-orbit of a positive integer, in order, and put h_i = log2(z_i + 1).
  For each integer j >= 0 such that h_i >= 16^j h_0 for some i <= M,
  let t_j be the least such i. Then for every integer r >= 2 the number
  of integers j >= 0 for which t_(j+1) is defined and
  t_(j+1) - t_j <= r is at most e^(95 r/2). The bound depends on r
  only, not on the orbit, on z_0 or on M. The proof uses Evertse and
  Ferretti (2013), Theorem 3.1. [map: T]
status: proved
tier: 0
depends_on: []
created: 2026-11-29T09:42:17Z
updated: 2026-12-03T03:13:03Z
---

# theory/g0_cycles/L13500_fast_height_crossing_count

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13500_fast_height_crossing_count/_proof|_proof]]: Proof of the fast-crossing count: the deep runs kept in one crossing,
the stretch and hop identities, the vector of a crossing with its
saving and sizes, the local inequalities at infinity, 2 and 3, the
grid of exponent profiles of bounded variation, Theorem 3.1 of
Evertse and Ferretti, independence at separated scales, the count
F(r) <= e^(95 r/2), and the check of the theorem's hypotheses.

[[theory/g0_cycles/L13500_fast_height_crossing_count/evidence/_index|evidence/]]: Exact checks of the steps in the proof of the count of fast crossings:
the constants, the identities and inequalities on windows with shallow
runs and long stretches, the determinant step on chains of windows,
the count F(r) against the constant 95/2, and two controls.

***

## Statement

Use the shortcut map `T(x) = x/2` for even x and `T(x) = (3x+1)/2` for
odd x, on the positive integers. A **maximal odd run** of a T-orbit is
a maximal block of consecutive odd terms; a **circuit** is such a run
with the even terms after it. The **bit height** of x is
`h(x) = log2(x + 1)`.

Let `z_0, z_1, ..., z_M` be the first terms of `M + 1` consecutive
maximal odd runs of the orbit of a positive integer, in order, and put
`h_i = h(z_i)`. For each integer `j >= 0` such that some `i <= M` has
`h_i >= 16^j h_0`, let `t_j` be the least such i. For `j >= 0` with
`t_(j+1)` defined, the circuits `t_j, ..., t_(j+1) - 1` form the
**crossing** of the factor 16 at scale `16^j h_0`; it takes
`t_(j+1) - t_j` circuits.

**Claim.** For every integer `r >= 2`,

    #{ j >= 0 : t_(j+1) is defined and t_(j+1) - t_j <= r } <= e^(95 r/2).

The bound depends on r only: not on the orbit, on `z_0` or on M.

**Reading.** One circuit at most doubles the bit height of its start, so
a crossing that takes few circuits must put almost all of its growth
into a few deep runs. The claim says that, however long the segment
and whatever its starting value, at most `e^(95 r/2)` crossings are
that fast. The constant is `A = 95/2`; the count of the proof, `F(r)`,
has `ln F(2) / 2` between 47.43 and 47.44, so it gives no constant
below 47.43.

**Standing and dependencies.** Proved, tier 0 (author-recorded). The
proof uses one published theorem and no claim of the corpus.

**Dependency roles.**
[[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|Evertse and Ferretti (2013), Theorem 3.1, supplies the count of proper subspaces that hold the large solutions of a fixed system of inequalities]],
used over Q with the places infinity, 2 and 3, dimension s from 2 to r,
the s coordinate forms at infinity and at 3 and, at 2, the sum of the
coordinates in place of the first, `s + 1` distinct forms of
coefficient height 1 and degree 1, determinants `+-1`, `eps = 1/16`,
and the height cutoff `s^(16 s)`. The
[[../library/evertse_ferretti_2013_quantitative_subspace/_index|library's card]]
holds the theorem at read status claims checked, with qualifications on
two small-Q statements that the proof of Theorem 3.1 does not use; its
proof is not verified here. The proof page checks each hypothesis
against the printed statement.

This claim carries no independent-verification or Lean warrant.

**Significance.** The claim is the arithmetic input of
[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501, which turns it into the ceiling ln K < 1070 m / ln(2 + m) for positive cycles]].
Its count is single exponential in r for two reasons: the factor
`2^(2n)` in the count (3.10) of Theorem 3.1, and a count of the
exponent profiles of the vectors that uses their bounded variation
instead of a grid over all profiles. Long even gaps and any number of
shallow runs between the kept runs are allowed: their tolls are paid
for by the gap lengths themselves.

The corpus has a similar specialization of Theorem 3.1 in
[[research/spine_potential/pointwise_slack/segments|the conditional quantitative interface of the pointwise-slack segments page]]:
coordinate forms at infinity and 3, the prefix sums at 2, and a grid
of exponent systems whose count is of order `d log d` in the exponent.
That page records that a count of exceptional spaces does not bound
their solution heights. This claim uses only the count, with a second
argument, independence of the vectors of crossings at scales separated
by a factor `16^(q(r))`, which bounds how many vectors one subspace can
hold.
[[theory/g1_tower/L13493_increasing_hop_window_count/_index|L13493 (tier 1, conditional on the same published theorem) uses the same two devices for windows of run starts whose hop lengths increase]]:
the count of exponent profiles by their bounded variation, and
independence through the 2-adic valuation of a determinant of prefix
sums. It requires each stretch between its run starts to be short
against the depth that follows. Here the stretches are unrestricted,
the vectors are those of the kept runs of a fast crossing, and the
separation of the hops comes from the separation of the scales. Neither
claim is a premise of the other.

**What it is not.**

- It is an upper bound only. On the orbits of the odd numbers below
  `2^18` no circuit start reaches 16 times the starting bit height, so
  no real fast crossing has been seen; the evidence tests the steps of
  the proof, not instances of the claim.
- Its constant is large: the bound is `e^95` at `r = 2`. Through L13501
  it bears only on segments of at least `e^190` circuits.
- It does not locate the exceptional subspaces or bound their heights;
  it only counts crossings.
- It rests on Theorem 3.1, whose proof is not verified here.

**Relation to the literature.** A search on 2026-11-29 of the held
library and of the web found no bound of this kind for orbits of the
3x+1 map, and no use of a quantitative Subspace Theorem for cycles or
orbits of it; the sources read are listed on the card of
[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499]].
The web search reached abstracts, annotations and search results only;
it is not a survey of the literature on the Subspace Theorem.

**How to verify.** Read [_proof.md](_proof.md). Then rerun the
evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13500_fast_height_crossing_count/evidence/main.py

The [[theory/g0_cycles/L13500_fast_height_crossing_count/evidence/_index|evidence]]
checks, in exact arithmetic, the identities, the saving, the even-step
count, the three-place product and the variation sums of the proof on
400 windows built from prescribed parity words with shallow runs and
long stretches; the determinant and its valuation on 200 chains with
separated hops; the one-circuit bounds at every circuit start of the
orbits of the odd numbers below `2^18`; the constants of the proof; and,
in ball arithmetic, `ln F(r) < 95 r/2` for `r = 2, ..., 60` with the
values printed above. Two controls fail as they should: pairs of
windows with equal hops never give the valuation that the independence
step needs, and the rational cycles of the words `1^k 0 1 0^(n-k-2)`,
cleared of their denominators, have a negative saving. The run does not
rerun Theorem 3.1, and its finite checks accompany the proof; they do
not replace it.

## Roadmap

No mathematical gap remains in this claim on its stated input. Its
standing is author-recorded, and it inherits the unverified proof of
Theorem 3.1. A polynomial bound in r for the fast crossings of a single
closed orbit would give a much stronger ceiling for cycles than
L13501's; nothing here decides whether one holds, since the count of
subspaces does not see that the crossings come from one cycle.
[[research/g0_cycles/fast_crossing_count_l13500/_index|A research page records one route to a count `e^(o(r))` for every orbit, through an unproved lemma on semistable weight systems]]:
the lemma would lower the constant `95/2` and not the order, and the
step that was to lower the order is missing.
[[theory/g0_cycles/L13550_deepest_half_crossing_ceiling/_index|L13550 (tier 0) lowers the constant on proved statements alone, to an exponent `A r` with `A < 17.66` up to a factor polynomial in r]],
by keeping only the deepest half of the runs of a crossing; the order
is the same.
