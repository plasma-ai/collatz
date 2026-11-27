---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/escape_diagnostics
desc: |
  Exact local coefficient, affine-operator, reset-product and scalar
  Pade tests delimit particular estimates without excluding stronger repairs.
tags: []
sources: []
created: 2026-10-26T18:50:12Z
updated: 2026-10-26T18:50:12Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/escape_diagnostics

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/escape_diagnostics/evidence/_index|evidence/]]: Reconstruct actual coefficient matrices, closure lattices and exact
primitive reset and scalar forms; all failure claims retain finite scope.

***

These diagnostics support the
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/coupled_phase_escape|arithmetic escape sketch and its scoped failure log]].
They concern the actual coefficient matrices and explicitly normalized
formal reset forms. Every conclusion has finite scope unless the
following elementary asymptotic argument states otherwise.

## Coefficient specialization

The primitive coefficient matrices at actual shifts 0,...,n have these
3-adic tropical determinant minima and exact determinant valuations:

| n | minimum | actual valuation | unique minimum | next assignment gap |
| --- | --- | --- | --- | --- |
| 7 | 326 | 326 | yes | 4 |
| 14 | 3477 | 3477 | yes | 1 |
| 21 | 14701 | 14703 | no | 0 |
| 28 | 41987 | 41987 | yes | 8 |
| 35 | 96822 | 96822 | yes | 1 |
| 42 | 192521 | 192526 | no | 0 |
| 49 | 345400 | 345400 | yes | 12 |

An exact assignment dual makes every normalized entry integral at
three. The determinant modulo 3^8 then certifies the extra valuation
and nonvanishing. The orders seven and fourteen also use the full
integer determinant and an independent assignment dynamic program.
These inputs refute a universal unique-minimum argument, while leaving
a residue-restricted cofinal specialization open. They do not establish
cofinal full rank of the original matrix.

For the padded matrices at n=7,14, exact differentiation has dyadic
closure costs 200,1242. The affine operators (aX+b)d/dX improve the
best returned combined closure and coefficient costs to 174,1164;
the short input heights are 267,1648. Membership is checked in the
actual integer lattice, rather than inferred from a value-jet loss.
These operators do not provide enough cheap repeated differentiation
to remove arbitrary common multiplicity. They are not global optima.

## Explicit reset forms

Keep F_j=3^S_j X+E_j at the same original bank, with

    F_(j+1)=3^d_j F_j+2^T_j,
    T_(j+1)=T_j+1+d_(j+1).

For j>=1, E_j is a 3-adic unit, so F_j is primitive and its
coefficient norm is at least 3^S_j. On the three-phase tape,
S_j=j+phi(j-1)=j^2/6+O(j), T_j=S_j+j+d_j-1. Therefore

    v2(F_j(rho))-log2||F_j||_1
        <=-(log2(3)-1)*j^2/6+O(j).

For the automatic depth tape the quadratic coefficient is instead
-(log2(3)-1)/2. Uncombined products have the analogous negative
cost by Gauss's lemma. Coefficient cancellation and common content in
combinations are outside this conclusion.

The exact degree-one and degree-two tests combine two successive forms,
then divide complete content and test bounded combinations. The best
linear and degree-at-most-two margins are respectively (4,10),(0,0),
(-45,-45),(-248,-248) on the three-phase tape at j=7,14,28,56.
The automatic tape gives (8,17),(-17,-17),(-157,-157),(-774,-774).
Primitive recombinations are new forms; their membership in the old
lattice is not assumed. These observations do not refute all combinations.

## Scalar Pade costs and the real place

The scalar test uses numerator degree n-1 or n, denominator degree n,
and both shift directions. Its best V-H margins at n=14,28,56 are
(-20,-114),(-1204,-511),(-4770,-10121), respectively. The formal
multiplier-five control at n=14 gives (-111,-227). The roots of these
reported forms are negative, so height, rather than positive-bank
nonvanishing, is the finite obstruction.

A specific leading cost model can be ruled out exactly. Put a=log2(3),
0<=x<=1, x>=1/(L+1), L an integer at least one, and t>=0. Its
normalized gain, even after omitting an additional nonnegative cost, is

    f=t*(1-a*x)+(1-x)^2/(6L)-a/6-(3/2)*L*(a-1)*t^2.

For L>=2, |1-a*x|<=1 and maximization in t give
f<=a/6*(1/(L*(a-1))-1)<0, since a>3/2. For L=1, the model
uses t>=0 and x>=1/2, giving
f<=t/4-3t^2/4+1/24-1/4<=-3/16.
Thus the full model, with t>=0 in both cases, fails. Its generic
dimension and height charges are not lower bounds for all constructions.

The real identity for the reset recurrence is

    m_j=(M+beta)*3^S_j/2^T_j-tau_j,
    beta=sum_(l>=0)2^T_l/3^S_(l+1),
    tau_j=sum_(l>=j)2^(T_l-T_j)*3^(S_j-S_(l+1)).

For the three-phase tape, successive terms of tau_j have ratios
2*(2/3)^d_(l+1), so eventually

    3^(-d_j)<=tau_j<=3^(-d_j)/(1-2*(2/3)^d_(j+1)).

The error tends to zero, but its negative logarithm has order j,
whereas log2(3^S_j/2^T_j) has order j^2. This identity supplies no
fixed power-saving approximation exponent or exclusion of an integer M.
No real and 2-adic series values are identified.
