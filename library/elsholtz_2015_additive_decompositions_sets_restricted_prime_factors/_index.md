---
name: elsholtz_2015_additive_decompositions_sets_restricted_prime_factors
title: "Elsholtz–Harper (2015): Additive decompositions of sets with restricted prime factors"
desc: |
  Sets defined by restricted prime factors admit no asymptotic sumset
  decomposition of the kinds studied: smooth numbers have no ternary one,
  and the integers composed of a finite set of primes, the {2,3}-smooth
  numbers among them, have no binary one, by Tijdeman's gap theorem. Sumset
  context for the S-unit shelf and the cycle question.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:41:06Z
updated: 2026-10-08T17:47:53Z
---

# Elsholtz–Harper (2015): Additive decompositions of sets with restricted prime factors

[[_index|..]]

[[elsholtz_2015_additive_decompositions_sets_restricted_prime_factors/corollary_2_2|corollary_2_2]]: Elsholtz and Harper's corollary that for f as in their Theorem 2.1 the set of
f(n)-smooth numbers is not asymptotically A + B + C with each summand of at
least two elements, which gives the ternary form of Sarkozy's conjecture for
small exponents.

[[elsholtz_2015_additive_decompositions_sets_restricted_prime_factors/corollary_2_5|corollary_2_5]]: Elsholtz and Harper's corollary that for a set T of primes as in their
Theorem 2.4 the set of integers composed of primes from T cannot be
asymptotically decomposed into three sets with at least two elements each.

[[elsholtz_2015_additive_decompositions_sets_restricted_prime_factors/theorem_2_1|theorem_2_1]]: Elsholtz and Harper's theorem that if the f(n)-smooth numbers, for f
increasing between a power of log n and n^kappa and growing slowly, are
asymptotically a sumset A + B, then both counting functions are at most a
constant times x^(1/2) log^4 x.

[[elsholtz_2015_additive_decompositions_sets_restricted_prime_factors/theorem_2_3|theorem_2_3]]: Elsholtz and Harper's observation that for every finite set T of primes the
set Q(T) of positive integers all of whose prime factors lie in T is not
asymptotically a sumset of two sets, a consequence of Tijdeman's gap theorem.

[[elsholtz_2015_additive_decompositions_sets_restricted_prime_factors/theorem_2_4|theorem_2_4]]: Elsholtz and Harper's theorem that if T is a set of primes whose sum of
log p / p up to x is tau log x + C + o(1) with 0 < tau < 1, and the integers
composed of primes from T are asymptotically A + B, then both counting
functions are at most a constant depending on T times x^(1/2) log^4 x.

[[elsholtz_2015_additive_decompositions_sets_restricted_prime_factors/theorem_2_6|theorem_2_6]]: Elsholtz and Harper's theorem that if the primes are asymptotically A + B
with each summand of at least two elements, then each counting function lies
between x^(1/2)/(log x log log x) and x^(1/2) log log x up to constants.

[[elsholtz_2015_additive_decompositions_sets_restricted_prime_factors/theorem_4_1|theorem_4_1]]: Elsholtz and Harper's general theorem that if a set S of integers in [1,x]
has no element divisible by a prime of a set P_0 whose log-weighted density
in the dyadic ranges (y/2, y], x^(1/10) <= y <= x^(1/2), is at least c, and
one of two sieve conditions holds, then any decomposition of a non-empty
subset as A + B with 2 <= #A <= #B has #B << x^(1/2) log^4 x / c^4, and #A
correspondingly bounded below.

***

Elsholtz, Christian and Harper, Adam J., Additive decompositions of sets with
restricted prime factors. Trans. Amer. Math. Soc. 367 (2015), 7403-7427, DOI
10.1090/S0002-9947-2014-06384-8. The copy read for this card is the arXiv
preprint arXiv:1309.0593v1 (3 September 2013, 30 pages), and the theorem
numbers and pages below are that version's. Read status: **claims checked**
for the statements of Theorems 2.1, 2.3, 2.4, 2.6 and 4.1 and Corollaries 2.2
and 2.5; their proofs were read for orientation but were not verified here. The
arXiv record names arXiv's non-exclusive distribution license, every other
right reserved.

The paper develops a general sieve framework (Theorem 4.1): for a target set S
in [1,x] with no element divisible by a prime of a set P_0 of primes having
log-weighted relative density at least c in the dyadic ranges (y/2, y],
x^(1/10) <= y <= x^(1/2), where x^(-1/10) < c <= 1, under a sieve condition ("Sieve Controls Size" or
"Bombieri-Vinogradov"), a decomposition S_0 = A + B of a subset S_0 with 2 <= #A
<= #B forces #B << sqrt(x) log^4 x / c^4 and #A >> sqrt(x) sigma_0 sigma c^4 /
log^4 x, so for the sets studied both summands have counting functions of size
about x^(1/2+o(1)); applying Ruzsa's sumset inequality then rules out
decompositions into three sets. Theorem 2.1 handles smooth numbers: with a large
absolute constant D and a small absolute constant kappa, for increasing f with
log^D n <= f(n) <= n^kappa for large n and f(2n) <= f(n)(1 + (100 log f(n))/log
n), any decomposition A + B ~ S_{f(n)} with A, B of at least two elements each
forces max(A(x), B(x)) << x^(1/2) log^4 x, and Corollary 2.2 concludes no
ternary decomposition A + B + C ~ S_{f(n)} exists. Taking f(n) = n^epsilon with
0 < epsilon <= kappa, this settles the ternary version of Sarkozy's Conjecture
1.4 for small epsilon; the paper does not prove the binary conjecture. Theorem
2.3 shows that the set Q(T) of integers composed only of primes from a finite
set T has no binary decomposition at all (via Tijdeman's large-gap result), and
Theorem 2.4 with Corollary 2.5 extends the ternary conclusion to sets T of
primes with sum of log p / p over p <= x, p in T equal to tau log x + C + o(1)
with 0 < tau < 1. For the primes themselves Theorem 2.6 sharpens known bounds:
if P ~ A + B then x^(1/2)/(log x log log x) << A(x) << x^(1/2) log log x, and
likewise for B. The methods combine Selberg's sieve with the large and larger
sieves plus estimates for sums of general multiplicative functions.

Source: <https://arxiv.org/abs/1309.0593v1>.

**Results.** Labels and pages are those of arXiv:1309.0593v1.

- [[elsholtz_2015_additive_decompositions_sets_restricted_prime_factors/theorem_2_1|Theorem 2.1 (p. 4)]]: if $A+B\sim S_{f(n)}$ for $f$
  increasing with $\log^D n\le f(n)\le n^\kappa$ for large $n$ ($D$ a large and
  $\kappa$ a small absolute constant) and
  $f(2n)\le f(n)(1+(100\log f(n))/\log n)$, then
  $\max(A(x),B(x))\ll\sqrt x\log^4x$.
- [[elsholtz_2015_additive_decompositions_sets_restricted_prime_factors/corollary_2_2|Corollary 2.2 (p. 4)]]: no ternary decomposition
  $A+B+C\sim S_{f(n)}$ exists; with $f(n)=n^\epsilon$, $0<\epsilon\le\kappa$,
  this is the ternary version of Sárközy's Conjecture 1.4 for small $\epsilon$.
- [[elsholtz_2015_additive_decompositions_sets_restricted_prime_factors/theorem_2_3|Theorem 2.3 (p. 5)]]: for a finite set $T$ of primes,
  $Q(T)=\{n:p\mid n\Rightarrow p\in T\}$ has no asymptotic additive
  decomposition into two sets.
- [[elsholtz_2015_additive_decompositions_sets_restricted_prime_factors/theorem_2_4|Theorem 2.4 (pp. 5-6)]]: for prime sets $T$ with
  $\sum_{p\le x,\,p\in T}(\log p)/p=\tau\log x+C+o(1)$, $0<\tau<1$, a
  decomposition $Q(T)\sim A+B$ forces
  $\max(A(x),B(x))\ll_T x^{1/2}(\log x)^4$.
- [[elsholtz_2015_additive_decompositions_sets_restricted_prime_factors/corollary_2_5|Corollary 2.5 (p. 6)]]: under the same hypotheses $Q(T)$
  cannot be asymptotically decomposed into three sets.
- [[elsholtz_2015_additive_decompositions_sets_restricted_prime_factors/theorem_2_6|Theorem 2.6 (p. 6)]]: if $\mathcal P\sim A+B$ then
  $x^{1/2}/(\log x\log\log x)\ll A(x)\ll x^{1/2}\log\log x$, and the same
  for $B(x)$.
- [[elsholtz_2015_additive_decompositions_sets_restricted_prime_factors/theorem_4_1|Theorem 4.1 (p. 12)]]: the general sieve theorem: under a
  density condition on the sieving primes $P_0$ and either the "Sieve Controls
  Size" or the "Bombieri-Vinogradov" condition, a decomposition $S_0=A+B$ of a
  non-empty subset of the target set with $2\le\#A\le\#B$ forces
  $\#B\ll\sqrt x\log^4x/c^4$ and $\#A\gg\sqrt x\,\sigma_0\sigma c^4/\log^4x$.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Sumset context, not a consumed result.
[[elsholtz_2015_additive_decompositions_sets_restricted_prime_factors/theorem_2_3|Theorem 2.3]]
shows that for every finite set $T$ of primes the set $Q(T)$ of integers
composed of primes from $T$, the $\{2,3\}$-smooth numbers when
$T=\{2,3\}$, is not asymptotically a sumset $A+B$ with both summands of at
least two elements; its proof uses only the consequence of Tijdeman's gap
theorem that consecutive elements of $Q(T)$ move apart. The library carries
the gap theorem on
[[tijdeman_1973_integers_many_small_prime_factors/_index|Tijdeman (1973)]],
next to the S-unit equations of
[[diophantine_s_unit|the S-unit shelf]]. Sums of $\{2,3\}$-smooth terms are
the material of the cycle question:
[[../wiki/theory/g0_cycles/L120_achievable_set_parametrization/_index|L120]]
writes the cycle-equation numerator $\rho$ as a sum of $k$ terms
$3^{k-1-t}2^{p_t+u_t}$ and a cycle point as $\rho/(2^n-3^k)$. The theorem
concerns decompositions of the whole set $Q(T)$ up to finitely many
exceptions, not which integers are sums of $k$ of its elements or
divisibility by $2^n-3^k$, so it supplies no input to
[[../wiki/theory/g0_cycles/_index|the cycle area G0]]; no lead or claim
consumes the source.
