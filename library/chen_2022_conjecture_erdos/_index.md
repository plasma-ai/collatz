---
name: chen_2022_conjecture_erdos
title: "Chen–Ding (2022): On a conjecture of Erdős"
desc: |
  Proves Erdos's 1950 conjecture that any set of more than log x integers up
  to x admits an integer with many representations as a prime plus a member,
  by the Maynard-Tao theorem; the powers of 2 are one such set. Context beside
  the library's Romanoff-type cards on a prime plus powers of 2; not consumed.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-04T09:21:15Z
updated: 2026-10-15T23:40:39Z
---

# Chen–Ding (2022): On a conjecture of Erdős

[[_index|..]]

[[chen_2022_conjecture_erdos/chen_2022_conjecture_erdos.pdf|chen_2022_conjecture_erdos.pdf]]: ...

***

Yong-Gao Chen, Yuchen Ding, On a conjecture of Erdős. arXiv:2201.10727 (2022);
published as Comptes Rendus Mathématique 360 (2022), 971--974, doi
10.5802/crmath.345, online 2022-09-29. The held PDF is the preprint
arXiv:2201.10727v1 (26 January 2022). The arXiv record
(https://arxiv.org/abs/2201.10727, read 2026-10-02) names the Creative Commons
Attribution 4.0 license.

Theorem 1.1 shows that for any l distinct integers a_1, ..., a_l there are
infinitely many n for which the number of solutions of n = p + a_i with p prime
exceeds (1/8) log l - 1.6. Corollary 1.2 deduces that if a_1 < ... < a_t <= x
with t > log x then infinitely many n have more than (1/8) log log x - 1.6 such
representations, which confirms Erdos's 1950 conjecture that this count exceeds
any fixed constant c for large x; Corollary 1.3 gives lim sup f_A(n) = infinity
for every infinite set A. The proof is short and rests on the Maynard-Tao
theorem (Lemma 2.4, cited from Granville's survey, Theorem 6.2: for an integer
m >= 2 and k with k log k > e^{8m+4}, every admissible k-set has infinitely
many translates containing at least m primes), together with Chen and Sun's
explicit Mertens-type bound prod_{3 <= p <= x} (1 - 1/p)^{-1} <= 0.923 log x
for x >= 74 (Lemma 2.5), used to extract from any l distinct integers a large
admissible subset by successively discarding one residue class modulo each
small prime. Erdos had proved the special case a_i = 2^i, and earlier partial
cases (a_i | a_{i+1}, and a_i = 2^{p_i} with p_i the i-th prime) were handled
by Ding and by Ding and Zhou.

Source: <https://arxiv.org/abs/2201.10727v1>.

**Results.**

- Theorem 1.1: For any l distinct integers a_1,...,a_l, infinitely many n have
  more than (1/8) log l - 1.6 representations n = p + a_i with p prime.
- Corollary 1.2: If x >= 2 and a_1 < ... < a_t <= x with t > log x, infinitely
  many n have more than (1/8) log log x - 1.6 such representations, confirming
  Erdos's conjecture.
- Corollary 1.3: For any infinite set A of integers, lim sup_n #{(p,a) : n = p +
  a} = infinity.
- Method: Extract a large admissible subset by removing one residue class per
  small prime, then apply the Maynard-Tao bounded-gaps machinery.

## Bears on

**Bears on.** Context, not a consumed result. The library holds several
sources on integers that are a prime plus powers of 2:
[[romanoff_1934_uber_einige_satze_der_additiven/_index|Romanoff (1934)]], whose
Satz II shows that the integers of the form a prime plus a power of a fixed
integer have positive lower density,
[[crocker_1971_sum_prime_two_powers_two/_index|Crocker (1971)]] and
[[chen_2023_conjecture_erdos_p_2_k/_index|Chen (2023)]]. Corollary 1.2 of this
paper applies to every set of more than log x integers up to x; for large x
the powers of 2 up to x number about log x/log 2, more than log x, so the
corollary contains the case a_i = 2^i that Erdos had proved, with infinitely
many n having more than (1/8) log log x - 1.6 representations n = p + 2^i. The
proof uses the Maynard-Tao theorem and an admissible-subset extraction, not
the arithmetic of the powers of 2, and says nothing about the orders of 2
modulo primes or the covering congruences of those cards. No claim or
research page studies representations as a prime plus a member of a set, and
none cites the paper.
