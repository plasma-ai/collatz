---
name: bilu_hanrot_voutier_2001_primitive_divisors/theorem_1_4
title: "Theorem 1.4: every n > 30 is totally non-defective"
desc: |
  For every integer n > 30, the n-th Lucas number and the n-th Lehmer number
  of every Lucas or Lehmer pair has a primitive divisor, as printed in the
  1999 report.
tags: []
sources: []
created: 2026-09-09T15:23:06Z
updated: 2026-10-05T06:03:24Z
---

# Theorem 1.4: every n > 30 is totally non-defective

[[bilu_hanrot_voutier_2001_primitive_divisors/_index|Source digest]]

***

## Statement

As printed on page 6 of the report: "Theorem 1.4 Every integer n > 30 is
totally non-defective."

The terms are those of pages 3–5. A Lucas pair (α, β) consists of
algebraic integers with α + β and αβ non-zero coprime rational integers
and α/β not a root of unity, with Lucas numbers
u_n(α, β) = (α^n − β^n)/(α − β); a Lehmer pair has (α + β)² and αβ
non-zero coprime rational integers and α/β not a root of unity, with
Lehmer numbers ũ_n = (α^n − β^n)/(α − β) for odd n and
(α^n − β^n)/(α² − β²) for even n. A prime p is a primitive divisor of u_n
if p | u_n and p ∤ (α − β)² u_1 ⋯ u_{n−1}, and of ũ_n if p | ũ_n and
p ∤ (α² − β²)² ũ_1 ⋯ ũ_{n−1}. A pair is n-defective when its n-th number
has no primitive divisor, and n is totally non-defective when no Lucas
and no Lehmer pair is n-defective. So the theorem says: for every n > 30
and every Lucas or Lehmer pair, u_n (respectively ũ_n) has a primitive
divisor. The paper states that it confirms Voutier's conjecture n_0 = 30
(display (4), page 6), best possible by Theorem C, and that Theorems C,
1.3 and 1.4 together completely solve the problem of listing all Lucas
and Lehmer numbers without primitive divisors.

## Proof and use

**Read status: claims checked; proof not verified.** The statement was
read on the page image of report page 6 (PDF page 9). The proof occupies
Sections 2–8 with Mignotte's appendix: cyclotomic criterion and norm
equation, reduction to odd square-free n, closeness of β/α to a primitive
n-th root of unity, a Laurent–Mignotte–Nesterenko two-logarithm bound
settling odd square-free n > 2145 and primes n > 787, and Thue equations
of high degree for the rest (overview, page 7). It was not read for this
card, and the published version's numbering was not checked.

[[../math/theory/g0_cycles/L75_ray_zsygmondy/_index|L75]] cites this theorem as
the n > 30 carrier of its external input [Z], and
[[../math/theory/g0_cycles/L75_ray_zsygmondy/_proof|its proof's remark]] applies
it to the Lucas pair (3, 2), whose u_m = 3^m − 2^m. For coprime integers
α > β ≥ 1 and m ≥ 2, a primitive divisor in the paper's sense is a prime
of α^m − β^m dividing no α^j − β^j with 1 ≤ j < m, because
α^j − β^j = (α − β) u_j; at m = 1 the conventions differ, the paper
calling every pair 1-defective since u_1 = 1. For the general ray case
(2^{n̂}, 3^{k̂}) L75 consumes the a^m − b^m range form recalled on page 4,
not this theorem. The
[[../math/research/g0_cycles/ray_zsygmondy_l75/doors/bhv_primitive_ladder/_index|bhv_primitive_ladder
door]] records why the theorem cannot reach 2^n − 3^k with gcd(n, k) = 1:
it quantifies over one index n of a fixed pair.
