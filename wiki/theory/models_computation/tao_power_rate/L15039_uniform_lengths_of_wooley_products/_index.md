---
name: theory/models_computation/tao_power_rate/L15039_uniform_lengths_of_wooley_products
desc: |
  Every large integer prime to three admits an interval of
  lengths as a product of odd step ratios.
tags: []
sources:
  - "J. C. Lagarias, Wild and Wooley Numbers, American Mathematical Monthly 113 (2006), 97–108, §4"
  - "A. Languasco and A. Zaccagnini, Computing the Mertens and Meissel-Mertens constants for sums over arithmetic progressions, Experimental Mathematics 19 (2010), 279–284, equation (1) in arXiv:0906.2132v1"
  - "D. R. Heath-Brown, Arithmetic applications of Kloosterman sums, Nieuw Archief voor Wiskunde (5) 1 (2000), 380–384, equation (4)"
  - "J. Maynard, Primes in arithmetic progressions to large moduli I, Memoirs of the AMS 306 (2025), no. 1542, equation (1.2) of arXiv:2006.06572v2"
id: L15039
statement: |
  Fix D>=0. There are constants 0<rho<1 and C>0 such that
  every sufficiently large positive integer n prime to three
  is a product of k factors (3d+1)/(2d), at odd arguments
  d>D, for every integer k between (1-rho)log_(3/2) n
  and log_(3/2) n-C(ln ln n)^6. The count up to X without
  a length restriction is 2X/3+O_D(1). In particular
  Lagarias's e(p) vanishes for all large primes p and
  is bounded on primes other than three.
status: proved
tier: 0
depends_on: [L15037]
created: 2026-12-24T20:39:08Z
updated: 2026-12-24T20:39:08Z
---

# theory/models_computation/tao_power_rate/L15039_uniform_lengths_of_wooley_products

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15039_uniform_lengths_of_wooley_products/_proof|_proof]]: Choose one starting multiple to avoid exceptions at
every step, then use the factors saved along the way
to divide out the multiplier.

***

**Every sufficiently large integer prime to three is a
Wooley integer, even after finitely many generators are
excluded.**

## Statement

Fix an integer $D\ge0$. Let $a=3/2$ and let $W_k$ be the
integers that are products of exactly $k\ge1$ ratios
$G(d)=(3d+1)/(2d)$ with positive odd $d>D$. Allow repetition.
For some $0<\rho<1$ and $C>0$ depending only on $D$, every
sufficiently large positive integer $n$ prime to three lies
in $W_k$ whenever

$$
(1-\rho)\log_a n\le k\le\log_a n-C(\ln\ln n)^6 .
$$

For the union of these sets over all $k$, the count up to
$X$ is $2X/3+O_D(1)$. At $D=0$ this is the set of Wooley
integers. For every prime $p\ne3$ the least nonnegative $e(p)$
with $2^{e(p)}p$ a Wooley integer is finite. It vanishes
outside a finite set of primes.

## Scope

This answers the second and third questions in
[[../library/lagarias_2006_wild_wooley/_index|Lagarias, §4]].
There is no practical bound here for the largest exception.
The factors need not come from successive points of an orbit.

## Standing

Proved, tier 0. The project argument for cofiniteness uses
one fixed multiplier. Using it at just the initial steps
gives the interval of lengths. Independent readings checked
the choice of multiplier, the sieve and the length calculation.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15037_sharp_lengths_of_wooley_products/_index|L15037]]
gives simultaneous representations of a finite list of
multiples, including two consecutive lengths for one of them.
Its two-factor identity supplies the descent.
[[../library/heathbrown_2000_arithmetic_applications_kloosterman_sums/equation_3|Heath-Brown, equation (4) alongside (3)]]
states Weil's bound, used to choose two small factors in
specified classes. The formulation of Bombieri–Vinogradov in
[[../library/maynard_2020_primes_arithmetic_progressions_large_moduli_i/_index|Maynard, (1.2) of the preprint]]
permits a different reduced class at each modulus. The
[[../library/languasco_zaccagnini_2010_mertens_progressions/equation_1|reciprocal prime sum]]
gives the main term between the two sieving limits, by summing
over reduced classes of a fixed modulus. These inputs are
claims checked.

## How to verify

Read `wo_uniform`, `wo_clear` and `wo_progression` in
`paper/parts/p03_long_parity_words/joint_digits.tex`. In the
sieve first fix the two multipliers, then the upper prime
limit exponent, then the truncation constant, then the
size constant for the starting multiple.

## Roadmap

No proof obligations remain for the stated interval.
