---
name: theory/g0_cycles/L59_unipotent_transfer_matrix_identity/_proof
desc: |
  Proof of L59: induction over the entry statements (I_j) of the
  unipotent bidiagonal product, the pinned specialization, and the
  formal transport of the identity to the group ring Z[Z/p], with
  the O(nkp) dynamic-program corollary.
tags: []
sources: []
created: 2026-07-23T16:45:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g0_cycles/L59_unipotent_transfer_matrix_identity/_proof

[[theory/g0_cycles/L59_unipotent_transfer_matrix_identity/_index|..]]

***

## Setting

Fix n >= k >= 1. Admissible (pinned) parity vectors are
q = (q_1, ..., q_k) with 0 = q_1 < q_2 < ... < q_k <= n - 1 (minimal
rotation pins q_1 = 0); there are N = C(n-1, k-1) of them, and each
carries the value rho(q) = sum_{i=1..k} 3^{k-i} 2^{q_i}. For a prime
p not in {2, 3} and an additive character psi of Z/p, the pinned
nested character sum is

    S(psi) = sum_{q admissible} prod_{i=1..k} psi(3^{k-i} 2^{q_i}),

and orthogonality of additive characters gives

    N_0(p) := #{q admissible : rho(q) == 0 (mod p)}
            = N/p + (1/p) sum_{psi != 1} S(psi).

All arithmetic below is exact; no floats anywhere.

## Statement

**(a) Unpinned form.** For a position range [a, b] within [0, n-1]
and each position q in [a, b], let M_q be the (k+1) x (k+1) matrix
over a commutative ring R with unit diagonal, superdiagonal entries
(M_q)_{j,j+1} = x(3^{k-(j+1)} 2^q) for 0 <= j <= k-1 (the x(.) are
arbitrary elements of R), and all other entries 0. Then

    (M_a M_{a+1} ... M_b)_{0,k}
      = sum_{a <= t_1 < t_2 < ... < t_k <= b}
        prod_{j=1..k} x(3^{k-j} 2^{t_j}).                    (I)

**(b) Pinned form.** With the first slot pinned at q_1 = 0,

    S(psi) = psi(3^{k-1}) (M'_1 M'_2 ... M'_{n-1})_{0,k-1},

where M'_q is the k x k analog whose superdiagonal entry at row j is
psi(3^{k-(j+2)} 2^q) for 0 <= j <= k-2 (slots 2, ..., k in order).

**(c) Group-ring form.** Read the same pinned product over the group
ring Z[Z/p], replacing each entry psi(c) by the basis element
e_{c mod p}. Then the (0, k-1) entry of the product, multiplied by
e_{3^{k-1} mod p}, equals sum_r c_r e_r where
c_r = #{q admissible : rho(q) == r (mod p)}, and every character
statement follows by applying psi -- a ring homomorphism
Z[Z/p] -> Z[psi] -- entrywise. In particular N_0(p) = c_0 is
computable in O(n k p) exact integer additions, with checksum
sum_r c_r = C(n-1, k-1).

## Proof

**(a).** Strengthen to the family of entry statements (I_j),
0 <= j <= k: the (0, j) entry of the product equals the j-slot
nested sum with weights 3^{k-1}, ..., 3^{k-j}, i.e.
sum over a <= t_1 < ... < t_j <= b of prod_{i=1..j}
x(3^{k-i} 2^{t_i}). Induct on b - a.

Base b = a: the product is M_a alone. Its (0, j) entry is 1 at
j = 0, x(3^{k-1} 2^a) at j = 1, and 0 for j >= 2 -- matching the
right side, since on a single position the nested sum is empty for
j >= 2, the single term x(3^{k-1} 2^a) for j = 1, and the empty
product 1 for j = 0.

Step: write P = M_a ... M_{b-1}. Since M_b is unipotent bidiagonal,

    (P M_b)_{0,j} = (P)_{0,j} + (P)_{0,j-1} x(3^{k-j} 2^b).

By the induction hypothesis applied to (I_j) and (I_{j-1}), the two
terms enumerate exactly the disjoint cases t_j < b and t_j = b of
the j-slot nested sum on [a, b]: the first is all j slots placed
before b; the second is slots 1..j-1 placed before b (weights
3^{k-1}, ..., 3^{k-(j-1)}, exactly the first j - 1 slot weights)
times the weight of slot j at position b. Each (I_j) steps this way
simultaneously; (I) is (I_k). QED.

**(b).** Apply (a) on the range [1, n-1] with the slot weights
shifted by one (slots 2..k carry 3-exponents k-2, ..., 0): the
pinned sum is the q_1 = 0 factor psi(3^{k-1} 2^0) = psi(3^{k-1})
times the (k-1)-slot nested sum over positions 1..n-1, which is the
(0, k-1) corner entry of the primed product. QED.

**(c).** The proof of (a) used only commutative-ring axioms, so (I)
is an identity in the polynomial ring Z[x_c : c in Z/p],
specialized at x_c = psi(c). It therefore holds verbatim under the
specialization x_c = e_c in Z[Z/p], where the basis product
e_c e_{c'} = e_{c+c'} realizes psi(c) psi(c') = psi(c + c').
Collecting coefficients in the (0, k-1) entry (times
e_{3^{k-1} mod p} for the pin), each admissible q contributes
e_{rho(q) mod p} exactly once, so the coefficient of e_r is c_r.
N_0(p) = c_0; applying any psi recovers S(psi) = sum_r c_r psi(r).
QED.

## Computational corollary (the dynamic program)

The group-ring product evaluates by a scan over positions
q = 1, ..., n-1 maintaining f[i][r] = #{ways to place slots 1..i on
positions <= q with partial sum == r (mod p)}, initialized
f[1][3^{k-1} mod p] = 1 at the pinned position q = 0, and updating
slot indices in descending order (so each position hosts at most one
new slot). Each position costs O(k p) integer additions: O(n k p)
total, exact, with the checksum sum_r f[k][r] = C(n-1, k-1) at the
end. This is the reference implementation in `evidence/main.py`,
verified there against full enumeration on 45 rung-prime pairs and
against the naive matrix product on small rungs.
