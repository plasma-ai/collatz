---
name: library/stewart_2013_divisors_lucas_lehmer
desc: |
  Stewart (2013): the greatest prime factor of Lucas and Lehmer numbers grows
  superlinearly -- effective primitive-divisor rank supply.
tags: []
sources: []
created: 2026-07-25T02:26:23Z
updated: 2026-09-05T00:54:50Z
---

# library/stewart_2013_divisors_lucas_lehmer

[[library/_index|..]]

[[library/stewart_2013_divisors_lucas_lehmer/stewart_2013_divisors_lucas_lehmer.pdf|stewart_2013_divisors_lucas_lehmer.pdf]]: ...

***

## Source

[[library/stewart_2013_divisors_lucas_lehmer/stewart_2013_divisors_lucas_lehmer.pdf|stewart_2013_divisors_lucas_lehmer.pdf]] is the canonical source.

## Digest and reading status

C. L. Stewart, *On divisors of Lucas and Lehmer numbers*,
arXiv:1008.1274v1 (2010; published Acta Math. 211 (2013) 291-314;
18 pp.). Proves that the greatest prime factor P(u_n) of the n-th
Lucas or Lehmer number exceeds n exp(log n / 104 log log n) for large
n, resolving Schinzel's 1962 question and Erdos's 1965 conjecture;
the engine is p-adic linear-forms estimates applied to primitive
divisors. Specialized to u_n = 3^n - 2^n this is the superlinear
P(3^m - 2^m) bound whose unextracted thresholds are
[[research/g0_cycles/primitive_part_effectivity_l80/doors/coprime_base_points/_index|g0's
recorded stopping point on L80's coprime-base-points door]] and the
Stewart-grade rank supply for
[[research/g0_cycles/area1_shell_l372/doors/level_uniform_certificates/_index|L372's
level-uniform certificates door]]; on the wall's
wild-places side it is the primitive-divisor control companion to the
Bugeaud-Corvaja-Zannier gcd bound (factorization of 2^p' - 3^q').

Read status: claims checked — display (2) (Zsigmondy / Birkhoff–Vandiver as restated by Stewart: for integers a > b > 0 and n > 2, P(a^n - b^n) >= n + 1) read against the held copy at L75, which consumes it as one citable carrier of its primitive-divisor backbone and checks the (2, 1, 6) exception (P(63) = 7 = 6 + 1) against it; Theorem 1 / display (8) (P(Phi_n(alpha, beta)) > n exp(log n / 104 log log n) for n > C, C effectively computable in omega(alpha beta) and the discriminant of Q(alpha/beta)) is restated with its effectivity clause at L568's periodic_conductor_order_import lead and L526's mixed_exponent_prime_frontier route and named as unextracted-threshold rank supply on L80's coprime_base_points door and L372's level_uniform_certificates door, but no consumer walks its hypotheses on (alpha, beta) — that read stays owed; author-recorded; proofs not verified.
