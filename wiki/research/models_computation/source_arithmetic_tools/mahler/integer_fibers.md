---
name: research/models_computation/source_arithmetic_tools/mahler/integer_fibers
title: "Positive originals and complete integral fibers"
desc: "A positive-integer nonvanishing predicate and exact full-module metrics distinguish continuous quotient size from integral useful-image price."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T09:09:51Z
---

# Positive originals and complete integral fibers

[[research/models_computation/source_arithmetic_tools/mahler/_index|Quadratic source arithmetic]].

These are author-derived arguments and exact finite tests, without
independent verification. They use the complete two-component source
r=2/3, rho=32/27, q=1024/6561, z=2^38/3^27,
w_l=r^E_l(-51/5+(56/5)rho^(l+5)), h_l=z^l w_l,
S=sum_l q^binom(l,2)h_l and xi=-(35+cS)/27, c=2^11/3^7.
Here E_l is the cumulative binary Thue count through l. For polynomial
coordinates P_j, put lambda_j=z^(-j)P_j(q),
mu_j=q^(-binom(j,2)-Jj)lambda_j, U=sum_j mu_j,
V=sum_j mu_j H_(J+j), with H_k=sum_(l<k)q^binom(l,2)h_l.
The raw original pair is (27U,35U+cV), normalized by its entire least
common denominator and common integer content. The
[[theory/models_computation/L13106_even_block_polynomial_lifting/_proof|even-block proof]]
and [[research/models_computation/source_arithmetic_tools/mahler/even_blocks|useful-tail sketch]]
retain the exact source and all open transfers.

## A nonvanishing consumer at positive ordinary originals

For a nonzero primitive integer pair (a,b), the affine form aM+b is
nonzero for every positive integer M if and only if it is not one of
the two signed versions of (1,-m), m a positive integer. Equivalently,
|a|>1 or ab>=0. The zero pair must be excluded before this test; it
has no primitive normalization. In particular same-sign nonzero
coordinates suffice. This is an ordinary-integrality condition, not
nonvanishing at every rational or at the abstract 2-adic source.

Consequently the fully paid polynomial consumer can use this predicate
instead of a Newton odd-minimum certificate when its conclusion is only
that xi cannot be a positive ordinary integer. Every row cancellation,
source coefficient, denominator and full pair content remains charged.
The lower conductor bound does not require a nonzero tail: under the
hypothesis xi=M>0 the displayed predicate gives the required nonzero
integer, and K-log2(max(|a|,|b|)) tending to infinity contradicts the
fixed factor M+1. The existing coefficient threshold 9781/3280, and
the even-block free-tail threshold 35129/16400, are unchanged.

[GAP P1] Supply such pairs at the uniform coefficient or tail price.
There is no claimed implication between this existential supplier and
the Newton supplier at the same height. In particular a large coefficient
module and nonzero specialization do not supply a nonzero complete pair.
The three positive zero fixtures fail this test after the whole content
is removed: the identically zero pair remains excluded, and the other
two primitive pairs have the form (1,-m) at their positive originals.
The replay retains the physical pullbacks: zeta=N+1 sends (a,b) to
(a,a+b), and v=(N+5)/36 sends (A,B) to (A,5A+36B) before the full
primitive content is removed. Neither scalar chart substitutes for N.
The four exact signed/quinary cycles likewise have primitive full cycle
equation (1,-M) up to sign. They are not falsely excluded.

## Complete finite metric, with both kinds of zero direction retained

The separate
[[research/models_computation/source_arithmetic_tools/mahler/exponent_pade|triangular-exponent contact construction]]
uses an odd constant coefficient and a real coefficient cone to guarantee
same-sign original pairs. Its conditional price avoids a prescribed-image
integer lift; its actual-source useful coefficient bound remains open.
It does not change the finite fiber statements below.

Use the already retained complete integral coefficient kernel at
(n,d,J,D)=(5,8,13,21). Its basis B has 28 rows and 198 coefficients.
The checker reconstructs all original polynomial equations, checks the
full rational nullity, and checks that every Smith invariant is one.
Its evaluated rank is four, so the specialization-zero space has rank24.
Its complete original-pair rank is two, so the pair-zero space has rank26.
All these directions remain in B and in every metric calculation.

Let G=B B^T. The i-th row of G^(-1)B is the Euclidean dual to B_i.
For a nonzero integral combination x=cB, at least one c_i is a nonzero
integer. Therefore

    ||x||_infinity >= 1/sqrt(N max_i (G^(-1))_(i,i)),

where N is the ambient coefficient count. This uses the actual integer
lattice, not a complement to its image kernel. Exact rational comparison
proves that every nonzero whole tuple has coefficient supremum at least
2^598. A retained basis row has supremum below2^604, and its complete
primitive pair has same-sign nonzero coordinates. Hence the minimum
coefficient norm among pairs nonzero at every positive original lies in
[2^598,2^604). This is a finite bound, not an asymptotic obstruction.

The selected row has coefficient bit height604, exact primitive source
valuation3961, pair bit height4338 and margin-377. Its ordinary Newton
odd-minimum test fails; that does not invalidate the positive-original
nonvanishing test. Dropping that Newton requirement saves an actual finite
selection constraint but does not pay the source price.

Project the same integral module to columns4,...,8. The projection is
injective because the first four pivot columns are invertible. Its rank28
image in Z^110 has every nonzero row at supremum at least2^597, and a
retained row below2^603. This is the projection of the integral whole
module; it is not silently enlarged to tails with rational nonintegral
heads. Lattice-coordinate integrality is retained in this comparison.

### Why the real quotient does not price an integral lift

Clear the least common denominator of all raw complete pairs, remove
their global integer gcd, and call the resulting 28-by-2 matrix Y.
If H is its two-row image HNF, put Z=Y H^(-1). Z is integral and its
Smith invariants are both one, so it maps onto Z^2. For either coefficient
metric above put Q=Z^T G^(-1)Z. A unimodular binary change T gives the
exact reduced dual Gram Q'=T Q T^T and integral image map C=Z T^T.

In the fiber c C=(1,0), the unique continuous minimum is

    c_real=(1,0) Q'^(-1) C^T G^(-1),
    ||c_real B||_2^2=(Q'^(-1))_(0,0).

All equalities are checked over the rationals, as is surjectivity of the
integer image. At the whole coefficient metric this continuous norm is
at most2^-566; every integral preimage has supremum at least2^598.
At the free projected metric the corresponding numbers are2^-567 and
2^597. Thus each chosen fiber has an integrality ratio at least2^1164.
Clearing the rational minimum in the full lattice and removing its
lattice-coordinate content gives respectively35557 and34605 coefficient
bits. These are displayed representatives, not minimum integer lifts.
The clearing generally multiplies the prescribed image; after its entire
pair refund it represents the same primitive affine pair, not necessarily
the same unrefunded point of the integral image lattice.

This is the deciding failure of replacing the integral fiber metric by
the real quotient alone. It does not refute an integer affine-distance
estimate. Nor is2^1164 a lower bound on the primitive source pair price:
common scaling can be refunded in that pair, and that separate refund
must be computed there. The earlier direct-image alternative remains
open precisely at its useful primitive-image minimum.

[GAP P2] Bound the actual integral fiber, or directly the fully refunded
useful image, on cofinal unchanged-source cuts. The rational quotient
calculation does not supply this bound.

## Evidence and remaining scope

Run the `even_fibers` and `even_positive` parts of
[[research/models_computation/source_arithmetic_tools/mahler/evidence/_index|the exact evidence]].
They reconstruct the original 28-dimensional integral module, its Gram
matrices, full raw image, integral image coordinates, continuous fibers,
whole clearing bills and the physical chart pullbacks of the controls.
No discovery lattice reduction is rerun. The dual bound is for the
specified finite module and uses all its zero directions. No asymptotic
coefficient lower bound or lower bound on the primitive pair follows.

The proposed repair is an integer affine-fiber estimate, or direct
selection in the fully refunded useful image. The finite tests rule out
substituting the continuous quotient metric for this input. They do not
rule out the input itself or acquire a native-source representation.
