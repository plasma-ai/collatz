---
name: theory/g0_cycles/L75_ray_zsygmondy/_proof
desc: |
  Proof of L75 (ray Zsygmondy): reduction of D = 2^n - 3^k to the
  binomial A^g - B^g along the reduced direction, exception analysis for
  Zsygmondy's theorem, the order argument pinning ord = g, and the
  convergent determinant identity for the residual g = 1 gap.
tags: []
sources: []
created: 2026-07-23T16:50:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g0_cycles/L75_ray_zsygmondy/_proof

[[theory/g0_cycles/L75_ray_zsygmondy/_index|..]]

***

Notation as on the claim page: g := gcd(n, k), (n_hat, k_hat) :=
(n/g, k/g), W_B the abstract cycle window at floor B (ratio form), [Z]
the cited classical theorem with its exception list and citation
backbone.

**(o) (the window is a union of rays).** The defining inequalities of
W_B involve (n, k) only through the quotient n/k, and n/k =
n_hat/k_hat; positivity 2^n > 3^k is equivalent to n/k > log2 3, again
a condition on n/k alone. So membership is constant along each ray
R(n_hat, k_hat) = {(g n_hat, g k_hat) : g >= 1}. QED (o).

**(i) (Zsygmondy applies, no exceptions).** Let 2^n > 3^k and g >= 2.
Set A := 2^(n_hat), B := 3^(k_hat). Then A^g = 2^n and B^g = 3^k, so
D = A^g - B^g; from A^g > B^g and the strict monotonicity of t -> t^g
on positive integers, A > B >= 3 > 1. Powers of 2 and 3 are coprime.
Exceptions of [Z] at m = g: the m = 2 exception needs A + B a power of
2, but A + B is odd (even plus odd) and >= 2 + 3 = 5 > 1, and the only
odd power of 2 is 1 — it cannot fire. The m = 6 exception needs
(A, B) = (2, 1), i.e. 3^(k_hat) = 1, i.e. k_hat = 0, impossible since
k_hat >= 1. The m = 1 exception concerns g = 1, out of scope here.
QED (i).

**(ii) (primitive prime, exact order, class).** [Z] gives a prime
p | D = A^g - B^g with p not dividing A^j - B^j = 2^(j n_hat) -
3^(j k_hat) for 1 <= j < g (ray-primitivity at level g). Such p has
p coprime to 6 by [[theory/g0_cycles/L73_divisor_lattice_structure/_index|L73]](i),
and p divides neither A nor B: p | A together with p | A^g - B^g would
give p | B^g, hence p | B, contradicting gcd(A, B) = 1 (symmetrically
for p | B). Let r := A * B^(-1) in the multiplicative group mod p. Then
r^g = 1 since A^g = B^g (mod p). If ord(r) = j < g, then A^j = B^j
(mod p), i.e. p | A^j - B^j, contradicting primitivity. So ord(r) = g
exactly, and by Lagrange g | p - 1, i.e. p = 1 (mod g), in particular
p >= g + 1. QED (ii).

**(iii) (effective GPF growth on rays).** Immediate from (ii):
P(D) >= p >= g + 1, and g = k/k_hat, so P(2^n - 3^k) >= k/k_hat + 1 >
k/k_hat — linear in k along the ray with slope 1/k_hat, uniform in
everything else, effective and unconditional. QED (iii).

**(iv) (the exact residual gap).** For g = 1 the reduction of (i) is
empty: a^m - b^m structure exists only through the gcd. The principal
convergents p_j/q_j of log2 3 satisfy the determinant identity
p_j q_(j-1) - p_(j-1) q_j = (-1)^(j-1) (classical; Khinchin, *Continued
Fractions*, [[../library/khinchin_continued_fractions/theorem_2|Theorem 2]]),
so any common divisor of p_j and q_j divides
(-1)^(j-1), forcing gcd(p_j, q_j) = 1. A principal-convergent pair
(p_j, q_j) with p_j/q_j > log2 3 is a window pair for every floor its
direction passes, and has g = 1 — so every principal-convergent pair,
the spine of the window, lies outside the reach of (i)-(iii). QED (iv).

**(v) (cousin side).** If 3^k > 2^n, run (i)-(ii) with A := 3^(k_hat)
and B := 2^(n_hat): now A > B >= 2, so the m = 6 exception ((A, B) =
(2, 1) needs B = 1) is impossible, and A + B is still odd. So |D| has
a ray-primitive prime with ord(r) = g and p = 1 (mod g) at every
g >= 2, with the roles of the powers of 2 and 3 exchanged. The
recorded instance data (the three known negative T-cycles at
(n, k) = (1, 1), (3, 2), (11, 7), all g = 1) are read off the cycles
directly. QED (v).

**Remark (what [Z]'s backbone carries at this family).** The
specialization (a, b) = (3, 2) is itself a Lucas pair with
u_m = 3^m - 2^m literally and vacuous discriminant clause
((a - b)^2 = 1), so the corrected BHV/Abouzaid tables
([[../library/abouzaid_2006_jtnb/theoreme_4_1|Abouzaid's Théorème 4.1]] for
m = 2, 3, 4, 6, Voutier's Theorem C for 4 < m <= 30, m != 6) apply verbatim:
u_m has a primitive divisor for every m >= 2 (m > 6 classical, sharp at
2^6 - 1; 2 <= m <= 30 by absence from the corrected tables; m > 30 by
total non-defectivity). The general ray case (A, B) = (2^(n_hat),
3^(k_hat)) consumes the a^m - b^m form directly, as in (i) and (v).
