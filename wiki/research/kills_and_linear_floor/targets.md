---
name: research/kills_and_linear_floor/targets
title: The three kills, the linear floor for the even steps and the constant 1 - log_3 2
desc: |
  The open kills L526, L527, L528 and the uniform linear floor for the
  even steps, with the implications between them on file. A floor
  above 1 - log_3 2 leaves no divergent orbit and finitely many
  cycles (L13553); at 2/5 a report says that it is the conjecture; at
  1 - log_3 2 it leaves no divergent orbit (L15001); below it no kill
  is known to follow. Then statements equivalent to the floor,
  reported forms, and statements that imply it. Nothing is derived
  here.
tags: []
sources: []
created: 2026-12-04T03:05:49Z
updated: 2026-12-24T10:51:36Z
---

# The three kills, the linear floor for the even steps and the constant 1 - log_3 2

[[research/kills_and_linear_floor/_index|..]]

***

**This page states the three open kills and the linear floor for the
even steps, and reports the implications between them that the corpus
holds. It derives nothing and proves nothing about an orbit.** Every
statement has one of three standings. *Proved*: a claim, cited with
its id and tier; its card has the statement and the proof. *Reported*:
a statement on a research page of the corpus, which is linked and
holds the argument; the standing given here is that page's own.
*Open*: with what is on file about it.

## Conventions

`T(x) = x/2` for even x and `T(x) = (3x + 1)/2` for odd x, on the
positive integers and, with the parity of the numerator, on the
rationals with odd denominator. For a start n put `x_t = T^t(n)`;
`O_t(n)` and `E_t(n)` are the numbers of odd and of even terms among
`x_0, ..., x_(t-1)`; `b(n)` is the bit length; `alpha = log2 3`; and

    c_0 = 1 - 1/alpha = 1 - log_3 2 = 0.36907...

In the coordinate `y = x + 1` an odd step is `y -> 3y/2` and an even
step is `y -> (y + 1)/2`. A parity word has 1 for an odd term and 0
for an even term; two of the pages linked below write O and E. A
**run** is a maximal block of odd terms, a **gap** a maximal block of
even terms, and a **circuit** a run with the gap after it. A number
**follows** a word of N letters when its first N terms have the
parities of the letters;
[[theory/g0_cycles/L118_joint_local_blindness/_index|by clause (A) of L118 (tier 0) the integers that follow a word of N letters are one residue class modulo `2^N`]].
The **height** `H(x)` of a positive rational x is the larger of its
numerator and its denominator in lowest terms, as in the statement of
L13553.

## The three kills

- [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]
  (open): the only cycle of T in the positive integers is `{1, 2}`.
- [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] (open).
  Put `D3(x) = max over k >= 0 of (3 v_2(T^k(x) + 1) - 2k)`, an
  attained maximum. A term x of an orbit is **present-dominated** (pd)
  when the maximum is attained at `k = 0`, and its **depth** is
  `v_2(x + 1)`. L527: no positive orbit that tends to infinity has
  depths tending to infinity along its pd times.
- [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]]
  (open): no positive orbit that tends to infinity has, for some V, pd
  times of depth at most V beyond every index.

[[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315 (proved, tier 2) is the frame: every positive orbit reaches 1 if and only if L526, L527 and L528 all hold]].
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529 (open) says that no positive orbit tends to infinity, and its card records that it is equivalent to L527 and L528 together]].
So a statement that leaves no divergent orbit gives L527 and L528.
L526 is a separate statement.

## The linear floor

**(LF_c)**, for a real `c > 0`: there is `B >= 0` with

    E_t(n) >= c t - B (1 + b(n))        for every n >= 1 and t >= 0.

**(LF)**, the linear floor, is (LF_c) for some `c > 0`. It is open:
[[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|the statement of L13553 (tier 0) records that (LF_c) is not proved for any `c > 0`]].
What is proved in its direction is far below it.

- [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534 (tier 0)]],
  clause (c): `E_t(n) >= (max(log2 t - 2, 0)^2 - (log2 U)^2)/400` for
  every `t >= 1`, with `U = max(2^1000, 100 (2 + b(n)))`. Clause (b):
  `E_N(n) > (log2 N)/100` when `N >= 2^1000` and `N >= 5 (1 + b(n))`.
  [[research/g2_divergence/growth_ceiling_l984/_index|The page on the growth ceiling records that this is the best floor proved for the even steps]].
- [[theory/g2_divergence/L13512_uniform_seed_even_step_floor/_index|L13512 (tier 0)]],
  clause (b): for every `A > 0` there is `C_A`, not effective, with
  `E_t(n) >= A ln t - C_A (1 + ln(n + 2))` for all integers `n >= 1`
  and `t >= 2`.
- The page on the growth ceiling also records what is proved empty
  among the starts below `2^h`: it stops at the order of `log h` even
  steps at a clock proportional to h.
- *Data, reported.*
  [[research/g2_divergence/growth_ceiling_l984/counting_methods|The page on counting and digit methods has a report on every start below `2^40`]]:
  at every clock at which the even steps are between three and four
  tenths of the steps, the start is less than four bits below
  `2^t/binom(t, s)`. It was read there and not recomputed; a second
  reader found that it stands. The page says that this is data and
  gives no floor.

## What the floor would give, by its constant

| Constant | What (LF_c) gives | Standing |
| --- | --- | --- |
| any `c > 0` | every orbit has `limsup O_t/t <= 1 - c`, the explicit form of L984 | noted on the page on the growth ceiling; L984 is open |
| `c < c_0` | no implication to L526, L527 or L528 is on file | see "Below the constant" |
| `c > 1/3` | no positive integer has a word in the two classes of L9960 and L9400, which are cases of L528 | reported, see "Below the constant" |
| `c = c_0` | no positive orbit tends to infinity | proved, L15001 (b) and (c), tier 0, see "At the constant" |
| `c > c_0` | no divergent orbit; at most `1/(3 (2^gamma - 1))` cycles, with `gamma = 1/(1 - c) - alpha`; every start in a cycle within `C (1 + b(n))` steps; and `c <= 1/2` | proved, L13553 (a), tier 0 |
| `c = 2/5` | every positive orbit reaches 1 and the only cycle is `{1, 2}`: the conjecture, with a linear time | reported, see "At 2/5" |
| `c = 1/2` | the only cycle is `{1, 2}`, so the conjecture, with a linear time | a remark on the card of L13553 |

**Above the constant.**
[[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|Clause (a) of L13553 (tier 0) is the implication from (LF_c) with `c > c_0`]]:
no positive orbit tends to infinity (a1); the least odd element of
every positive cycle is at most `1/(3 (2^gamma - 1))`, so that there
are at most that many positive cycles (a2); and every start is in a
cycle from some time `t <= C (1 + b(n))` on (a3).

**At 2/5 (reported).**
[[research/g2_divergence/growth_ceiling_l984/floor_by_constant|A page on the floor at named constants reports that (LF_c) with `c = 2/5`, and any `B >= 0`, gives the whole conjecture]]:
every positive orbit reaches 1, in a number of steps that is linear
in the bit length, and `{1, 2}` is the only cycle. It has two
arguments: a descent below 6 that uses no claim, and clauses (a1) and
(a2) of L13553, whose bound for the least odd element of a cycle is
`5.7207...` at `c = 2/5`. So this floor is not a step toward the
conjecture: it contains it. The converse is not claimed. With `B = 1`
the hypothesis reads `2t <= 5 (1 + b(n) + E_t(n))`, and there is
equality at `(n, t) = (27, 45)`; so `E_t(n) >= c t - (1 + b(n))`
fails for every `c > 2/5`. The page records as refuted a floor of
that form for every `c < 2 - alpha`, which a working text had deduced
from a count of words. *Standing:* a report; a second reader judged
that the statement stands, for every `B >= 0`.

**At the constant.**
[[theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/_index|L15001 (tier 0) proves in its clauses (b) and (c) that (LF_c) at `c = c_0` is equivalent to a polynomial bound for every orbit, and that each of the two leaves every orbit bounded]].
It rests on L3924 and gives the constants. It has a further equivalent
form, the open claim
[[theory/spine_potential/paid_excursion/L9002_clock_free_source_price/_index|L9002, a polynomial bound on `3^(O_u(m))/2^u` at the times u before this quotient first falls below 1]];
so the floor at `c_0`, the polynomial bound and L9002 are one open
target.
[[research/g2_divergence/growth_ceiling_l984/equivalent_forms|The page of equivalent forms has a report on the floor at `c = c_0` exactly]].
Its statements: on an orbit that tends to infinity, `c_0 t - E_t(n)`
tends to `+infinity`; and (LF_c) at `c = c_0` is equivalent to a
polynomial bound, C and k with `T^t(n) + 1 <= C (n + 1)^k` for every
`n >= 1` and `t >= 0`, and each of the two gives that every orbit is
bounded. So the floor at `c_0` would give L527 and L528. The argument
is there; it uses
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|clauses (c) and (d) of L980 (tier 0)]]
and
[[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924 (tier 0)]].
*Standing, in that page's terms:* a report; a second reader confirmed
the statement and its argument by a proof of its own; that page's
author checked the argument line by line; nothing there has a tier.
The card of L13553 cites L15001 for the case `c = c_0`, which is not a
clause of L13553.

**The polynomial bound is the excursion bound.** The polynomial bound
of that report is the statement EXC(gamma), for some gamma, of
[[research/spine_potential/late_source_green/excursion_bounds|the page on excursion bounds]].
[[theory/spine_potential/L8951_packet_excursion_implications/_index|L8951 (tier 0) has what the corpus proves about EXC: EXC(gamma) with `gamma <= 55/2` gives a packet bound, and that packet bound gives EXC(180); these are conditional implications, not an equivalence at one exponent]].
By L15001, for `gamma >= 2`, EXC(gamma) is L9002 with the exponent
`A = gamma - 1`. EXC is not proved at any exponent.

**Below the constant.** No implication from (LF_c) with `c < c_0` to
L527 or L528 is on file. The card of L13553 says that for such c the
hypothesis is not known to give either half of the divergence
question, and that the claim does not show that it cannot. The page of
equivalent forms says why its argument gives nothing there: for
`c < c_0` a term `alpha (c_0 - c) t` stays in its identity. And the
page on the growth ceiling records that no implication from L984, or
from its explicit form, to the linear floor is proved: L984 allows a
density for each start.
[[research/g2_divergence/growth_ceiling_l984/floor_by_constant|The page on the floor at named constants reports two cases of L528 from a floor below `c_0`]]:
if (LF_c) holds for some `c > 1/3`, then no positive integer has a
parity word made of the blocks 110 and 101, which is L9960, or of the
blocks 1101110 and 1110110, which is L9400; for the second a constant
above `2/7` is enough. A word of blocks of d letters with e even ones
has `E_(d m)(n) = e m`, against the floor when `c > e/d`. *Standing:*
a report; a second reader judged that it stands and gave the
argument. The page says that for a constant between `1/3` and `c_0`
the floor is not known to give L527 or L528 beyond these two classes.

## Why the mark is at 1 - log_3 2

- **Cycles are above it.**
  [[theory/g0_cycles/L3_cycle_product_identity/_index|By clause (ii) of L3 (tier 0) a positive cycle with n elements, k of them odd, has `2^n > 3^k`]],
  so its even density `1 - k/n` exceeds `c_0`.
  [[research/g2_divergence/growth_ceiling_l984/equivalent_forms|The page of equivalent forms reports the surplus as a formula]]:
  the number of even elements beyond the share `c_0` is `1/alpha`
  times the sum of `log2(1 + 1/(3x))` over the odd elements x, and it
  lies strictly between 0 and `k/(3 alpha z ln 2)`, with z the least
  element. A second reader judged that it stands. The same paragraph
  says that the formula gives no surplus that is uniform over the
  cycles, that the corpus has no proof of one, and that by
  [[theory/g0_cycles/L13496_collective_cycle_margin/_index|clause (b) of L13496 (tier 1)]]
  a uniform surplus is the finiteness of the set of cycles again.
- **Orbits that repeat no value are at or below it.**
  [[theory/wall/drift/L63_quantified_drift_floor/_index|L63 (iii) (tier 1), as the card of L13553 reads it in the steps of T, gives an orbit that repeats no value at most `c_0 t + O(log t)` even steps among its first t]].
- **Rationals stop there.**
  [[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|Clause (b) of L13553 (tier 0)]]:
  for `K >= 1` and `N > K` with `2^N > 3^K` the rational
  `(3^K - 2^K)/(2^N - 3^K)` is positive, has odd denominator and is
  periodic with the word `1^K 0^(N-K)`. So for every `c > c_0` and
  every B the floor fails on a positive rational, with `log2 H(x)` in
  the place of `b(n)`.

**The divergence question as a floor for one orbit (reported).** The
same report on the page of equivalent forms has, for a fixed `n >= 1`,
three equivalent statements: the orbit of n is bounded; there is F
with `E_t(n) >= c_0 t - F` for every t; there is F with
`E_t(n) >= c_0 t - F` for infinitely many t. In that page's words,
L529 says that every start has a linear floor with the constant `c_0`
and a defect that is bounded in t, and nothing uniform in the start is
asked. The linear floor asks for uniformity and allows any constant.
[[research/kills_and_linear_floor/open_statements|The page of open statements has the one-orbit form with what is on file on each side]].

## Statements proved equivalent to the linear floor

[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|L13535 (tier 0) proves that (LF) is equivalent to each of the following]].

- **(HS), a saving in the height.** There are `c' > 0` and `B'` with
  `log2(T^t(n) + 1) <= (alpha - 1 - c') t + B' (1 + b(n))`. Clause
  (a).
- **(SV), a valuation.** For an integer `y >= 1` and integers
  `0 <= p_1 < ... < p_N`, let `V(y; p)` be the 2-adic valuation of
  `y + sum over j of 3^(j-1) (2/3)^(p_j)`. There is C with
  `V(y; p) <= C (N + log2 y)` for every y and every list. By clause
  (f), `V(y; p)` is the first time at which the orbit of `y - 1`
  leaves the word that is even exactly at the `p_j`.
- **(EC), an empty count.** There is an integer `D >= 2` such that
  for every large h no integer `1 <= n < 2^h` has
  `E_(D h)(n) <= floor(h/100)`. Clause (e), which also gives the form
  (SE), a signed sum over the last ternary digits of the endpoints of
  the words of h letters.
- **(CM), a mixed moment.** A bound for the sum of `z^(a)` over
  `0 <= n < 2^h`, with a the number of odd terms among the first
  `floor(L* h)` and `L* = 6.528...`, at some tilt `z > 1` and with a
  loss below a stated saving. Clause (c) gives it from (LF); clause
  (d) gives (LF) from it and uses
  [[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522 (tier 0)]].

[[theory/g2_divergence/L13565_subset_sum_multiplicity_form_of_linear_floor/_index|Clause (c) of L13565 (tier 0) adds a form in subset sums]]:
with `y_i = T^i(n) + 1` and `M_N(n)` the largest number of subsets of
the indices `i < N` whose `y_i` have one sum, (LF) holds if and only
if there are `1 <= lambda < 4/3` and `C > 1` with
`M_N(n) <= lambda^N C^(E_N(n))`. The implication from (LF) uses a
theorem in print, which the statement names. Its clause (a) is
`M_N(n) >= (4/3)^N/(3 (n + 1))`.

Two research pages prove further equivalents; they have no tier.
[[research/g2_divergence/growth_ceiling_l984/class_proportion_criteria|The page on the class of `n + 1` modulo 3]]:
with the weights `4^(-E_j(n))/(n + 1)^2`, the total mass decays
exponentially exactly when (LF) holds; a saving of the mean share of
the class `n + 1 = 0 (mod 3)` below `5/12`, by more than a constant
under `10^-6`, gives (LF); and (LF) gives a positive saving. A report
on the same page has a neighbour, with a sum `U_j` over the odd
starts at the clock of odd steps and the class 1 modulo 4 at the odd
terms: (LF) holds if and only if `limsup U_j^(1/j) < 5/12`, and a
share of that class of at least `4/75` at every clock would give
(LF). A second reader judged that it stands; the page says that the
corpus has no proof of such a share, and that only "sufficient" is
shown for it.
[[research/g2_divergence/growth_ceiling_l984/mark_assignment|The page on marks and binary digits]]:
an assignment of marks at a density `delta` is equivalent to the floor
at that density.

## Reported forms of the floor

[[research/g2_divergence/growth_ceiling_l984/equivalent_forms|The page of equivalent forms lists statements that were posed as steps toward (LF) and are (LF) again]].
Each is a report with its argument there, and each argument was
checked line by line by that page's author; none has a tier.

- **A row that does not vanish at a small follower.** For a word w of
  N letters, a pair of integers `(a, b)` is a row when
  `a + b y = 0 (mod 2^N)` at every integer y that follows w. For a set
  I of consecutive integers, a row with `0 < |a + b y| < 2^N` on I
  exists if and only if no member of I follows w. So "every word with
  few even letters has such a row on the small integers" is (LF), in
  both directions. A second reader confirmed the statement by a proof
  of its own.
  [[research/kills_and_linear_floor/barriers|The page of barriers says what this closes]].
- **A descent on a least violation.** A K-violation is a pair
  `(n, t)` with `t > K (1 + b(n) + E_t(n))`. The statement that every
  least K-violation has a pair that does at least as well holds if and
  only if there is no K-violation. No second reader has read the
  argument.
  [[theory/g2_divergence/L13567_least_violation_suffix_and_matched_orbits/_index|L13567 (tier 0) describes a least K-violation, if there is one]].
- **A bound at the middle of a window.** For some `a, beta > 0` and
  every large h, no integer `n >= 1` has both `E_(2h)(n) <= a h` and
  `T^h(n) + 1 <= (3/2)^h 2^(beta h)`. That page calls it (EC) with the
  size read at the middle of the window in place of the start. No
  second reader has read the argument.
- **The last block of a window.** (LB): for some integers `D >= 2`
  and `m_0`, every `m >= m_0` and every `1 <= n < 2^m` have
  `E_m(T^((D-1) m)(n)) > floor(m/100) - e`, with e the number of even
  terms among the first `(D - 1) m`. It was posed as a condition on
  the last block alone, and it is (EC) of L13535 word for word, with
  the same D. A second reader judged that the statement stands.
- **A bound on backward paths.** A bound for the number of odd steps
  less a multiple of the number of even steps, on the stretches of
  orbits that end at v, by `kappa log_3 v + K` with
  `kappa < log 3/log(3/2) = 2.7095...`, is (LF). Two working texts
  derive it; no second reader has read either argument.
- **Bounds with a geometric saving.** Put `q = 1 + b(n) + E_t(n)`.
  For a quantity `Phi(n, t)` between `a^t/K_0^q` and `A^t`, a bound
  `Phi <= K^q lambda^t` with `lambda < a` is equivalent to (LF), and
  the direction from (LF) uses nothing about `Phi`. That page notes
  that clause (c) of L13565 is not of this kind. No second reader has
  read the argument.

## Statements that imply the floor

- **An admissible slope.**
  [[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|Clause (b) of L13535 (tier 0)]]:
  if a real `A >= 0` is admissible in the sense of L13523, then (LF)
  holds with `c = min(1/(1 + A), 1 - 1/alpha)`.
  [[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|By clause (a) of L13523 (tier 0) an admissible slope `a <= 7/3` gives L527]].
- **A linear loss on chains of runs.** The hypothesis is that of
  [[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 (tier 0), which derives L527 from it]]:
  for every `eps > 0`, the constant in the chain inequality of L1452 is
  at most `A k + B` for a chain of k hops, with A and B that depend
  only on eps.
  [[theory/g1_tower/L15003_linear_loss_implies_linear_floor/_index|By clause (a) of L15003 (tier 0) this hypothesis at one `eps < 1/alpha`, with slope A, gives (LF_c)]]
  with `c = (1 - eps alpha)/(max(A, alpha) - 2 (alpha - 1) eps)`. By
  its clause (c), when `max(A, alpha) < (1 - eps) alpha/(alpha - 1)`,
  it gives (LF_c) for some `c > c_0`, which need not be that constant.
  The hypothesis is not proved for any `eps < 1/alpha` and any slope.
- **The game bound.**
  [[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|L13506 (tier 0)]]:
  a bound `M_k <= A^(k+1)` for the largest state of a game with k paid
  moves gives a linear floor, by clause (c), and by clause (d) it is
  equivalent to power decay at the integers of the transform of one
  self-similar measure. None of this is proved.
  [[research/g2_divergence/growth_ceiling_l984/finite_game_and_transform|The page on the game records that the bound is at least as strong as the explicit form of L984 and that no converse is known]].
  [[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_index|By L13516 (tier 0) the game bound implies a hypothesis (T) on the single ratio `2/3`, which gives a floor of the order of `sqrt(t)`; its card records that the converse is not known]].
- **A statement on blocks of steps (reported).** (Block): every
  `n >= 1` has at least `K = 1 + b(n)` even terms among its first `5K`
  terms.
  [[research/g2_divergence/growth_ceiling_l984/gap_counts|The page on lower bounds for the number of gaps lists it among four statements without a proof file]]:
  (LF_c) with `c = 2/5` and `B = 1` gives (Block), and (Block) gives
  (LF_c) with `c = 1/30` and `B = 1/6`; the source does not get it
  from (LF) with a small c. It was not derived or recomputed for that
  page, which says that a second reader of a later text found both
  implications correct. By the report at `2/5` above, the first of
  the two forms contains the conjecture.

## Stronger than the floor

**The floor for rationals.** (RF_c): there is B with
`E_t(x) >= c t - B (1 + log2 H(x))` for every positive rational x with
odd denominator and every t.
[[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|The page of rational controls states it and notes that its case of the integers gives (LF_c) with the same B]].
By L13553 (b) it fails for every `c > c_0`. That page says that the
corpus has no proof of (RF_c) for any `c > 0`, and that at `c_0` and
below no control is known: no family of positive rationals on which it
fails. The page of open statements has what is on file on each side.

## The kills in other words (reported)

Three statements that were posed as steps toward a kill are the kill
again. The first two are reports on the page of equivalent forms,
with their arguments.

- **L526.** Let G be a set of positive integers that contains 1 and
  whose members all have orbits that reach 1. "Every cycle of T on the
  positive integers is reached from a member of G" holds if and only
  if L526 holds. A second reader confirmed the argument by a proof of
  its own. That page has three more forms, by a descent, by a depth
  and by a return map, which no second reader has read.
- **L528.** "Every start whose orbit tends to infinity with pd terms
  of bounded depth beyond every index is met by a positive start with
  a larger multiplier" holds if and only if L528 holds, by a least
  value of the completion `Phi` of
  [[theory/g1_tower/L3907_proper_completion_clock_spectrum/_index|L3907 (tier 0)]].
  The bound on the depth is used only to keep the second start in the
  same set; without it the statement is L529. Two working texts derive
  it; the reader charged to check them did not check this argument.
- **L529.** By the report on the floor at `c_0`, L529 holds if and
  only if every orbit has `max over t <= T of x_t <= C(n) (T + 1)^A`
  for some `A < 20/19` and every T:
  [[theory/g2_divergence/L980_divergent_occupation_exponent/_index|by clause (c) of L980 (tier 0) a divergent orbit has running maximum above `((T + 1)/10)^(20/19)`]].

## Outside mathematics, given a count of exceptional starts

Two claims reduce a target to a count of exceptional starts, and
neither count is proved:
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523 (tier 0) gives L527 from a power saving in one count]],
and
[[theory/g2_divergence/L13524_finite_horizon_criterion/_index|L13524 (tier 0) gives the conjecture from a second count, on a preprint that its statement names]].
[[research/spine_potential/reaching_one_iff_kills_l315/outside_surveys_given_start_counts|A page records two surveys of outside mathematics that asked what would help once such a count is granted]].
Neither found a result or a method that helps finish the conjecture
or one of L526, L527 and L528 with a count granted, and neither found
one that helps prove a count. The page lists the nearest misses by
claim, each with the reason it fails. It says that a survey is a
reading and not a proof that nothing useful exists, and says how far
each item was read.

## The searches behind "open" and "on file"

The standing of each claim was read from its card. The statements "no
implication is on file" and "no control is known" above are those of
the pages cited beside them. They were checked again by a search of
the research pages, the theory pages and the problem pages, by fixed
strings, without regard to case: `1 - log_3 2`, `c < c_0`,
`below c_0`, `rational floor` and `EXC(`. What was read:

- every matching line of the first three. They are on the cards of
  L13553, L13555, L13564 and L984, on six pages of the growth-ceiling
  folder, on one page of controls for L526, on one lead on cycles
  where the constant is the limit of another quantity, and on one
  page where `C_0` is another constant;
- the matching lines of `rational floor` on the cards of L13553 and
  L13560 and on the page of rational controls; the other pages with
  those words were not read;
- of the pages with `EXC(`, the page on excursion bounds and the
  statement of L8951.

None of these has an implication from (LF_c) with `c < c_0` to a kill,
a proof of EXC at an exponent, or a proof or a refutation of (RF_c) at
a constant `c <= c_0`. The library was not searched, and no search of
the literature was run for this page.
