---
name: theory/g1_tower/L3288_positive_linear_cone/_proof
desc: |
  A rounded Gauss fundamental cell supplies a positive vector; rational
  evaluation and aligned determinant minors prove the converse and index bounds.
tags: []
sources: []
created: 2026-10-26T18:50:12Z
updated: 2026-10-26T18:50:12Z
---

# theory/g1_tower/L3288_positive_linear_cone/_proof

***

Use the notation of the statement, with v2(0)=infinity. The minimum
P_U exists, since (a,b)=(2^U,2^U) is admissible. The determinant
of Lambda_U is 2^U, as is seen from the basis (1,-N),(0,2^U)
for any integer N congruent to rho modulo 2^U.

## The positive cone

For every rho, use a Gauss basis of Lambda_U and let lambda_U
be its shortest Euclidean length. As in L3286, each basis vector has
1-norm at most 2*2^U/lambda_U. Put R equal to half the sum of their
1-norms. Then 1<=R<=2*2^U/lambda_U. Round the basis coordinates of
(2R+1,2R+1) to the nearest integers. The resulting lattice vector
is within R in each ordinary coordinate, hence has strictly positive
coordinates and norm at most 6R+2<=8R. Consequently

    P_U<=16*2^U/lambda_U.

If rho is irrational, the nested-lattice argument in L3286 gives
lambda_U tending to infinity: a bounded shortest length would repeat
one nonzero integer vector along unbounded U, forcing an exact rational
root. Conversely a rational center has one fixed nonzero vanishing
linear form. If rho=r/t<0 in lowest terms with t>0 odd,
the fixed vector (a,b)=(t,-r) is positive and vanishes exactly.
If rho=r/t>=0, the integer ar+bt is positive, divisible by 2^U,
and at most max(r,t)*(a+b), so P_U>=2^U/max(r,t). This proves both
directions, including rho=0.

For n=1 the odd-run defect D_1 is zero, so the two-state actual
padded lattice is exactly Lambda_U. The cone refinement therefore
applies to the actual odd-run construction, not merely an invented
ambient lattice. It still does not identify a seed satisfying H1
with a positive integer or exclude such an identification.


## Aligned unions


Let L_j=c_j+b_j X be primitive, v_j=v2(L_j(rho)) positive and finite,
with at least two distinct v_j. Then b_j is odd. Fix two independent initial
forms and let d0 be the odd part of their determinant. For a finite
prefix with V=max v_j and at least two distinct valuations, let

    Gamma_V=sum_j Z*2^(V-v_j)*L_j,
    Lambda_V={c+bX:v2(c+b*rho)>=V}.

Once the fixed pair is included,

    Gamma_V subset Lambda_V,
    v2([Z^2:Gamma_V])=V,
    [Lambda_V:Gamma_V] is odd and divides d0,
    d0*Lambda_V subset Gamma_V.

For different v_i,v_j, the determinant equals
b_j L_i(rho)-b_i L_j(rho), so its valuation is min(v_i,v_j).
An aligned pair containing a maximal-valuation form therefore has
determinant valuation V. Every aligned determinant has valuation at
least V. The index is the gcd of the 2-by-2 minors, proving its dyadic
valuation. Its odd part divides the odd determinant of the fixed pair,
since alignment multiplies only by powers of two. The finite quotient
of Lambda_V is killed by its order, which divides d0.

This proof applies equally to rational and irrational centers.
For rho=1, take L_v=X+(2^v-1) at consecutive positive v. The aligned
union is the whole Lambda_V, yet every strictly positive coefficient
form in it has norm at least 2^V. Thus even exact saturation supplies
no growing positive-cone margin by itself.
