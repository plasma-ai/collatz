---
name: theory/g0_cycles/L13550_deepest_half_crossing_ceiling
desc: |
  On any segment of a positive orbit of the shortcut map, fewer than
  r^22 e^(A r + 81) of the crossings of successive factors 16 in the
  bit height of circuit starts take at most r circuits each, with
  A = 17.66 against 47.5 in L13500. For cycles this gives
  ln K <= (C + delta) m / ln m once ln m >= T(delta), with C < 48.96
  against the constant 1070 of L13501, a ceiling below m ln(log2 3)
  once ln m >= 159, and m > (ln K)(ln ln K)/(C + delta) for large K,
  all with explicit thresholds. The proof keeps only the deepest half
  of the runs of a crossing and applies the 2013 quantitative Subspace
  Theorem of Evertse and Ferretti.
tags: []
sources: []
id: L13550
statement: |
  For the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd) on the
  positive integers, a maximal odd run is a maximal block of consecutive
  odd terms of an orbit, a circuit is such a run together with the even
  terms that follow it, h(x) = log2(x + 1), and ln is the natural
  logarithm. Put A = (3 ln(30004 e) + ln 4)/2, C = A ln 16, so that
  17.6567 < A < 17.6568 and 48.9549 < C < 48.9550, and
  T(delta) = (30000/delta)(1 + ln(1/delta)) for 0 < delta <= 1.
  (a) Let z_0, ..., z_M (M >= 0) be the first terms of M + 1 consecutive
  maximal odd runs of the T-orbit of a positive integer, in order, put
  h_i = h(z_i), and for each integer j >= 0 such that h_i >= 16^j h_0
  for some i <= M let t_j be the least such i. For every integer r >= 2
  the number of integers j >= 0 for which t_(j+1) is defined and
  t_(j+1) - t_j <= r is less than r^22 e^(A r + 81). (b) In the same
  notation with M >= 1: if 0 < delta <= 1 and ln M >= T(delta), then
  ln(max_(0 <= i <= M) h_i / h_0) < (C + delta) M / ln M. (c) Every
  positive T-cycle with K odd elements and m circuits in one least
  period satisfies: (c1) ln K < (C + delta) m / ln m whenever
  0 < delta <= 1 and ln m >= T(delta); (c2) ln K < m ln(log2 3)
  whenever ln m >= 159; (c3) m > (ln K)(ln ln K)/(C + delta) whenever
  0 < delta <= 1 and ln ln K >= T(delta) + 2. The proof uses Evertse
  and Ferretti (2013), Theorem 3.1. [map: T]
status: proved
tier: 0
depends_on:
  - L328
created: 2026-12-03T03:05:06Z
updated: 2026-12-07T10:55:05Z
---

# theory/g0_cycles/L13550_deepest_half_crossing_ceiling

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13550_deepest_half_crossing_ceiling/_proof|_proof]]: Proof of the count of fast crossings from the deepest half of their
runs and of the ceilings it gives: the elementary facts, the retained
runs of a crossing, the vector of a crossing with its saving and
sizes, the local inequalities at infinity, 2 and 3, the grid of
exponent profiles, Theorem 3.1 of Evertse and Ferretti, independence
at separated scales, the count and its bound, the segment bound, the
three statements for cycles, and the check of the theorem's
hypotheses.

[[theory/g0_cycles/L13550_deepest_half_crossing_ceiling/evidence/_index|evidence/]]: Exact checks of the steps in the proof of the count of fast crossings
from the deepest half of their runs: the constants, the retention
rule on lists of depths, the identities and inequalities on windows
of orbits with omitted runs between the retained ones, the
determinant step on families of windows, the count F(r) against
r^22 e^(A r + 81), the numbers behind the thresholds, and three
controls. No fast crossing occurs in the runs, so the checks test the
steps of the proof and not instances of the claim.

***

**The claim lowers two constants and makes every threshold explicit.**
It does not change the order `m / ln m` of the ceiling for cycles, it
excludes no cycle, and its thresholds are far beyond any computation.

## Statement

Use the shortcut map `T(x) = x/2` for even x and `T(x) = (3x+1)/2` for
odd x, on the positive integers. A **maximal odd run** of a T-orbit is
a maximal block of consecutive odd terms; a **circuit** is such a run
with the even terms after it. The **bit height** of x is
`h(x) = log2(x + 1)`, and ln is the natural logarithm. Put

    A = (3 ln(30004 e) + ln 4)/2,    C = A ln 16,
    T(delta) = (30000/delta)(1 + ln(1/delta))    (0 < delta <= 1),

so that `17.6567 < A < 17.6568` and `48.9549 < C < 48.9550`.

Let `z_0, z_1, ..., z_M` be the first terms of `M + 1` consecutive
maximal odd runs of the orbit of a positive integer, in order, and put
`h_i = h(z_i)`. For each integer `j >= 0` such that some `i <= M` has
`h_i >= 16^j h_0`, let `t_j` be the least such i. For `j >= 0` with
`t_(j+1)` defined, the circuits `t_j, ..., t_(j+1) - 1` form the
**crossing** of the factor 16 at scale `16^j h_0`; it takes
`t_(j+1) - t_j` circuits.

**Claim (a), the count.** For every integer `r >= 2`,

    #{ j >= 0 : t_(j+1) is defined and t_(j+1) - t_j <= r } < r^22 e^(A r + 81).

The bound depends on r only: not on the orbit, on `z_0` or on M.

**Claim (b), segments.** If `M >= 1`, `0 < delta <= 1` and
`ln M >= T(delta)`, then

    ln(max_(0 <= i <= M) h_i / h_0) < (C + delta) M / ln M.

**Claim (c), cycles.** Every positive cycle with K odd elements and m
circuits in one least period satisfies:

- **(c1)** `ln K < (C + delta) m / ln m` whenever `0 < delta <= 1` and
  `ln m >= T(delta)`;
- **(c2)** `ln K < m ln(log2 3)` whenever `ln m >= 159`;
- **(c3)** `m > (ln K)(ln ln K)/(C + delta)` whenever `0 < delta <= 1`
  and `ln ln K >= T(delta) + 2`.

## What it says

**The count has a smaller exponent.**
[[theory/g0_cycles/L13500_fast_height_crossing_count/_index|L13500 (tier 0) counts the same crossings and gives at most `e^(95 r/2)`]].
Here the exponent is `A r` with `A < 17.66`, up to the factor
`r^22 e^81`, and the count of the proof is below `e^(95 r/2)` for every
`r >= 2`. The gain comes from the runs that are kept. L13500 keeps
every run of depth at least `U/r` of a crossing at scale U, up to r of
them. Here only the deepest half of the runs is a candidate, so at
most `ceil(r/2)` runs are kept, and the dimension in which the
Subspace Theorem is applied is halved. The other half of the runs,
however deep, is left in the stretches between the kept runs. The
price is a smaller saving, `(19/100) D` in place of `(4/5) D` for a
kept depth D, and so larger exponents and a finer grid.

**The ceilings follow as in L13501, with the constant 49 in place of
1070.**
[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501 (tier 0) has `ln K < 1070 m / ln(2 + m)` for every positive cycle]].
Claim (c1) has `C + delta` in the place of 1070 once `ln m` is large:
below 50 for `ln m >= 30000`, and below 49 for `ln m >= 3.17 * 10^6`
(`delta = 1/25`). Claim (c3) is the same statement read as a floor for
the number of circuits: `m > (ln K)(ln ln K)/50` once
`ln ln K >= 30002`.

**Below the published ceiling from `ln m = 159`.** Simons and de Weger
(2010), Theorem 3(d), bound K by `k m (log2 3)^m` with a constant k
that depends on the range of m, and write that their sharper ranges
do not improve the dominating term `(log2 3)^m`;
[[../library/simons_de_weger_2010_mcycles_bounds/_index|the library holds the paper]].
That term is what one circuit can do to the bit height, by (F4) of the
proof page. Claim (c2) is below it for `ln m >= 159`. L13501's own
bound is below it only for `ln m >= 2324`, as its proof page records.
With `r = 5` the argument gives
nothing, because `(ln 16)/6 > ln(log2 3)`; with `r = 6` it needs the
count at `r = 6`, which is below `e^155.1`.

**A crossing takes at least 5 circuits**, since `(log2 3)^4 < 8`. So
claim (a) has content from `r = 5`.

**A floor for the runs of every orbit, with a larger constant.** The
card of L13501 turns its claim (i) into a floor for the number `N_t`
of maximal odd runs that start before time t on the orbit of n: if at
least half of the first t terms are odd and `L = ln(t / (2 h(n)))`,
then `N_t >= (1/530 - o(1)) L ln L`. The same argument with claim (b)
gives `N_t >= (1/C - o(1)) L ln L`. Indeed the odd terms before t lie
in `N_t` runs, each no longer than the bit height of its start, so for
`0 < delta <= 1` and `ln(N_t - 1) >= T(delta)`,

    L <= ln N_t + (C + delta) (N_t - 1) / ln(N_t - 1),

and `N_t` grows with L because one circuit multiplies the bit height
by at most `log2 3`. The floor holds at times too large to compute
with, and no explicit threshold in t is worked out here.

## What it does not give

- **No cycle is excluded, and no change of order.** The ceiling is of
  the order `m / ln m`, as in L13501. A count `e^(o(r))` of the fast
  crossings would lower the order;
  [[research/g0_cycles/fast_crossing_count_l13500/_index|the research page on that count records one route to it and where the route stops]].
  This claim lowers the constant in the exponent of the count, which
  that page says changes only the constant of the ceiling.
- **Nothing in any range that a computation reaches.** The first
  statement for cycles begins at `ln m = 159`, that is at more than
  `10^69` circuits. For the ladder of excluded m and for the tower
  kill of cycles the limits recorded on L13501's card stand as they
  are.
- **The constants are not tuned.** The factor 16, the share of the
  runs that is kept, the grid of exponents and the value
  `eps = 1/100` are one workable choice. A grid twice as fine gives
  51.84 in the place of C, so the grid matters; how far another choice
  lowers C was not worked out.
- **It is an upper bound only.** On the orbits of the odd numbers
  below `2^18` no circuit start reaches 16 times the starting bit
  height, as the evidence of L13500 records; the evidence here repeats
  the check below `2^16`. No real fast crossing has been seen, and the
  evidence tests the steps of the proof, not instances of the claim.
- **It rests on Theorem 3.1**, whose proof is not verified here, and on
  L328.

## What was on file and what is new

- L13500 and L13501, above: the count `e^(95 r/2)` and the constants
  530 and 1070. This claim does not use either as a statement; its
  proof page repeats the steps they share.
- [[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499 (tier 1) proves, without constants, that only finitely many positive cycles have `m < c ln K`]].
  Claim (c3) contains that conclusion, with an explicit threshold.
- [[research/g0_cycles/fast_crossing_count_l13500/_index|The research page on the count]]
  has a count `r^O(1) 4^r` granted an unproved lemma. That count is
  not established. The count here rests on no unproved statement
  beyond the published theorem.

**The search behind "new".** Run on 3 December 2026 over the ledger,
the research pages, the theory pages and the library, by fixed
strings: `1070`, `95 r/2`, `e^(95`, `m / ln`, `m/ln m`, `ln(2 + m)`,
`largest depths`, `deepest`, `retained run`, `kept runs`, `30004`,
`60004`, `2324`, `ln ln K`, `Simons and de Weger`, and
`circuits in one least period`. The ceiling `m / ln(2 + m)` is on one
ledger row, L13501; `kept runs` is on the pages of L13500 and of the
research page only. No row or page states a count of fast crossings
with an exponent below `95 r/2` that rests on proved statements, a
ceiling for cycles with a constant below 1070, or a threshold for
`ln m` below 2324 from which a ceiling is below `m ln(log2 3)`. No
search of the literature was run for this claim; the card of L13500
records the one that was run for the method.

## Standing

**Tier 0, author-recorded.** No review record is filed.

- **The source.** A session of `gpt-6.2-astra` wrote the argument on
  3 December 2026: the retained runs, the constants of Sections 2 to 4
  of the proof page, a grid of `300 s`, the constant 51.84 and the
  statement for large K, with the threshold left unstated.
- **One reading.** Another session of `gpt-6.2-astra` read that text on
  the same day and found it correct. It noted that a grid of `150 s`
  gives the constant 48.96, gave one sufficient threshold, and replayed
  the stretch identities on orbits of integers of 4096 to 32768 bits.
  It is not independent of the writer; it is independent of this page's
  author by model family.
- **Derived again.** This page's author (Claude Fable 5.2) derived
  every step of the proof page: the retention rule and its margins,
  the vector and its sizes, the three variation sums, the count of
  profiles on the grid `150 s`, the hypotheses of Theorem 3.1 against
  the library's page, the separation of the hops (with a class modulus
  one less than the source's), and the count. The bound
  `r^22 e^(A r + 81)`, the thresholds `T(delta)` with the explicit
  forms of (b), (c1) and (c3), and claim (c2) are not in the source and
  are proved on the proof page. The evidence is written for this page
  and shares no code with the two sessions; its checks on windows and
  on determinants follow those of the evidence of L13500.
- **Read once, not derived.** The reader's data on real orbits, and
  the source's remarks on rational cycles and on other maps.

**Dependency roles.**
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1) supplies the measure `|log2 3 - p/q| > 1/(360 q^(143/10))`, used once, for the least element of a cycle]]:
it gives `h(x_min) < 22 log2 K`, which claim (c) needs and claims (a)
and (b) do not.
[[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|Evertse and Ferretti (2013), Theorem 3.1, supplies the count of proper subspaces that hold the large solutions of a fixed system of inequalities]],
used over Q with the places infinity, 2 and 3, dimension s from 2 to
`ceil(r/2)`, the s coordinate forms at infinity and at 3 and, at 2,
the sum of the coordinates in place of the first, `s + 1` distinct
forms of coefficient height 1 and degree 1, determinants `+-1`,
`eps = 1/100`, and the height cutoff `s^(100 s)`. The library holds
the theorem at read status claims checked; its proof is not verified
here. The proof page checks each hypothesis against the statement on
the library's page.

## How to verify

Read [_proof.md](_proof.md). Then run the evidence from the repository
root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13550_deepest_half_crossing_ceiling/evidence/main.py

The [[theory/g0_cycles/L13550_deepest_half_crossing_ceiling/evidence/_index|evidence]]
checks the rational constants, the retention rule on 2000 lists of
depths, the identities and inequalities of the proof on 400 windows of
orbits with omitted runs between the retained ones, the determinant
step on 200 families of windows, the one-circuit bounds on the orbits
of the odd numbers below `2^16`, the count for `r = 2, ..., 400`
against its bound, and the numbers behind the thresholds, with three
controls. The run does not rerun Theorem 3.1 or
L328, and its finite checks accompany the proof; they do not replace
it.

## Roadmap

- [ ] Review of claims (a) to (c) under the verification contract.
- [x] The constants tuned:
  [[theory/g0_cycles/L13627_two_profile_conservation_crossing_ceiling/_index|L13627 (tier 0)]]
  replaces the three-place variation grid at factor 16 by shifted
  anchoring at factor `7/4`, an `h_(s-1)`-canceling height bound, and an
  exact 3-adic two-profile conservation law, lowering `A` to
  `(9.65524, 9.65525)`, `C` to `(5.40322, 5.40323)`, `T(delta)` to
  `(4000/delta)(1 + ln(1/delta))`, the cycle ceiling threshold in (c2)
  from `ln m >= 159` to `ln m >= 45` (via an exact `s = 2`, `q = 1`
  bound at factor `9/4`), and raising the universal orbit even-step
  floor to `1/C > 0.18507`.
- [ ] A count `e^(o(r))` of the fast crossings, which is the question
  of the research page named above and is not touched here.

*Reported, not derived here: a count that ignores the shallow
circuits.* Let t be the number of odd terms of a crossing and s the
least number of its circuits that hold at least `3t/4` of them. A
working text states that on one orbit segment the crossings with
`s <= r` number `O(e^(c r))`, for an absolute constant c that it does
not compute, however many circuits each crossing takes; it keeps the
s deepest circuits where claim (a) keeps the deepest half. The text
adds that this gives `J ln J << s_0 + ... + s_(J-1) + J` for J
crossings and, by itself, no ceiling of lower order. No second reader
has checked the argument.
[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|The Roadmap of L13501 states, from the same text, what a ceiling of lower order needs of the total length of the crossings]].
