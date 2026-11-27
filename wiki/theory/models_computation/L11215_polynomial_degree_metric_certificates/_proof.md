---
name: theory/models_computation/L11215_polynomial_degree_metric_certificates/_proof
title: "Proof: Finite integral-degree and actual-character certificates"
desc: "Exact odd-constant thresholds, complete polynomial images and actual half-character distance brackets retain every source price."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# Proof: Finite integral-degree and actual-character certificates

***

## Complete coefficient modules

The mathematical inputs under the shared evidence assets retain five
whole integer coefficient bases, six graded metric bases, selected
Newton-pivot vectors, two complete source directions per new image, and
the exact subsystem defining the degree-34 witness. The checker rebuilds
the polynomial coefficient equations from both source components.
For every retained basis it checks all equations, full rational nullity
and Smith invariants equal to one. These conditions certify equality
with the complete integral kernel, not a merely finite-index submodule.

## Degree-capped constant ideals

Let R=d+1-n and S0=d*C(n)-2*A_n. L11207 gives
dim_Q M_D>=R(D+1)-S0. In each finite ideal test, direct rank modulo
1000000007 attains the complementary upper bound on rational rank.
Since reduction can only decrease rank, this certifies the exact
rational rank without assuming a binary lift from an odd-prime basis.

Eliminate the integer equations over Q_2. Divide each nonzero residual
row by its exact minimum binary valuation and normalize an odd pivot.
The implementation tracks precision: subtraction of a pivot row known
to b bits with multiplier a from a row known to c bits leaves
min(c,b+v2(a)) bits; division by 2^v loses v bits. Every pivot has
certified finite valuation, and the retained pivot count must equal
the independently certified exact rank. Thus no independent equation
can be lost in a zero truncation.

The resulting exact rational echelon rows have coefficients in Z_(2)
and unit pivots. They describe the full Z_2 kernel. Express P_n(0)
as a functional of the free coordinates. If its least coefficient
valuation is v below the retained precision, every integer solution
has P_n(0) divisible by 2^v. A free coordinate attaining v can be set
to one, the others to zero. Back-substitution gives a rational solution
with odd denominators; clearing them yields an integer solution
attaining v. This proves the exact integer ideal valuation.

The degree immediately below each asserted threshold has v=1 and the
threshold has v=0. The inclusions M_D subset M_(D+1) therefore prove
minimality. These checks retain hundreds of spare bits, rather than
interpreting a zero truncated functional as an exact zero. The explicit
degree-34 subsystem is solved over Q and its full equation matrix is
then checked, independently of the local solvability inference.

Additional finite rational degree profiles use a polynomial approximation
basis over the specified prime fields, of orders 1000000007 and
1000000009. Each residual coefficient constraint
is imposed by eliminating its discrepancy in every other row and
multiplying its pivot row by Q. This preserves a basis of all solutions
to the constraints imposed so far. Distinct leading positions certify
predictable row degrees. The retained complete kernel indices are
balanced and attain S0. Write S0=Ra+b, 0<=b<R. Reduction of the
degree-(a-1) dimension forces every rational index to be at least a;
reduction at degree a forces at least b indices to exceed a. The
universal sum bound then forces exactly the balanced rational indices.
The finite approximation basis describes both capped spaces by its
distinct leading positions. This
finite balance statement carries no coefficient norm or integral-class
existence conclusion.

## The actual half-character metric

Write B0 for a complete coefficient basis of M_D and L for a retained
basis of M_D(s). The checker expresses L integrally in B0 and checks
the determinant of that coefficient change. The binary index is also
computed independently from the evaluated image after adjoining
2^s Z^R. Since every specialized coordinate of L is divisible by 2^s,
equality of the two indices certifies the whole graded lattice.

Set G=L L^T, eta_i=X_n(L_i)/2^s and h_i=eta_i mod 2. The true
ambient adjoint has coefficients in column n

```text
a_l=2^(38d)*6561^D*z0^(-n)*q0^l/2^s,
6561*a_(l+1)-1024*a_l=0.
```

Its values on every coefficient row equal eta_i. Hence its projected
half-character class is represented by (h/2)G^(-1)L. This checks the
actual specialization, not an arbitrarily selected parity on a short
basis. HNF of the entire evaluation map produces all zero directions.
Each is divided exactly by 6561Q-1024, with integral quotient still
satisfying the lower-degree equations. Their ranks are respectively
0,10,15,20,40,14, and eta vanishes on every one.

For the retained integer vector z, compute exactly

```text
u^2=(h/2-z)G^(-1)(h/2-z)^T.
```

This is an upper bound on the squared dual-coset distance. A retained
odd primal vector x gives the lower bound 1/(4||x||^2), since pairing
it with every vector in the half-character coset is a half-integer.
The rational comparisons with 2^(-2L) and 2^(-2U) prove the displayed
brackets. They do not assert a solution of the closest-vector problem.
In particular every odd coefficient vector has norm at least 2^(U-1),
but this gives no lower bound on a primitive source pair after refunds.

## Complete source images and individual contents

Map every basis row to the full rational pair (27U,35U+cV), clear
the least common denominator of all coordinates, and remove their
global gcd. This defines the normalized integer image in the statement.
Its HNF has two nonzero rows, odd first pivot, determinant of binary
valuation kappa, and residue rho equal to -xi modulo 2^kappa. Its
odd saturation is therefore exactly L_kappa(xi).

For each retained primitive pair p with exact source valuation K,
2^max(0,kappa-K)*p belongs to this lattice. Multiply its rational
HNF coordinates by their common odd denominator and then use the
HNF transformation to obtain an integer polynomial tuple. Check
every equation, evaluate the complete tuple, clear its own entire
denominator and divide its own complete pair gcd. The result is p
up to sign. The source residue one bit beyond K proves its exact
valuation, and |a|>1 with gcd(a,b)=1 makes its value nonzero at
every ordinary integer M. The finite displayed margin is K minus
coefficient bit height; paying log2(M+1) remains necessary.

These constructions preserve one source throughout. The existence
of finitely many high-precision forms neither excludes all positive
ordinary originals nor proves growth of a lattice minimum.
