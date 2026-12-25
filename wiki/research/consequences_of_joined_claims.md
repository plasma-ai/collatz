---
name: research/consequences_of_joined_claims
title: Statements that follow by joining claims on file
desc: |
  For c_0 + 2^(-42) <= c <= 1/2 the linear floor at c
  is equivalent to reaching 1 in logarithmic time from every
  start. L12613 would give L984. A power saving for E_(9/4,32)
  would give the floor at 10/33. The bound on odd-step counts
  and four cycle exclusions lose a hypothesis. The summable
  boundary and a count with a clock are each equivalent to
  the conjecture. These deductions carry no verification tier.
tags: []
sources: []
created: 2026-12-24T06:33:22Z
updated: 2026-12-24T11:12:54Z
---

# Statements that follow by joining claims on file

[[research/_index|..]]

***

**This page derives statements that follow when claims on file in
different areas are joined. Each derivation is short and uses the
claims as their statement fields give them. None proves a linear
floor with a positive coefficient or settles the conjecture.**

**Standing.** These deductions carry no verification tier.
A statement that joins author-recorded claims is
author-recorded, and it keeps every hypothesis and every import of
the claims it joins. Each section names the claims it uses with the
tier of each, and says what was on file. A sentence that says a
statement is not on file rests on a search of 2026-12-24, run from
the repository root with `git grep -lF` over `wiki/lemmas.md`,
`wiki/research/*.md`, `wiki/theory/*.md` and `library/*.md`. A search
for two claims lists the pages that name both. The ledger names
every claim and is not counted, and neither are this page and the
row that the index of the research root copies from it.

**Conventions.** T is the shortcut map on the positive integers:
`T(x) = x/2` for even x and `(3x + 1)/2` for odd x. `E_t(n)` is the
number of even terms among `n, T(n), ..., T^(t-1)(n)`, and
`O_t(n) = t - E_t(n)`. `b(n)` is the bit length of n,
`alpha = log2 3` and `c_0 = 1 - 1/alpha = 1 - log_3 2`. For a real
`c >= 0`, `(LF_c)` is the linear floor: there is `B >= 0` with
`E_t(n) >= c t - B (1 + b(n))` for every `n >= 1` and `t >= 0`.

## Equivalent linear floors between c_0 + 2^(-42) and 1/2

[[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|L13553 (tier 0) states what a floor with a constant above `c_0` gives: no divergent orbit, a bound for the least odd element of every cycle, and a linear time to enter a cycle]].
[[theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_index|The first sentence of L14485 (tier 0) records a computation: every start below `2^40` reaches 1]].
Together they imply that all floors in the closed interval
`[c_0 + 2^(-42), 1/2]` are equivalent.

Let (FT) mean that there exists `C >= 0` such that, for every `n >= 1`
and every integer `t >= C (1 + b(n))`, `T^t(n)` is 1 or 2.

**Statement.** For every real c with `c_0 + 2^(-42) <= c <= 1/2`,
`(LF_c)` holds if and only if (FT) holds. So the statements `(LF_c)`
for these c are equivalent to one another and to `(LF_(1/2))`. Let
`c_*` be the supremum of the `c >= 0` for which `(LF_c)` holds. Then
`c_* <= c_0 + 2^(-42)` or `c_* = 1/2`.

**Derivation.** Fix c in the range and put `delta = c - c_0`, so that
`1 - c = 1/alpha - delta`. The number of clause (a2) of L13553 is

    gamma = 1/(1 - c) - alpha = alpha^2 delta / (1 - alpha delta).

Since `0 < 1 - alpha delta <= 1`, `gamma >= alpha^2 delta`. Now
`3^12 > 2^19` gives `alpha > 19/12`, and `(19/12)^2 = 361/144 > 5/2`,
so `gamma > (5/2) 2^(-42) > 2^(-41)`. Since `e^2 < 8`, `ln 2 > 2/3`,
and `2^gamma - 1 > gamma ln 2 > (2/3) 2^(-41)`. So

    1/(3 (2^gamma - 1)) < 2^40.

Assume `(LF_c)`. Clause (a1) of L13553 gives that every orbit enters
a cycle. A cycle holds an odd element, since T halves an even
element. Clause (a2) puts the least odd element of every cycle at or
below `1/(3 (2^gamma - 1))`, so below `2^40`. By L14485 this element
reaches 1, and the cycle is the orbit of each of its elements, so the
cycle is `{1, 2}`. Clause (a3) gives C such that the orbit of n is in
a cycle from some time `t <= C (1 + b(n))` on. That is (FT).

Assume (FT), and let tau be the least integer with
`tau >= C (1 + b(n))`. From the time tau on the orbit alternates
between 1 and 2, so at least `(t - tau - 1)/2` of the terms at the
times `tau, ..., t - 1` are even. Since `tau < C (1 + b(n)) + 1`,

    E_t(n) >= (t - tau - 1)/2 >= t/2 - ((C + 2)/2) (1 + b(n))

for `t >= tau`, and for `t < tau` the right side is negative. This is
`(LF_(1/2))` with `B = (C + 2)/2`, and `(LF_(1/2))` gives `(LF_c)`
with the same B for every `c <= 1/2`.

For the last sentence of the statement, suppose
`c_* > c_0 + 2^(-42)`. A floor with one constant gives the floor with
every smaller constant, so `(LF_c)` holds for some c above
`c_0 + 2^(-42)`, and L13553 (a) puts this c at or below `1/2`. Then
(FT) holds, so `(LF_(1/2))` holds, and L13553 (a) allows no constant
above `1/2`. So `c_* = 1/2`.

**With another verified range.** The derivation uses `2^40` only as
a range in which every start reaches 1. If every start below `2^m`
reaches 1, the same lines give the statement from the constant
`c_0 + 2^(-m-2)` up. Under the hypotheses (H68) and (H71) that
[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (tier 0) names for the published computations below `2^68` and `2^71`]],
the constants are `c_0 + 2^(-70)` and `c_0 + 2^(-73)`.

**In analytic form.**
[[theory/g2_divergence/L13721_shmerkin_four_thirds_transition_fourier_equivalence_and_cubic_log_squares/_index|Clause (c) of L13721 (tier 0) defines a power series `D_theta(z)` for `0 < theta < 1/2` and proves that it continues meromorphically across `z = 1` if and only if `c_* > theta`]].
With the statement above, for every theta with
`c_0 + 2^(-42) <= theta < 1/2` the series `D_theta` continues across
`z = 1` if and only if (FT) holds. So it continues for one such theta
exactly when it continues for all of them.

**What it does not give.** No floor with a positive coefficient
is proved. (FT) bounds the time to reach 1 by a linear function of
the bit length. Nothing here derives (FT) or a positive floor from
the conjecture. For `c_0 < c < c_0 + 2^(-42)`
the page adds nothing to L13553 (a), and for `c <= c_0` it says
nothing.

**What was on file.**
[[research/g2_divergence/growth_ceiling_l984/floor_by_constant|The page on the floor at named constants reports the implication from the floor to the conjecture at `c = 2/5`, by a descent below 6, and does not claim a converse]].
The card of L13553 has the case `c = 1/2`. No page names both L13553
and L14485. The two research pages that name both L13553 and
[[theory/g0_cycles/L13745_nonlocal_phase_cycle_floor_14271_and_den_upgrade/_index|L13745 (tier 0), whose clause (a) checks every start up to `23 * 2^20`]],
are maps of the open statements, and neither joins the two claims.

## Two open statements that would give a floor

Two claims on file already derive a linear floor from an open
statement that also gives L527.
[[theory/g1_tower/L13772_weighted_deep_run_bound_and_tower_share/_index|Clause (3) of L13772 (tier 0) derives both from its bound (U) on the depths of runs, conditional on the published theorem it names]],
and
[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|clause (b) of L13535 (tier 0) derives the floor with the constant `min(1/(1 + A), c_0)` from an admissible slope A]].
This section adds a third open statement, whose card derives L527
from it and which gives a floor of a weaker form, and it adds a
constant for the second.

### The depth bound of L12613

[[theory/g1_tower/coherent_carry/L12616_equivalent_depth_payments/_index|L12616 (tier 0) proves that three universal bounds are equivalent, with different constants, and that each excludes the orbits whose pd checkpoint depths tend to infinity]].
Its bound (i) is the open claim
[[theory/g1_tower/coherent_carry/L12613_original_height_odd_bill/_index|L12613, which asserts that bound and whose card derives L527 from it]].
Its bound (ii) is the simplest to use. Let `x_n` be the orbit of an
odd `M < 2^B`, `d_n = v_2(x_n + 1)` and `D(N)` the sum of `d_n` over
`n < N`. Bound (ii) says: there are a constant C and a function G
with `D(N) <= C N + G(B)` for every such M, B and `N >= 0`. Write
`E_N` and `O_N` for the numbers of even and of odd terms among
`x_0, ..., x_(N-1)`.

**Statement.** (1) For every odd M and every `N >= 0`,
`O_N^2 <= 2 (E_N + 1) D(N)`. (2) If bound (ii) holds with `C >= 1`
and G, then for every odd `M < 2^B` and every `N >= 0`,

    E_N >= N/(16 C) - 1 - G(B)/(16 C^2).

(3) So L12613 implies
[[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984, the open claim that no orbit has `limsup O_t/t = 1`]],
with `limsup O_t/t <= 1 - 1/(16 C)` for every start.

**Derivation.** For odd x, `T(x) + 1 = 3 (x + 1)/2`, so an odd term
lowers `v_2(x + 1)` by one, and a term is even exactly when this
valuation is 0. Hence along a maximal block of consecutive odd terms
the numbers `d_n` fall by one at each step and end at 1. If j terms
of a block lie before the time N, their `d_n` are at least
`j, j - 1, ..., 1`, with sum at least `j^2/2`. Every block that
starts before N, except perhaps the last, is followed by an even
term before N, so there are at most `E_N + 1` such blocks. Let
`j_1, ..., j_r` be their numbers of terms before N. Then
`O_N = j_1 + ... + j_r`, and by the Cauchy-Schwarz inequality

    O_N^2 <= r (j_1^2 + ... + j_r^2) <= 2 (E_N + 1) D(N).

This is (1). For (2), write `E = E_N` and `G = G(B)`. If `E >= N/2`
the bound holds, since `C >= 1`. Otherwise `O_N > N/2`, and (1) with
bound (ii) gives `N^2/4 < 2 (E + 1) (C N + G)`. If `G <= C N` this
gives `E + 1 > N/(16 C)`. If `G > C N` then `N/(16 C) < G/(16 C^2)`,
and the bound holds because `E >= 0`. A bound (ii) with a constant
below 1 holds with the constant 1 too. For (3), fix an odd start M:
(2) gives `O_N <= (1 - 1/(16 C)) N + 1 + G(B)/(16 C^2)`. An even
start reaches its odd part by even steps only, which leave the upper
limit of `O_t/t` unchanged. L12616 gives (ii) from L12613.

**Scope.** The error in (2) may depend arbitrarily on the bit
length. When G grows at most linearly this gives `(LF_c)` with
`c = 1/(16 C)`. The argument supplies neither that growth bound
nor a derivation of (ii) from an unspecified positive floor.

**What was on file.** The statement of L12616 names one consequence
of its bounds, the exclusion of the orbits whose pd checkpoint depths
tend to infinity, and the card of L12613 names L527. The only page
that names L984 together with L12613 or L12616 is the frontier map,
in separate entries. That the depth of a run of odd terms is its
length is on file, in the conventions of L13772.

### A power saving for E_(9/4,32)

[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|Clause (d) of L13523 (tier 0) proves that a power saving for the count `E_(9/4,32)` makes the slope `23/10` admissible, and so gives L527]].
Clause (b) of L13535 then gives the floor with the constant
`min(1/(1 + 23/10), c_0)`. Since `2^33 < 3^23`, `log_3 2 < 23/33`
and `c_0 > 10/33`. So a power saving for `E_(9/4,32)` gives
`(LF_(10/33))`.

This floor has two consequences beside L527. It gives L984, with
`limsup O_t/t <= 23/33`. It also excludes every orbit whose parity
word is a concatenation of the blocks `1101110` and `1110110`: such
an orbit has `E_(7j) = 2j` for every j, and `(10/33) 7j - 2j = 4j/33`
is unbounded. The last section lists several forms of this
exclusion. The power saving is an open count, and nothing here
bounds it.

**What was on file.** Clause (d) of L13523 names L527 alone. No other
page holds the string `10/33`.
[[research/g2_divergence/growth_ceiling_l984/floor_by_constant|The page on the floor at named constants reports that a constant above `2/7` excludes these words]].

## Odd-step counts are sparse with no outside computation

Call K an odd-step count when some cycle of T other than `{1, 2}`
has exactly K odd points.
[[theory/g0_cycles/L13497_odd_step_count_sparsity/_index|L13497 (tier 0) bounds the odd-step counts in an interval of length H by `1 + 180^(10/143) H^(133/143)`, under the hypothesis that every start below `2^68` reaches 1]].
The hypothesis enters its proof at one line, through
[[theory/g0_cycles/L13496_collective_cycle_margin/_index|the bound `1/4` of L13496 (tier 1) for the sum of the margins `eta_C = n - K alpha` over all nontrivial cycles]].
[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|Clause (1a) of L13628 (tier 0) bounds the same sum below 1 with no outside computation, using its own check of the starts below `2^24`]].

**Statement.** With no hypothesis on a computation outside the
corpus, for every real a and every real `H > 0` the interval
`[a, a + H]` holds at most

    1 + 720^(10/143) H^(133/143) < 1 + (8/5) H^(133/143)

odd-step counts. So the odd-step counts have natural density zero.

**Derivation.** The case `s <= 1` is immediate. Otherwise follow
section 2 of the proof of L13497 with the sum of the margins
below 1 in place of `1/4`. For each distinct odd count in the
interval choose one cycle. Write `K_1 < ... < K_s` for the counts,
`d_i = K_(i+1) - K_i` for their gaps and `n_i` for the corresponding
least periods. Each margin is positive by
[[theory/g0_cycles/L3_cycle_product_identity/_index|clause (ii) of L3 (tier 0), which gives `2^n > 3^K` on every positive cycle]].
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1) supplies the measure `|d alpha - p| > 1/(360 d^(133/10))` for each gap]],
and each margin enters at most two of the differences, so

    sum over i of 1/(360 d_i^(133/10)) < 2 (sum of the margins) < 2.

The sum of `d_i^(-133/10)` is therefore below 720. Jensen's
inequality, as in that proof, gives
`(s - 1)^(143/10) < 720 H^(133/10)`. Last, `8^14 > 720 * 5^14`, so
`(8/5)^(143/10) > (8/5)^14 > 720`.

**What it does not give.** The constant is larger than the `180` of
L13497, which stays the better bound under its hypothesis. The
statement inherits the standing of L13628 (1a) and of L328, whose
measure rests on a published proposition. It excludes no odd-step
count.

**What was on file.** L13497 and the pages that cite it state the
bound under the verification below `2^68`. The one research page
that names both L13497 and L13628 reports them in one entry: L13497
under that verification, and L13628 as removing the hypothesis from
`n = ceil(K alpha)`. It does not carry the removal to the count of
L13497.

## The logarithmic hypothesis of four cycle claims

Four claims use the bound `A ln 2 - K ln 3 >= A^(-133/10)`
for a positive form. In two applications the arguments `(A,K)`
count the steps in half of the displayed word.
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|Clause (b) of L13505 (tier 0) proves `n ln 2 - K ln 3 > 2^(-53) K^(-25/6)` for all positive integers n and K with `n ln 2 > K ln 3`]].

**Statement.** For all integers `A >= K >= 64` with
`A ln 2 > K ln 3` we have `A ln 2 - K ln 3 > A^(-133/10)`.
Applied to the counts specified below, this gives the following
conclusions under the local inputs.

- [[theory/g0_cycles/L11669_conditional_single_loop_exclusion/_index|L11669 (tier 0): no word of its single-loop family is the word of a positive cycle]].
- [[theory/g0_cycles/L11672_christoffel_block_complexity/_index|L11672 (tier 0): in every coprime positive two-block Christoffel presentation of the primitive word of a nontrivial positive cycle, one multiplicity is 1 and the sum h of the two block lengths has `h > K log_3 2 - (133/10) log_3 A - log_3(4/3)`]].
- [[theory/g0_cycles/L11673_complementary_interval_exclusion/_index|L11673 (tier 0): no word of its three-block family is the word of a nontrivial positive cycle]].
- [[theory/g0_cycles/L11674_balanced_twisted_family_exclusion/_index|L11674 (tier 0): no word of its balanced twisted family is the word of a nontrivial positive cycle]].

**Derivation.** `133/10 - 25/6 = 137/15`, and for `K >= 64 = 2^6`,
`K^(137/15) >= 2^(274/5) > 2^53`. So
`2^(-53) K^(-25/6) > K^(-133/10) >= A^(-133/10)`, the last step
because `A >= K`. L13505 (b) with `n = A` gives the estimate.
The least period of a nontrivial positive cycle has at least
12276 odd steps by L13628 (1a). Every site exceeds `2^40` by
L14485 and the halving at `2^40`.

- In L11672 use the original primitive word. In L11673 the
  counts are `(3s+5p,2(s+p))`. The letter 3 occurs p times,
  always in the second position of a block. A repetition
  factor therefore divides both `s+p` and p, so it is 1.
- In L11669 use `(A,K) = (2u+v+w+28,u+v+w+14)`. In L11674 use
  `(A,K) = (11+21s+25p,6+12s+16p)`. These are the arguments
  `(R,t)` in the two proofs. The displayed word has counts
  `(2R,2t)`, so a candidate cycle has `t >= 6138`. The cycle
  product gives `2^R > 3^t`. Apply the estimate directly to
  `(R,t)`. Dividing a bound on the doubled form by two would
  lose a factor. The size bound on the least site also gives
  `R/t <= log2(3 + 1/330750) < 8/5` by taking fifth powers.
  Thus the thresholds 200 and 818 and the extra ratio
  condition in L11674 all hold.

**The same hypothesis elsewhere.**
[[theory/g0_cycles/L11689_conditional_narrow_strip_tail/_index|L11689 (tier 0) proves that no positive primitive cycle has `K >= 2^7672`, `Omega < 11/10` for the width `Omega` that the claim defines, and the same logarithmic bound]].
With the statement above, every positive primitive cycle with
`K >= 2^7672` has `Omega >= 11/10`.

**Scope.** This derivation uses L13505 (b), an author-recorded
estimate. The cited claims also describe the route through Rhin's
published bound. Each conclusion concerns only the stated family.

**What was on file.** Each of the four cards states the estimate as
an explicit hypothesis. No page other than the area index names
L13505 together with any of the four.

## The summable boundary and the conjecture

Let B be the set of starts that never reach 1, and SB the condition
that the sum over `j >= 1` of `2^(-j) V(2^j)` is finite, where `V(X)`
counts the `n < X` with exactly one of n and `n + 1` in B.
[[research/spine_potential/adjacent_pair_trace/pair_kernel|The page on the pair kernel derives that under SB the set B has natural density 0 or 1, and that the density is 0 by L715; it reaches the equivalence of SB with the conjecture only with an outside corollary, that B is empty or has positive lower density]].
A claim on file supplies that premise.
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133 (tier 0) proves that every nonempty set B of positive integers with `x in B` exactly when `T(x) in B` has a natural density, and that the density is at least `c/(2 min B)` for an absolute `c > 0`]].

**Statement.** SB holds if and only if every start reaches 1. The
claims used are L14133 (tier 0) and
[[theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715 (tier 2), which gives the starts that reach 1 a positive lower density]],
with the author-recorded statement of that page.

**Derivation.** A start reaches 1 exactly when its image under T
does, so B meets the condition of L14133. Under SB the page gives B
density 0, and L14133 gives a nonempty B positive density. So B is
empty. Conversely, if B is empty then `V` is zero.

**What it does not give.** SB is not proved. The equivalence shows
that SB is not weaker than the conjecture.

**What was on file.** The page on the pair kernel states the
equivalence as conditional on the outside corollary, and does not
name L14133.
[[research/kills_and_linear_floor/open_statements|The entry on SB in the list of open statements reports that conditional form, and points to this page for the form without the premise]].
No other page names L14133 together with the summable boundary.

## A count with a clock that is equivalent to the conjecture

Let `t_1(x)` be the first time `t >= 0` with `T^t(x) = 1`, infinite
if there is none, and `gamma = 1 - alpha/2`.
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|The last sentence of L14131 (tier 0) says that for every fixed `c > 1/gamma`, and `c = 5` is one, all but `o(X)` of the starts `x <= X` that reach 1 have `t_1(x) <= c log2 X`]].

**Statement.** Fix a real `c > 1/gamma`, and let `N_c(X)` be the
number of `x <= X` with `t_1(x) > c log2 X`. The following are
equivalent: every start reaches 1; `N_c(X) = o(X)`; and the lower
limit of `N_c(X)/X` is 0.

**Derivation.** If every start reaches 1, L14131 gives
`N_c(X) = o(X)`, which gives the lower limit 0. If some start never
reaches 1, the set B of such starts is nonempty and meets the
condition of L14133, so it has a positive density d. Every element
of B has `t_1` infinite, so `N_c(X) >= (d - o(1)) X` and the lower
limit is at least d.

**What it does not give.** No bound for `N_c(X)` is proved. The
statement is the criterion "the starts that reach 1 have density 1"
with a clock added.

**What was on file.**
[[theory/models_computation/tao_power_rate/L13757_universal_odd_class_collatz_reduction_and_exact_ternary_lp/_index|Clause (a3) of L13757 (tier 0) states a clocked equivalence of this kind on the Syracuse clock and inside an eligible class, conditional on a per-head bound and on a second claim]].
The card of L14133 notes that a start that misses 1 gives a component
of positive density that misses 1, which is the criterion without
the clock. The claim cards that name both L14131
and L14133 list them among their dependencies and do not state the
equivalence.

## The two stopping times agree up to 1538

For `n > 1` let `sigma(n)` be the least `j >= 1` with `T^j(n) < n`,
and `chi(n)` the least `j >= 1` with `3^(a_j) < 2^j`, where `a_j`
counts the odd steps among the first j.
[[theory/models_computation/L22_sigma_chi_agreement/_index|L22 (tier 1) proves `sigma(n) = chi(n)` for every `n > 1` with `chi(n) <= 30`]].
[[theory/models_computation/L8428_first_crossing_size_bound/_index|L8428 (tier 0) proves that the first prefix whose multiplier `3^K/2^N` is below 1 strictly lowers the start whenever `K <= 970`]].

**Statement.** For every `n > 1` with `chi(n) <= 1538`,
`sigma(n) = chi(n)`.

**Derivation.** `T^j(n) >= 3^(a_j) n / 2^j`, and a power of 3 equals
a power of 2 only at 1, so `T^j(n) > n` for `1 <= j < chi(n)`. Hence
`sigma(n) >= chi(n)` always. Let `N = chi(n)` and `K = a_N`. The step
N is even, since an odd step raises the multiplier. So
`2^(N-1) <= 3^K < 2^N`. If `N <= 1538` then `3^K < 2^1538 < 3^971`,
so `K <= 970`, and L8428 gives `T^N(n) < n`, that is
`sigma(n) <= N`. The range is the whole of what `K <= 970` covers:
`3^970 < 2^1538`, and any first crossing with `K = 971` has
`N = 1539`.

**Comparison.** The independent calculation here has the standing
of L8428, tier 0. The tier 1 result L22 covers `chi(n) <= 30`.
[[../library/terras_1976_stopping_time_problem/_index|Terras (1976)]]
reports agreement through coefficient time 2592 after Table C
on pages 251–252, in the notation described in L22. This
deduction does not use that computation.

**What was on file.** L8428 states its bound in K. No page of theory
or research states the agreement for `chi(n) <= 1538`, and the only
page that names both L8428 and the folder of L22 is the area index.

## Open claims that assert one statement

Two statements on words made of blocks are each on file under
several open claims. Each card asserts the statement itself, or a
form that the card says is equivalent to it. The other forms differ
from card to card and belong to each card.

No positive integer has a shortcut parity word in the set of infinite
concatenations of `110` and `101`:

- [[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960, which adds that the start is one ordinary positive integer]].
- [[theory/models_computation/L9577_native_nine_eighths_exclusion/_index|L9577, the bare statement]].
- [[theory/models_computation/source_elimination/L10019_nine_eighths_block_exclusion/_index|L10019, which states it first for the partial recurrence `8 h_next = 9 h + epsilon`]].
- [[theory/models_computation/source_elimination/L10059_short_block_survivors/_index|L10059, including the stopping formulation]].

No positive integer has a shortcut parity word in the set of infinite
concatenations of `1101110` and `1110110`:

- [[theory/models_computation/L9252_binary_block_positive_exclusion/_index|L9252, the bare statement]].
- [[theory/models_computation/L9568_binary_macro_exclusion/_index|L9568, with the least source of a prefix of j blocks]].
- [[theory/g2_divergence/L4792_ordinary_binary_macro_exclusion/_index|L4792, the bare statement]].
- [[theory/g2_divergence/L9400_binary_macro_ordinary_exclusion/_index|L9400, with the guarded maps `G0` and `G1`]].
- [[theory/models_computation/source_elimination/L10012_binary_block_exclusion/_index|L10012, which states it first for a partial map on a class modulo 115]].
- [[theory/models_computation/source_elimination/L10054_binary_ceiling_survivors/_index|L10054, with the map `v -> ceil(243 v/128)`]].
- [[theory/models_computation/burst_compression/L9949_binary_macro_integer_exclusion/_index|L9949, the word exclusion]].
- [[theory/spine_potential/L10492_ge_binary_orbit_exclusion/_index|L10492, the same exclusion]].
- [[theory/models_computation/L9497_binary_block_integer_exclusion/_index|L9497, with the orbit halted at 1]].

The halting rule makes no difference here. Each of the two
seven-letter blocks increases the initial value by a factor
greater than `243/128`. An infinite concatenation therefore
cannot enter the two-cycle. The lists give examples of the
same statements. Each conclusion retains the equivalences
specified on its card.

## What this page does not give

No statement on this page proves or weakens L526, L527 or L528. The
first two sections say what open statements would give. The sections
on cycles remove hypotheses from bounds and from exclusions of
families; they exclude no cycle outside those families. The two
equivalences with the conjecture replace it by statements that are
not known to be easier. These deductions carry no verification tier.
