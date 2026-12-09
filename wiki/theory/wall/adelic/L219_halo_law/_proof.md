---
name: theory/wall/adelic/L219_halo_law/_proof
title: Proof of L219 (the halo law)
desc: |
  Proof of L219 (the halo law): the one-step transport lemma and the
  Bernstein-Lagarias isometry (parity agreement = 2-adic proximity),
  the realization lemma (x_d(V) has itinerary V^infinity, via the
  rotation identity for C), the residue normal form (prefix classes
  are residue classes mod 2^A, bijectively), and the theorem by
  factoring the discrepancy through the fixed point.
tags: []
sources: []
created: 2026-07-23T22:25:32Z
updated: 2026-12-09T08:21:53Z
---

# Proof of L219 (the halo law)

***

Throughout, d in {+1, -1} is fixed; T = T_d is the signed shortcut
map T(y) = y/2 (y even), (3y + d)/2 (y odd) on Z_2; parity means the
image in Z/2. For a finite word V = (v_0, ..., v_{A-1}), A >= 1, with k ones,
C(V) = sum_{i<A} v_i 3^{sigma_i} 2^i with sigma_i = #{j > i :
v_j = 1}, and Delta(V) = 2^A - 3^k. Since Delta(V) is odd it is a
unit of Z_2, so x_d(V) = d C(V)/Delta(V) is a well-defined 2-adic
integer.

## Step 0: the word-affine form and the append recursion

Appending a letter v to V raises each sigma_i (i < A) by v, so
multiplies each existing term by 3^v, and contributes the new top
term v 2^A:

    C(V v) = 3^v C(V) + v 2^A.

By induction on A, if the parity itinerary of y begins with V then

    T^A(y) = (3^k y + d C(V)) / 2^A,                              (0.1)

each intermediate division being exact because the branch taken at
step i is the branch dictated by v_i. (Base A = 0: C = 0. Step: if
T^A(y) is even, v_A = 0 and T^{A+1}(y) = (3^k y + d C(V))/2^{A+1}
with C(V 0) = C(V); if odd, v_A = 1 and T^{A+1}(y) =
(3^{k+1} y + d(3 C(V) + 2^A))/2^{A+1} with C(V 1) = 3 C(V) + 2^A.)

## Lemma W (one-step transport)

For x, y in Z_2: v2(x - y) = 0 if and only if x and y have different
parities; and if they share parity, then

    T(x) - T(y) = (x - y)/2   (both even),
    T(x) - T(y) = 3 (x - y)/2 (both odd),

so v2(T(x) - T(y)) = v2(x - y) - 1 exactly.

*Proof.* Parity is the residue mod 2, so v2(x - y) >= 1 iff the
parities agree. The two displayed identities are immediate from the
branch formulas, and 3 is a 2-adic unit. ∎

## Corollary W' (the isometry)

For all x, y in Z_2:

    v2(x - y) = ell(W(x), W(y)),

an equality in [0, infinity] (both sides infinite iff x = y). This
is the 2-adic conjugacy of T with the shift printed by Bernstein and
Lagarias (1996; constructed apparently first by Lagarias, 1985):
parity itineraries are 2-adic coordinates, and T acts as the shift.

*Proof.* If x = y both sides are infinite. Otherwise let m =
v2(x - y) < infinity. For i < m, v2(T^i(x) - T^i(y)) = m - i >= 1 by
Lemma W applied i times (each step the parities agree, since the
valuation is still positive), so the itineraries agree at the first
m letters; at i = m the valuation is 0, so the parities differ.
Hence the agreement length is exactly m. ∎

## Lemma F (realization: x_d(V) has itinerary V^infinity)

The parity itinerary of x_d(V) is V^infinity, and x_d(V) is the
unique z in Z_2 with 2^A z = 3^k z + d C(V).

*Proof.* Uniqueness and existence of the fixed point of the V-branch
affine map are the invertibility of Delta(V) = 2^A - 3^k in Z_2.

Parity: every term of C(V) with i >= 1 is even, and the i = 0 term
is v_0 3^{sigma_0}; so C(V) == v_0 (mod 2), and since d and Delta(V)
are odd, x_d(V) == v_0 (mod 2).

Rotation: let rho V = (v_1, ..., v_{A-1}, v_0) be the left rotation
(same length, same number of ones, same Delta). Then

    T(x_d(V)) = x_d(rho V).                                       (F.1)

Indeed if v_0 = 0: every index shifts down by one and no sigma
changes, so C(rho V) = C(V)/2, and T(x_d(V)) = x_d(V)/2 =
d (C(V)/2)/Delta = x_d(rho V). If v_0 = 1: shifting down multiplies
each surviving term by 3/2 (each sigma_i gains 1 from the 1 moved to
the top) and the moved letter contributes 2^{A-1}, so C(rho V) =
(3 (C(V) - 3^{k-1}) + 2^A)/2 = (3 C(V) + Delta)/2, and T(x_d(V)) =
(3 x_d(V) + d)/2 = d (3 C(V) + Delta)/(2 Delta) = x_d(rho V).

By the parity computation the first letter of W(x_d(V)) is v_0, and
by (F.1) the rest of the itinerary is the itinerary of x_d(rho V);
induction around the rotation orbit gives W(x_d(V)) = V^infinity. ∎

## Lemma R (residue normal form)

For y in Z_2, the parity itinerary of y begins with V if and only if
y == x_d(V) (mod 2^A); the class is also computable without dividing
by Delta(V), as y == -d C(V) 3^{-k} (mod 2^A); and V -> x_d(V) mod
2^A is a bijection from {0,1}^A onto Z_2/2^A Z_2.

*Proof.* If y == x_d(V) mod 2^A then v2(y - x_d(V)) >= A, so by
Corollary W' the itineraries of y and x_d(V) agree for at least A
letters, and by Lemma F the latter begins with V. Conversely if
W(y) begins with V, then W(y) and W(x_d(V)) = V^infinity agree for
at least A letters, so v2(y - x_d(V)) >= A by Corollary W'. The
alternative form follows from Delta(V) == -3^k (mod 2^A):
Delta(V) x_d(V) = d C(V) gives x_d(V) == -d C(V) 3^{-k} (mod 2^A).
Bijectivity: the classes {y : W(y) begins with V} over the 2^A words
V partition Z_2 (every y has exactly one length-A prefix), and each
equals one residue class mod 2^A; a partition of Z_2/2^A Z_2 into
2^A nonempty classes of singletons is a bijection. (In the (3, +1) shortcut case, this parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) ∎

## Theorem H (the halo law)

For every d, every finite word V, and every y in Z_2:

    v2(Delta(V) y - d C(V)) = ell(W(y), V^infinity).

*Proof.* Since Delta(V) x_d(V) = d C(V),

    Delta(V) y - d C(V) = Delta(V) (y - x_d(V)),

and Delta(V) is a 2-adic unit, so v2(Delta(V) y - d C(V)) =
v2(y - x_d(V)). By Corollary W' this equals
ell(W(y), W(x_d(V))), which by Lemma F is ell(W(y), V^infinity).
Both sides are infinite exactly when y = x_d(V). ∎

The statements folded into the claim — the itinerary of x_d(V) is
V^infinity (Lemma F), the prefix criterion and the division-free
class formula (Lemma R), and the bijectivity of the residue normal
form — are the lemmas above.
