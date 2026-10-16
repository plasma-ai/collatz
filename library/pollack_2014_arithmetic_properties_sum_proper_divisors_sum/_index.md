---
name: pollack_2014_arithmetic_properties_sum_proper_divisors_sum
title: "Pollack (2014): Some arithmetic properties of the sum of proper divisors and the sum of prime divisors"
desc: |
  Reproves in quantitative form that s(s(n))/s(n) exceeds s(n)/n by more
  than (log log x)^(-1/4) for only o(x) integers n <= x, s the sum of proper
  divisors, and shows that s(beta(n))/beta(n), with beta(n) the sum of the
  distinct prime divisors of n, has Davenport's distribution function.
  Context for the divergence area's almost-all orbit statements.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:41:06Z
updated: 2026-10-08T14:33:26Z
---

# Pollack (2014): Some arithmetic properties of the sum of proper divisors and the sum of prime divisors

[[_index|..]]

[[pollack_2014_arithmetic_properties_sum_proper_divisors_sum/corollary_1_5|corollary_1_5]]: As x tends to infinity, the integers n <= x with s(n) < n but
s(s(n)) >= s(n) number at most x/exp((1/10 + o(1)) sqrt(log_3 x log_4 x)),
a quantitative form of the consequence of the Erdős--Granville--Pomerance--Spiro
theorem that s(s(n)) < s(n) for almost all n with s(n) < n.

[[pollack_2014_arithmetic_properties_sum_proper_divisors_sum/lemma_2_8|lemma_2_8]]: For x >= 3, a natural number q <= x^{1/(2 log_3 x)} and eps > 0, the
n <= x outside the exceptional set E(x) with q dividing s(n) number
O_eps(x/q^{1-eps}); the paper's key new ingredient for Theorem 1.4.

[[pollack_2014_arithmetic_properties_sum_proper_divisors_sum/theorem_1_10|theorem_1_10]]: For all x >= 2, pi_beta(x) - pi(x) << x/log x, where pi_beta(x) counts
the n <= x whose sum of distinct prime divisors beta(n) is prime; an
upper bound of the order that Conjecture 1.9 predicts.

[[pollack_2014_arithmetic_properties_sum_proper_divisors_sum/theorem_1_11|theorem_1_11]]: For all x >= 2, the number of n <= x for which the sum of proper divisors
s(n) is prime is O(x/log x); in particular the preimage of the primes
under s has density zero.

[[pollack_2014_arithmetic_properties_sum_proper_divisors_sum/theorem_1_4|theorem_1_4]]: A quantitative form of the Erdős--Granville--Pomerance--Spiro theorem,
the case K = 2 of Erdős's Conjecture 1.3: for x >= 1, the inequality
s(s(n))/s(n) - s(n)/n <= (log_2 x)^{-1/4} fails for at most
O(x(log_3 x)^2/(log_2 x)^{1/4}) positive integers n <= x.

[[pollack_2014_arithmetic_properties_sum_proper_divisors_sum/theorem_1_7|theorem_1_7]]: For every real u, the proportion of the integers 1 < n <= x with
s(beta(n))/beta(n) <= u tends to D(u), Davenport's distribution function
of s(n)/n, where beta(n) is the sum of the distinct prime divisors of n.

[[pollack_2014_arithmetic_properties_sum_proper_divisors_sum/theorem_1_8|theorem_1_8]]: The natural numbers n whose sum of distinct prime divisors beta(n) is
squarefree have asymptotic density 6/pi^2, the density of the squarefree
numbers themselves.

***

Pollack, Paul, Some arithmetic properties of the sum of proper divisors and the
sum of prime divisors. Illinois J. Math. 58 (2014), no. 1, 125--147,
doi:10.1215/ijm/1427897171. The copy read for this card is the publisher's
PDF, which prints "©2015 University of Illinois" (Illinois Journal of
Mathematics, Volume 58, Number 1, Spring 2014), every other right reserved.

Pollack gives a new quantitative proof of the K=2 case of an Erdos conjecture on
iterates of the sum-of-proper-divisors function s(n): Theorem 1.4 shows that at
most O(x(log_3 x)^2/(log_2 x)^{1/4}) integers n <= x have
s(s(n))/s(n) - s(n)/n > (log_2 x)^{-1/4}, a sharper and simpler replacement for
the Erdos-Granville-Pomerance-Spiro argument; here log_k is the k-th iterate of
log_1 x = max{1, log x}. Corollary 1.5 deduces that at most x/exp((1/10 + o(1))
sqrt(log_3 x log_4 x)) deficient integers n <= x (those with s(n) < n) have
s(s(n)) >= s(n). The key new ingredient (Lemma 2.8) is an upper bound, uniform
in a wide range of q, for the count of n <= x outside a density-zero exceptional
set whose s(n) is divisible by q; the proof of Theorem 1.4 avoids facts about
primitive alpha-abundant numbers and for the most part uses only elementary
analytic number theory. The same techniques applied to beta(n), the
sum of the distinct prime divisors, give Theorem 1.7, that s(beta(n))/beta(n)
obeys the Davenport distribution function D(u), and Theorem 1.8, that beta(n) is
squarefree on a set of asymptotic density 6/pi^2, the same density as the
squarefree numbers. Finally, Theorem 1.10 bounds the number of composite
n <= x with beta(n) prime by O(x/log x), and Theorem 1.11 shows that for all
x >= 2 the number of n <= x with s(n) prime is O(x/log x).

Source: <https://www.pollack-math.net/research.html>.

**Results.** Result pages:
[[pollack_2014_arithmetic_properties_sum_proper_divisors_sum/theorem_1_4|theorem_1_4]],
[[pollack_2014_arithmetic_properties_sum_proper_divisors_sum/corollary_1_5|corollary_1_5]],
[[pollack_2014_arithmetic_properties_sum_proper_divisors_sum/theorem_1_7|theorem_1_7]],
[[pollack_2014_arithmetic_properties_sum_proper_divisors_sum/theorem_1_8|theorem_1_8]],
[[pollack_2014_arithmetic_properties_sum_proper_divisors_sum/theorem_1_10|theorem_1_10]],
[[pollack_2014_arithmetic_properties_sum_proper_divisors_sum/theorem_1_11|theorem_1_11]]
and
[[pollack_2014_arithmetic_properties_sum_proper_divisors_sum/lemma_2_8|lemma_2_8]].

- Theorem 1.4 (p. 127): for x >= 1, at most
  O(x(log_3 x)^2/(log_2 x)^{1/4}) positive integers n <= x have
  s(s(n))/s(n) - s(n)/n > (log_2 x)^{-1/4}.
- Corollary 1.5 (p. 127): as x -> infinity, at most
  x/exp((1/10 + o(1)) sqrt(log_3 x log_4 x)) deficient integers n <= x have
  s(s(n)) >= s(n).
- Theorem 1.7 (p. 128): for every real u, (1/x)#{1 < n <= x :
  s(beta(n))/beta(n) <= u} tends to the Davenport distribution function D(u)
  as x -> infinity.
- Theorem 1.8 (p. 128): beta(n) is squarefree for a set of n of asymptotic
  density 6/pi^2, the density of the squarefree integers themselves.
- Theorem 1.10 (p. 129): for all x >= 2, pi_beta(x) - pi(x) << x/log x, where
  pi_beta(x) counts the n <= x with beta(n) prime.
- Theorem 1.11 (p. 129): for all x >= 2, the number of n <= x for which s(n)
  is prime is O(x/log x).
- Lemma 2.8 (p. 133): with x >= 3 as throughout Section 2.2, let q be a
  natural number with q <= x^{1/(2 log_3 x)}, and let e > 0. Among the n <= x outside
  E(x) = {n <= x : P(n) <= x^{1/log_3 x} or P(n)^2 | n}, with P(n) the largest
  prime factor of n, at most O_e(x/q^{1-e}) have q dividing s(n); by
  Lemma 2.6, #E(x) << x/(log_2 x)^4.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context only. The aliquot iteration n, s(n), s(s(n)), ... is
an integer iteration like the Collatz map, and
[[pollack_2014_arithmetic_properties_sum_proper_divisors_sum/theorem_1_4|Theorem 1.4]]
is an almost-all statement about the first two growth ratios of an orbit: for
all but o(x) starts n <= x, the ratio s(s(n))/s(n) exceeds s(n)/n by at most
(log_2 x)^{-1/4}, and
[[pollack_2014_arithmetic_properties_sum_proper_divisors_sum/corollary_1_5|Corollary 1.5]]
makes almost every deficient start decrease again at the next step. The
divergence area proves almost-all statements of a related shape for the
abstract (2,3) parity systems of class A:
[[../wiki/theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] derives
a Terras-type density-one finite stopping time and a Korec-type dip from
counting and equidistribution axioms, and
[[../wiki/theory/g2_divergence/b2/L434_tao_consumption_map/_index|L434]]
matches the almost-bounded-values mechanism of
[[tao_2019_almost_all_orbits/_index|Tao (2019)]] to an extension of that
class. Pollack's argument is multiplicative, counting the n whose s(n)
has a given divisor q
([[pollack_2014_arithmetic_properties_sum_proper_divisors_sum/lemma_2_8|Lemma 2.8]]);
it compares only the first two ratios of an orbit, and nothing in it concerns
parity words or the 3x+1 map, so no statement transfers. Its statements are
claims checked on their pages, the proofs read for structure only. No lead
consumes it and no verdict changes.
