---
name: theory/g1_tower/L10581_proportional_gap_sparse_flat_tail/_proof
desc: "A sparse scalar tail cannot shield a nonzero constant from the exact theta denominator."
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: '2026-10-29T00:00:00Z'
---

# theory/g1_tower/L10581_proportional_gap_sparse_flat_tail/_proof

***

Consider F0=C+sum_(ell in S) b_ell u^ell, with C a
nonzero integer and all ell>0. Suppose deg F0=O(h^2), as is automatic
for d=o(h^2). Call a triangular index n unshadowed when

    T_n-ell is not a nonnegative triangular number for every ell in S.

At an unshadowed positive triangular exponent T_n<kappa_h, the
coefficient of F0*rho is exactly C*rho_(T_n). Coefficientwise
integrality of the fully normalized numerator 2*a^Emax*G0 therefore
gives the same exact necessary divisor as L10577:

    a^max(0,T_n+11n+10-Emax) divides C.                (SHADOW)

For a fixed positive shift ell, every shadowing equality T_n-T_j=ell
gives

    (n-j)(n+j-1)=2ell.

There are at most tau(2ell) possible indices n, where tau counts
positive divisors. For every fixed epsilon>0 one has
tau(v)<=C_epsilon*v^epsilon: use e+1<=2^e for primes
p>=2^(1/epsilon), and absorb the finitely many smaller prime powers
into a constant using sup_e (e+1)/p^(epsilon*e)<infinity.
This proves the needed uniform estimate without an external theorem.

If |S|=O(h^(1-delta)) for any fixed delta>0, take epsilon=delta/4.
The total number of shadowed indices is O(h^(1-delta/2))=o(h).
One of the last o(h)+1 triangular indices below kappa_h is therefore
unshadowed. Its exponent is kappa_h-o(h^2). Formula (SHADOW) yields

    log2 |C| >= (127/72)log2(a) h^2-o(h^2),
    log2 H   >= (127/72)log2(a) h^2-o(h^2),             (SPARSE)

using |C|<=2H in the original source coordinates. This refutes a
subquadratically priced FLAT supplier with that sparse a tail. It
does not refute arbitrary tail support.

Equivalently, a hypothetical cheap supplier must cover at least

    (sqrt(2*8597/900)-sqrt(2*4673/600)+o(1))*h
      = (0.4241345203...+o(1))*h

critical theta indices with its positive-degree support. Since one
shift covers at most h^o(1) indices, its tail must have at least
h^(1-o(1)) nonzero coefficients. This is a necessary support condition,
not a sufficient cancellation or lifting criterion.

The exact one-tail first test permits every shift from h^2 through
p_h+10h and chooses the most favorable one. Even that choice forces
the following powers of a into C:

| h | 6 | 12 | 18 | 30 | 60 | 120 |
| --- | --- | --- | --- | --- | --- | --- |
| necessary exponent | 42 | 190 | 600 | 1619 | 6390 | 25892 |

The evidence suite checks the exact prime-a denominator at every positive
triangular exponent below contact for h=6,12,18 and a=3,5. The full
h6,d15 witness of L10583 has 196 tail coefficients and remains outside
the sparse hypothesis. Changing eta changes only signs. The original
bank and its complete normalization are unchanged. This raw formal
height obstruction does not rule out a separately priced final-content
construction or the full-tail supplier.
