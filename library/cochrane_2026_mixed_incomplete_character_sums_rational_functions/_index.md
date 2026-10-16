---
name: cochrane_2026_mixed_incomplete_character_sums_rational_functions
title: "Cochrane–Granville–Zheng (2026): Mixed incomplete character sums of rational functions with smooth moduli"
desc: |
  Bounds mixed sums of chi(f(n)) e(g(n)/q) over an interval of length N, f and
  g rational functions, for moduli q that may be N^(1-epsilon)-smooth,
  strengthening Graham-Ringrose. Context for the sums modulo 3^n of the
  divergence area: its interval bounds exclude prime-power moduli and
  exponential phases.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-04T09:21:15Z
updated: 2026-10-07T20:53:40Z
---

# Cochrane–Granville–Zheng (2026): Mixed incomplete character sums of rational functions with smooth moduli

[[_index|..]]

[[cochrane_2026_mixed_incomplete_character_sums_rational_functions/cochrane_2026_mixed_incomplete_character_sums_rational_functions.pdf|cochrane_2026_mixed_incomplete_character_sums_rational_functions.pdf]]: ...

***

Todd Cochrane, Andrew Granville, Junren Zheng, Mixed incomplete character sums
of rational functions with smooth moduli. arXiv preprint (2026).
arXiv:2601.10927. The held PDF is arXiv:2601.10927v1 (16 January 2026).

Graham and Ringrose proved power savings for incomplete character sums over
intervals of length N = q^Delta when q is squarefree and q^xi-smooth, but their
admissible smoothness xi was only quadratically small in Delta. Theorem 1 shows
the smoothness parameter can be taken essentially as large as the interval
length, namely q may be N^(1-epsilon)-smooth in the relaxed class N(y) of moduli
with at most one prime factor in (y, y^2] and all other prime power divisors at
most y, and simultaneously generalizes the estimate to mixed sums of the form
sum over n in I of chi(f(n)) e(g(n)/q) for fixed rational functions f and g,
giving a bound of order N/q^eta except in the degenerate case where g is a
polynomial of degree below 1/delta, when the saving is in terms of the conductor
q' of the primitive character inducing chi^(r_f); the paper argues this
exceptional form is best possible. Corollaries record consequences: Corollary 2
gives sum over n in I of chi(n) << N^(1-eta) for smooth moduli, Corollary 3
bounds |L(1+it, chi)| in terms of the largest prime power divisors of q, and
Corollary 4 gives a strong Brun-Titchmarsh inequality. The method adapts
Heath-Brown's q-analog of van der Corput to iterated smooth factorizations of
the modulus.

Source: <https://arxiv.org/abs/2601.10927v1>. The arXiv record
(https://arxiv.org/abs/2601.10927, read 2026-10-02) names the Creative Commons
Attribution 4.0 license.

**Results.**

- Theorem 1: For fixed f, g in Q(x), not both constant, any character chi mod
  q with q in N(y), y = q^delta, coprime to an explicit modulus, and any
  interval I of length N with q >= N >= y^(1+epsilon), the mixed sum of
  chi(f(n)) e(g(n)/q) over I is << N/q^eta, except when g is a polynomial of
  degree < 1/delta, where the bound is N/(q')^eta with q' the conductor of
  the primitive character inducing chi^(r_f).
- Corollary 1: For non-constant f in Q(x), any character chi mod q and any
  integer b, under the hypotheses on q and I of Theorem 1, the sum of
  chi(f(n)) e(bn/q) over I is << N/Q^eta, where Q is the conductor of the
  primitive character inducing chi^(r_f).
- Corollary 2: For q in N(y) with y = q^delta, coprime to an explicit
  modulus, any non-principal chi mod q and any interval I of length N, sum
  over n in I of chi(n) << N^(1-eta) whenever q >= N >= y^(1+epsilon).
- Corollary 3: For q = P_1 P_2 ... with P_i the prime power divisors in
  decreasing order and chi a non-principal character mod q, |L(1+it, chi)|
  <= max{(1/2) log P_1(q), log P_2(q)} + o(log q) when P_1 is prime, and
  <= log P_1(q) + o(log q) otherwise, for t = q^o(1).
- Corollary 4: A strong Brun-Titchmarsh inequality for smooth moduli q in
  N(q^delta), deduced from Corollary 2.

## Bears on

**Bears on.** Context, and at most a possible technique, for the sums modulo
3^m of the divergence area. The
[[../wiki/research/g2_divergence/b2/tao_consumption_map_l434/doors/character_sum_import/_index|character-sum import door]]
of
[[../wiki/theory/g2_divergence/b2/L434_tao_consumption_map/_index|L434, the map of Tao's mechanism]]
needs decay of the characteristic function of the Syracuse random variable
modulo 3^m, and
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/prime_power_conductor_frontier/_index|L568's prime_power_conductor_frontier lead]]
needs short-window statements for the powers of 2 modulo 3^k, the regime of
Korobov's bounds. The paper serves neither: Theorem 1 and its corollaries
require q in N(y), whose prime power divisors are at most y = q^delta apart
from one prime in (y, y^2], so a prime power 3^k is excluded, and their phases
are rational functions of n, not the exponential 2^n. Its tool at prime-power
moduli is Theorem 2 (Section 3.2), a bound for complete mixed sums of
chi(f(n)) e(g(n)/p^m) over all n mod p^m, p odd and m >= 2, again with
rational-function phases; it was read here as a statement only and is not
among the results above. The paper sits beside the
[[number_theory_exponential_sums|exponential-sums shelf]]'s character-sum
foundations; no lead consumes it.
