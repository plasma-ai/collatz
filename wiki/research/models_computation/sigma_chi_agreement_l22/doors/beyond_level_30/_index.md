---
name: research/models_computation/sigma_chi_agreement_l22/doors/beyond_level_30
desc: |
  Dormant door: past the chi <= 30 boundary. Two distinct
  continuations — a larger bounded range (published to chi <= 2592
  by Terras 1976, proved to 5754 at author standing by L6003;
  raising this audit's K adds a per-class certificate, not range)
  and Terras's coefficient stopping conjecture (open; per-class
  audits cannot reach it — infinitely many classes — and it would
  imply no nontrivial positive cycles but is not known to imply
  convergence).
tags: []
sources: []
status: dormant
created: 2026-07-23T17:00:00Z
updated: 2026-12-04T02:53:16Z
---

# research/models_computation/sigma_chi_agreement_l22/doors/beyond_level_30

[[research/models_computation/sigma_chi_agreement_l22/doors/_index|..]]

***

**Dormant** (the bounded range already passes K = 30 in the
literature and in L6003, and no consumer needs this audit's
per-class certificate beyond it; the unbounded statement needs an
idea no one has).

**Continuation 1: a larger bounded range.**
[[../library/terras_1976_stopping_time_problem/_index|Terras 1976
concludes sigma = chi for every n >= 2 with chi(n) <= 2592 (the
paragraph after his Table C, notation swapped)]], from his Mini-Max
theorem's per-level thresholds (one extremal class per level:
Theorem 2.6, Corollary 2.8, Theorem 2.10, Table C) and the machine
tabulation of 3 <= n <= 250,000 that his paper reports.
[[theory/models_computation/pair_trace/L6003_first_dip_agreement_5754/_index|L6003
proves the agreement through chi <= 5754 at author standing from
L6002's maximal first-dip carry]]. The claim's audit re-runs at any
K, but its class count grows by roughly x2.5 per dip level (about
1.17 million at K = 30; about 1.23 billion over 26 dip levels at
K = 40, roughly a thousand times the K = 30 audit). That is the cost
of this per-class method, not of the range, which the extremal-class
method reaches with one class per level. Raising K here would add an
exact, retained, re-runnable per-class certificate for a range that
the literature supports with 1970s computation and L6003 supports at
author standing. An independent review of L6003 is the route to a
reviewed larger range. Until a consumer needs the per-class
certificate, the exact figure 1,166,059 at K = 30 is the recorded
state.

**Continuation 2: the full conjecture.** The unbounded statement —
sigma(n) = chi(n) for every n > 1 with chi(n) defined — is
Terras's coefficient stopping conjecture (his Conjecture 2.9), open.
The per-class method of the claim cannot reach it: there are
infinitely many first-dip
classes, and the audit's strength (exact margins at every class)
is precisely what fails to generalize — the per-level minimum
margins are large at high levels (24,159,191,040 at j = 29), though
not monotone in j, but no proof that they stay positive at ALL
levels is known, and a single
future class with rho_p >= n_min d_p would break the equality
there. What a proof needs is a lower bound on n_min d_p - rho_p
uniform in the class, which current technology does not give. The
conjecture would imply no nontrivial positive cycles and is not
known to imply convergence — it does not by itself exclude
divergent orbits. The per-level minimum margins the audit computes
at all 19 levels (four of them pinned in the claim's evidence) are
the natural calibration set for any candidate uniform bound.

## A reported split of the full conjecture

The full conjecture of continuation 2 says that `sigma(n) = chi(n)`
for every `n > 1` with `chi(n)` finite. Here T is the shortcut map,
`chi(n)` is the coefficient stopping time, the least `k >= 1` with
`3^a < 2^k` where a is the number of odd steps among the first k, and
`sigma(n)` is the stopping time.
[[theory/models_computation/L22_sigma_chi_agreement/_proof|Step 1 of the proof of L22 gives `sigma(n) >= chi(n)` whenever `chi(n)` is defined]].
So the conjecture says the same as this statement, called (CST) below:
`T^chi(n)(n) < n` for every `n >= 2` with `chi(n)` finite. This section
reports three things: a split of (CST) into the cycle statement L526
and a second statement, a bound for a failure of (CST) above `2^71`,
and a census in the maps `3x + q`.

**Definitions.** An integer `n >= 2` with `chi(n)` finite is a
**near-return** when `T^chi(n)(n) >= n`, and its **level** is
`chi(n)`. A near-return is a **shadow** when `T^chi(n)(n)` is a
periodic point of T, and **free** when it is not. So (CST) says that
there is no near-return.

**The split.** (CST) holds if and only if
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526 holds, that is every positive periodic point of T is 1 or 2]],
and there is no free near-return.

*Argument.* Suppose (CST). There is no near-return, so there is no
free one. Let x be the least element of a cycle of T other than
`{1, 2}`, with p elements, K of them odd.
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3 (ii) gives `2^p > 3^K` for a cycle in the positive integers]],
so `chi(x) <= p` is finite. Every iterate of x lies in the cycle, so
`T^chi(x)(x) >= x`, and `x >= 3`. So x is a near-return, which (CST)
forbids. Hence L526 holds.

Conversely, suppose L526 and that there is no free near-return. Let n
be a near-return. It is a shadow, so `y = T^chi(n)(n)` is a periodic
point, and `y` is 1 or 2 by L526. But `y >= n >= 2`, so `y = n = 2`.
That cannot be: `chi(2) = 1` and `T(2) = 1 < 2`. So there is no
near-return. ∎

**What the split says.** The part of (CST) that concerns cycles is
L526 itself. The other part concerns orbits that do not close, and
[[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315 derives the conjecture from L526 and two statements on divergent orbits]],
with no use of it. So the second part of (CST) is not needed for the
conjecture. In the other direction,
[[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|L6001 shows that `chi` is finite everywhere exactly when no orbit tends to infinity]];
so (CST) and the absence of such orbits together give every `n >= 2` a
smaller iterate, which is the conjecture.

**A near-return in terms of its word.** Let n have `chi(n) = k`, with a
odd steps among the first k, at the steps `j_1 < ... < j_a` counted
from 0. In the notation of
[[theory/models_computation/L21_fixed_level_obstruction/_index|L21, which gives the levels at which a first dip can occur]],
`T^k(n) = (3^a n + rho_k) / 2^k` with
`rho_k = sum_(i=1..a) 3^(a-i) 2^(j_i)`. So n is a near-return exactly
when `n <= x_v`, where

    x_v = rho_k / (2^k - 3^a)

is the rational fixed point of the word v of the first k parities. The
case `n = x_v` is `T^k(n) = n`, a periodic point. The term of the i-th
odd step in `rho_k / 2^k` is half of `3^(a-i) / 2^(k - j_i - 1)`, the
coefficient of the part of v after that step. That coefficient is
`3^a / 2^k`, which is below 1, divided by the coefficient of the first
`j_i + 1` letters. The last letter of v is even, by L21 (ii), so these
are fewer than k letters, and their coefficient is above 1 because the
dip at k is the first. So each term is below 1/2, and
`rho_k / 2^k < a/2 <= k/2`. Hence a near-return satisfies

    1 - 3^a / 2^k < k / (2n).                                       (1)

**The bound above `2^71`.** A near-return has `a >= 1`, since an even
n has `chi(n) = 1` and `T(n) < n`. Then `k = ceil(a theta)`, with
`theta = log_2 3`, by L21 (ii). Put
`delta(a) = ceil(a theta) - a theta`, so that
`1 - 3^a / 2^k = 1 - 2^(-delta(a))`. For `n > 2^71`, (1) gives

    1 - 2^(-delta(a)) < ceil(a theta) / 2^72.                       (2)

The reported bound is that the least `a >= 1` with (2) is
`a = 72,057,431,991`, where `k = 114,208,327,604`. So a near-return
above `2^71` has at least 72,057,431,991 odd steps among its first
`chi(n)` steps. The bound says nothing of a near-return at or below
`2^71`: that every start below `2^71` reaches 1 does not make those
starts satisfy (CST).

Where the bound comes from: an earlier computation tested (2) on the
denominators of the upper convergents and intermediate fractions of
`theta` only, and this a is the first of them at which (2) holds. The
write-up does not say why no other a below it can satisfy (2).
[[theory/g0_cycles/L46_records_are_rungs/_index|L46 (T6) carries a test of the form `delta(a) > a eps` from those denominators to every a below a bound]],
and its (T7) has the same number as the least count of odd elements
of a cycle other than `{1, 2}`, under the hypothesis that every
positive integer up to `2^68` or up to `2^71` reaches 1. Condition (2)
is not of the form of (T6) as it stands. To use (T6), each of those
denominators below the bound must fail (2) with some room, and the
write-up does not give that room.

**A census in the maps `3x + q`.** For `q >= 1` prime to 6 let
`T_q(x) = x/2` for even x and `T_q(x) = (3x + q)/2` for odd x. The
definitions above are read with `T_q` in the place of T. An earlier
computation took every `q <= 4000` prime to 6, which is 1,333 maps,
and every start `n <= 2000 q` prime to q. It left out the starts whose
first two parities are odd, even, which dip at the level 2. It counted
a near-return as a shadow when `T_q^k(n)` returns to itself within
`4k + 64` steps.

| Near-returns | Count | Greatest levels reported | Against `log_2 q` |
| --- | --- | --- | --- |
| Shadows | 60,375 | 5335 at `q = 551`; 3880 at `q = 343`; 2341 at `q = 29`; 1940 at `q = 3607`; 485 at `q = 5` | the level 5335 is more than 580 times `log_2 551` |
| Free | 3,739,360 | 322 at `q = 3671`; then 317, 289 and 279; 233 at `q = 53` | every level is at most `40 log_2 q + 3.9`; one start is above `40 log_2 q`, and 17 are above `25 log_2 q` |
| Of either kind at `q = 1` | 0 | | |

What the write-up reads in the table:

- Every near-return of the census above the level 322 is a shadow.
- A shadow reaches a high level in this way. A start that runs into a
  cycle of `T_q` goes on along the cycle until its coefficient dips.
  One turn of a cycle with p elements, K of them odd, multiplies the
  coefficient by `3^K / 2^p`, so the number of turns is of the order
  of `1 / (p - K theta)`. For `q = 5` the start 171 runs into the
  cycle through 347, which has 27 elements, 17 of them odd, and its
  coefficient first dips at the level 485, after nearly 18 turns of
  that cycle.
- So no bound `k <= A log_2 q + B` with the constants that fit the
  free near-returns holds for all near-returns of `T_q`. The form the
  write-up keeps is for the free ones only: a free near-return of
  `T_q` at the level k, with n prime to q, has
  `k <= 40 log_2 q + B`. The shadows belong with the cycles of `T_q`,
  on which
  [[research/g0_cycles/uniform_gcd_cycle_exclusion/block_norms_and_family_census|a second reported census of the maps `3x + q` gives figures]].
- An example of a free near-return: for `q = 5` the start 71 has
  `chi(71) = 8` and `T_5^8(71) = 73`, and 73 is not a periodic point,
  since its orbit falls into the cycle through 19.

Limits of the census: it stops at `n <= 2000 q` and `q <= 4000`, and
a near-return whose image lies on a cycle longer than `4k + 64` is
counted as free. At `q = 1` its range lies inside the range in which
[[theory/models_computation/pair_trace/L6003_first_dip_agreement_5754/_index|L6003 has the agreement, for every start whose first dip occurs by the step 5754]].

**Standing.** *Report, not derived here.* The split and its argument
are from an earlier write-up that no second reader has read; the
argument is given above in full. The inequality (1) is from a second
write-up of the same standing, and its derivation above was followed
as written here. The bound above `2^71` rests on a computation whose
program is not in the repository. A recomputation made for this page,
in decimal arithmetic of 120 digits without certified error bounds,
found the same a and k, and found 43 of those denominators below the
bound, each with `delta(a)` more than 4 times
`a theta / (2^72 ln 2)`; it is not retained and is not a review. The
census figures are data: they were computed by a program that is not
in the repository, and they were not rerun. Nothing here has a tier,
and nothing here changes the state of this door.
