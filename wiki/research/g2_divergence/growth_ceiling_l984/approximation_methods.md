---
name: research/g2_divergence/growth_ceiling_l984/approximation_methods
title: Approximation methods for the growth ceiling, and why they stop
desc: |
  Four ways of excluding a parity word by approximation, each with a
  post-mortem. Liouville's inequality at the place 2 meets a mismatch
  of bases: precision in powers of 2, heights in powers of 3.
  Tschakaloff-Padé pairs pass it in their unbalanced form, on
  arithmetic ramps only. The real shadow of the 2-adic series has no
  confinement to import from Mahler's problem. The abc-type
  conjectures give only the fixed-cluster laws.
tags: []
sources: []
created: 2026-12-04T00:05:43Z
updated: 2026-12-24T10:51:36Z
---

# Approximation methods for the growth ceiling, and why they stop

[[research/g2_divergence/growth_ceiling_l984/_index|..]]

***

**Each method here excludes words with structure and stops before the
words that are left.**
[[research/g2_divergence/growth_ceiling_l984/surviving_class|The page on the surviving class defines the class `S` of those words and its ramp `w_lin`]],
and
[[research/g2_divergence/growth_ceiling_l984/_index|the research page of L984 has the notation and the table of the words already excluded]].

## Approximation at the place 2

**Lemma (Liouville at 2).** Let `x_0 >= 1` and let `p/r` be a rational
number with `r` odd and `p/r != x_0` whose parity word agrees with that of
`x_0` on the first `L` steps. Then `|p - r x_0| >= 2^L`. Indeed, by the
full-shift conjugacy of
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30(ii)]], the
2-adic form of Terras's parity-class bijection, agreement on `L` steps
means `x_0 = p/r` modulo `2^L` in `Z_2`, so `2^L` divides the nonzero
integer `p - r x_0`.

The rationals a parity word supplies are its truncations (the seed of
`u 1^infinity` for a prefix `u`, denominator `3^(O(u))`) and its periodic
completions (`u v^infinity`, denominator dividing
`3^(O(u)) (3^(O(v)) - 2^(|v|))`). For the truncation of the prefix of
length `L`, `p - r x_0 = -2^L (x_L + 1)` with `r = 3^(O_L)`, and the lemma
is the run bound `x_L + 1 >= 2^d` for the run of `d` odd steps starting at
time `L`. In a window
of odd density near one these heights grow like `3^L` while the precision
grows like `2^L`, so the lemma holds with room to spare and excludes
nothing. An approximant fixed by a prefix with `O` odd steps has height
about `3^O`, and the lemma bites only when the word agrees with it for more
than about `O log_2 3` steps. That happens for a run longer than about
`log_2(3/2)` times its start (the run bound), for a cluster of start ratio
above `log_2 3` (L823, where the Subspace Theorem lets a cluster of `J`
S-units count as one height), and for a repetition past L261's floor.

The stammering criterion of
[[../library/adamczewski_bugeaud_2007_digit_complexity/theorem_1b|Adamczewski–Bugeaud]]
does not help either. For a prefix `U V^w`, take the S-unit coordinates
`(3^(O(U)+O(V)), 3^(O(U)) 2^(|V|), Y)` with `Y` the completion's numerator.
The product of the linear forms over the places `infinity, 2, 3` is
`3^(O(U)+O(V)) 2^(-|U| - w|V|)` up to constants. This is small against the
height exactly when the Liouville inequality already fails, that is when
`(w - log_2 3)|V| > (log_2 3 - 1)|U|` at density one, which is L261's
regime. With these coordinates the Subspace Theorem gains nothing on a
rational seed.

**Post-mortem.** The obstruction is a mismatch of bases. Precision is
measured in powers of 2 per step, heights in powers of 3 per odd step, and
at odd density one the ratio is `log_3 2 = 0.6309...`, below what the
approximants of this section need. Retrying this angle needs approximants
that agree with the word for L steps at a height below `3^(0.6309 L)`.
The unbalanced pair of L10444, in the next section, has them for
arithmetic ramps, at height about `3^(0.6181 L)`; none is known for a
word without arithmetic structure in its run lengths.

## Tschakaloff–Padé pairs

The corpus's strongest exclusion machinery for structured words, L774–L779
and L10444, evaluates Padé pairs of Tschakaloff functions at the place 2.
Take the arithmetic family `d_j = D + M j`, `g_j = 1`, all of odd density
one. Summing runs and using `T_q(Y) = 1 + Y T_q(qY)`, its seed is
`-(1 + T_q(a))/2` with `q = (2/3)^M` and `a = 2^(D+1)/3^D`; `w_lin` is
`D = M = 1`.

**The balanced pair fails at density one.** The pair of L774's shape at
`q`, with numerator and denominator of the same degree n, has a remainder
of 2-adic valuation `(3/2) v_2(q) n^2 + O(n)` against integral forms of
`n^2 log_2 den(q) + O(n)` bits, so it proves irrationality only when
`(3/2) v_2(q) > log_2 den(q)`. A `q` built from blocks of odd density
`delta` has `v_2(q)/log_2 den(q) = 1/(delta log_2 3)`, so a single-value
pair of that shape needs

```text
delta < 3 / (2 log_2 3) = 0.9463...
```

L774's own `x = 512/729` comes from blocks of density two thirds and
clears this with room; the family above has `delta = 1` and fails for
every `M` and `D`. On `w_lin` (`q = 2/3`, `Y = 4/3`) the remainder
valuation is exactly `n(3n+1)/2 + 2(2n+1)` for every `n <= 60`. The
Liouville margin, valuation minus the bit size of the integral form, peaks
between 24 and 25 at `n = 17` and is negative for `35 <= n <= 60`; its
leading term is `-(log_2 3 - 3/2) n^2`, with `log_2 3 - 3/2 = 0.0849...`.
So this pair can exclude realizers of `w_lin` only below about `2^24`,
which direct computation already exceeds.

**An unbalanced pair succeeds.** The pairs of
[[theory/g1_tower/L3964_rectangular_single_component_certificates/_index|L3964]]
and
[[theory/g1_tower/L10444_arithmetic_ramp_source_height/_index|L10444]]
(each of tier 0) have a numerator of degree m and a denominator of
degree `n < m`, built from Gaussian coefficients. In the form of L10444,
the remainder has 2-adic valuation
`v_2(q) [m^2/2 + m n] + O(m)`, and the integral forms have
`log_2 den(q) [m n + (m - n)^2/2] + O(m)` bits. With `n = rho m`, the
valuation per unit of `v_2(q)` is `(1 + 2 rho)/(1 + rho^2)` times the
height per unit of `log_2 den(q)`. That factor is `3/2` at `rho = 1`. It
is largest at `rho = 0.618...`, where it is the golden ratio `1.618...`.
L3964 takes `m = 2n`, where it is `8/5`, above `log_2 3 = 1.5849...`
because `2^8 > 3^5`; the exponents on the card of
[[theory/g1_tower/L3432_affine_depth_bank_irrationality/_index|L3432 (tier 0)]]
have the same ratio. L10444 takes `m = 8t` and `n = 5t`, where it is
`144/89 = 1.6179...`. So a pair of this shape needs only

```text
delta < 1.618... / log_2 3 = 1.0208...,
```

which density one satisfies. This gives the irrationality of `T_q(a)` in
`Q_2` for the whole arithmetic family, and with it the exclusion of
every arithmetic ramp with single even steps.

**Post-mortem.** The balanced pair meets the base mismatch multiplied by
its order-to-degree factor `3/2`. The unbalanced pair passes it, by a
factor at most `1.0208`. So the mismatch is not absolute for words with
this q-series structure. The argument needs the exact cancellation of
the Gaussian coefficients, which an arithmetic progression of run
lengths supplies. Other constructions reach the ramps with increments
of period three and the ramps with long constant windows (L3335, and
L3438 and L15006, in the table of the research page).
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/irregular_sources|On ramps that are not arithmetic the recomputed pairs lose the margin at every order tested]],
and nothing shows whether other approximants keep it. The route does
not decide L984, whose words need not have any q-series structure.

## The real shadow, Mahler's problem and Pisot's theorem

If `rho_0 = sum_(j : w_j = 0) 2^j 3^(-O_j)` converges in the reals, as it
does when `liminf O_t/t > log_3 2`, then with `Lambda = y_0 + rho_0` and
`rho_t` the same series for the shifted word,

```text
y_t + rho_t = Lambda 3^(O_t) / 2^t   for every t,
```

which is the window identity
`2^(L-t) y_L = 3^(O_L - O_t) y_t + sum_(t<=j<L, w_j=0) 2^(j-t) 3^(O_L - O_j)`
in the limit. The same formal series has 2-adic value `-y_0` and real value
`rho_0`: this is Mahler's decoupling of integer and fractional parts in
[[../library/mahler_1968_powers_three_halves/_index|Mahler (1968)]] and
[[../library/flatto_lagarias_pollington_1995_fractional_parts/_index|Flatto–Lagarias–Pollington
(1995)]], whose spread theorem
[[../library/flatto_lagarias_pollington_1995_fractional_parts/theorem_1_4|bounds
the range of {xi (p/q)^n} below by 1/p for every xi > 0]]. The structural
parallel with
[[problems/diophantine/mahler_three_halves_problem/_index|Mahler's 3/2
problem]] is exact: in both, a 2-adic digit series must be a positive
integer while its digits obey a constraint of measure zero. In Mahler's
problem the constraint is archimedean, a confinement of fractional parts,
which is what the spread argument uses. Here the constraint is combinatorial
and the shadow is a function of the word. Its fractional parts
`{Lambda 3^(O_t)/2^t} = {rho_t}` run through the geometric sequence
`rho_z (2/3)^j` before each even step `z`, from `rho_z >= 1` down to nearly
0, so they are confined to no short interval, and positivity of every
`y_t` already follows from `y_0 >= 1`.

**Post-mortem.** There is no archimedean confinement to import. Pisot's
theorem needs a fixed multiplier, while here `Lambda 3^(O_t)/2^t` is
multiplied by `3/2` or `1/2` as the word dictates. Inside a run the `y_t`
are exact multiples, so all the approximation content sits at the even
steps, where no fixed recurrence applies.

Nor is there a general comparison of the two values of one series to
fall back on. The series
`F = (1/3) sum_(j>=0) binom(2j, j) (2/9)^j`, with terms
`binom(2j, j) 2^j/3^(2j+1)`, converges in the reals and in `Q_2`, and it
is 1 in the reals and `-1` in `Q_2`. Indeed
`sum_j binom(2j, j) x^j` squares to `1/(1 - 4x)`, which is 9 at
`x = 2/9`, so `F^2 = 1` in both fields; the terms are positive; and in
`Z_2` every term past the first is divisible by 4, so `F = 1/3 = -1`
modulo 4. For the series of a parity word the two values are tied
through the word, by the identity above, and not by a property of
series of this shape.

## abc and conjectures on sums of S-units

Assume the abc conjecture. A hop with gap one,
`3^d m + 1 = 2^(d'+1) m'` with `m, m'` odd, has radical at most `6 m m'`,
which gives `d' + 1 <= (1 + 2 eps) log_2 m + eps d log_2 3 + C_eps` and so
`d + d' <= (1 + 2 eps) log_2(2^d m) + C_eps`: two consecutive runs span at
most `1 + 2 eps` times the bit length at their start. This is L824's bound
for one cluster, made effective but conditional.
[[../library/rozier_2023_abc/_index|Rozier (2023), Theorem 2.1]] proves the
same one-even-step phenomenon under abc, as a lower bound for starts whose
first `j` steps contain exactly one even step. For two or more even steps
the window equation `3^(O) y_s + D = 2^L y_(s+L)` has two terms that are
not S-units. The abc-type conjectures for three or more terms bound the
largest term by a power at least one of the radical, so they say nothing.

**Post-mortem.** Even strong conjectures applied window by window give at
most the fixed-cluster laws, and every word of `S` satisfies those.

**A control over `Q(t)`.** With t in the place of 2 and `1 + t` in the
place of 3, the bound that the integers lack has a short proof. Let
`f_i = t^(a_i) (1 + t)^(b_i)`, `1 <= i <= m`, be linearly independent
over Q, and let `g = sum_i c_i f_i` with every `c_i` a non-zero
rational. Then `v_t(g) <= min_i a_i + m (m - 1)/2`, whatever the
exponents. The k-th derivative of `f_i` is `f_i` times a polynomial
of degree at most k, divided by `(t (1 + t))^k`. So the Wronskian W
of the `f_i` is their product times a non-zero polynomial of degree
at most `m (m - 1)/2`, divided by `(t (1 + t))^(m (m - 1)/2)`, and
`v_t(W) <= sum_i a_i`. Replacing `f_1` by g multiplies W by `c_1`,
and a k-th derivative lowers `v_t` by at most k, so
`v_t(W) >= v_t(g) + a_2 + ... + a_m - m (m - 1)/2`. Take `f_1` with
the least `a_i`. The proof uses the derivation `d/dt`, which the
integers do not have, and in characteristic p the statement fails as
it does for integers: `y^(p^k) - 1 = (y - 1)^(p^k)` has two terms,
and `v_2(3^(2^k) - 1) = k + 2`. So this is a control and not a step:
nothing passes from it to sums of terms `2^a 3^b`, where
[[theory/g1_tower/L1457_positive_sunit_uniformity_obstruction/_index|L1457 shows that no constant linear in the number of terms holds for general sums]].
The statement and its proof are from a working note with no second
reader. The proof was followed for this page, and the note's program,
which is not in the repository, checked small cases only.
