---
name: kovac_2025_number_divisors_mersenne_numbers
title: "Kovač–Luca (2025): On the number of divisors of Mersenne numbers"
desc: |
  Proves the doubling ratios f(2n)/f(n) of f(n), the sum of tau(2^k - 1) over
  k <= n, are unbounded, so no finite limit exists; they tend to infinity
  under either of two conjectures, one bounding omega(Phi_d(2)) by 10 log d.
  Context for the primitive-divisor and cyclotomic structure of 2^n - 3^k
  on the cycle side.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-10-08T16:58:15Z
---

# Kovač–Luca (2025): On the number of divisors of Mersenne numbers

[[_index|..]]

[[kovac_2025_number_divisors_mersenne_numbers/proposition_2|proposition_2]]: Proves that the summatory function of 2 to the power tau(k) has doubling
ratios tending to infinity, the engine of the unboundedness theorem.

[[kovac_2025_number_divisors_mersenne_numbers/theorem_1|theorem_1]]: Proves that the ratios f(2n)/f(n) of the summed divisor counts of the
Mersenne numbers have limit superior infinity, so no finite limit exists.

[[kovac_2025_number_divisors_mersenne_numbers/theorem_3|theorem_3]]: Proves that f(2n)/f(n) tends to infinity assuming either a conjecture on
highly composite Mersenne indices or a logarithmic bound on the prime
factors of cyclotomic values at 2.

***

Vjekoslav Kovač, Florian Luca, On the number of divisors of Mersenne numbers.
arXiv preprint (2025). arXiv:2506.04883. The arXiv record names arXiv's
non-exclusive distribution license (arXiv:2506.04883), every other right
reserved. The copy read for this card is arXiv v4 (3 February 2026).

Kovač and Luca study f(n) = sum_{k<=n} tau(2^k - 1), the divisor counts of the
Mersenne numbers 2^k - 1 with k <= n added up, and take up Erdős's question of
whether f(2n)/f(n) tends to a limit. Theorem 1 proves limsup f(2n)/f(n) =
infinity, so the ratio is unbounded and any limit cannot be a real number; a
naive heuristic based on tau(m) behaving like log m had suggested the limit 4.
The proof goes through Proposition 2, which shows the modified summatory
function f'(n) = sum of 2^{tau(k)} satisfies f'(2n)/f'(n) -> infinity, using
properties of highly-composite numbers studied by Ramanujan, Erdős and Nicolas;
Theorem 1 follows from Proposition 2 and the bound f(n) >= f'(n)/4, inequality
(6). Theorem 3 gives the conditional divergence f(2n)/f(n) -> infinity assuming
either Conjecture 1 (tau(2^N + 1)/N -> infinity along indices N of
highly-composite Mersenne numbers) or Conjecture 2 (omega(Phi_d(2)) <= 10 log d
for all d >= 2 with at most finitely many exceptions), and Section 4 supplies
extensive computation using the OEIS tables of Eldar and Alekseyev and
Gillies' approximation. The paper answers unconditionally that no finite limit
exists, and shows divergence to infinity only conditionally.

Source: <https://arxiv.org/abs/2506.04883v4>.

**Results.**

- [[kovac_2025_number_divisors_mersenne_numbers/theorem_1|Theorem 1]]:
  limsup_{n->infinity} f(2n)/f(n) = infinity, where f(n) = sum_{k<=n}
  tau(2^k - 1); the doubling ratios are unbounded.
- [[kovac_2025_number_divisors_mersenne_numbers/proposition_2|Proposition 2]]:
  for f'(n) = sum_{k<=n} 2^{tau(k)}, the doubling ratios satisfy
  f'(2n)/f'(n) -> infinity, proved via highly-composite numbers.
- [[kovac_2025_number_divisors_mersenne_numbers/theorem_3|Theorem 3]]:
  assuming either Conjecture 1 (highly-composite Mersenne numbers) or
  Conjecture 2 (prime divisors of Phi_d(2)), f(2n)/f(n) -> infinity.
- Section 4 (experiments): Tables of tau(2^n - 1) and omega(Phi_n(2)) for n <=
  1206 and of tau(2^n + 1) for n <= 1128, then partial factorization with
  Gillies' approximation extending the doubling-ratio plots from n <= 603 to n
  <= 1000, support both the divergence claim and Conjectures 1 and 2.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context, not a consumed result. The cycle side's divisor and
primitive-divisor obstructions live on $D=2^n-3^k$:
[[../wiki/theory/g0_cycles/L73_divisor_lattice_structure/_index|L73]]
describes which members of the family a prime divides as a lattice,
[[../wiki/theory/g0_cycles/L75_ray_zsygmondy/_index|L75]] finds a
ray-primitive prime of $D$ whenever $\gcd(n,k)\ge2$, and
[[../wiki/theory/g0_cycles/L80_primitive_part_effectivity/_index|L80]]
bounds the primitive part of the cyclotomic factor $\Phi_g(X,Y)$ on a ray
$X=2^{\hat n}$, $Y=3^{\hat k}$. This paper works with the one-base family
$2^k-1=\prod_{d\mid k}\Phi_d(2)$, the case $Y=1$ of that factorization: its
unconditional input is that each divisor of $k$ other than $1$ and $6$ gives
$2^k-1$ a primitive prime factor (Bang, Zsigmondy), and its Conjecture 2
bounds the number of distinct primes of $\Phi_d(2)$ by $10\log d$ for all
but finitely many $d$, with $\omega(\Phi_d(2))\le1.51\log d$ computed for
$d\le1206$. It proves nothing about $2^n-3^k$, and its prime count for
$\Phi_d(2)$ is a conjecture. No lead or claim consumes it, and no verdict
changes.
