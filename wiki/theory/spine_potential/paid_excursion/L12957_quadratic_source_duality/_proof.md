---
name: theory/spine_potential/paid_excursion/L12957_quadratic_source_duality/_proof
title: "L12957: Quadratic source duality and dependence on the real start"
desc: "Quadratic source duality and dependence on the real start."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# L12957: Quadratic source duality and dependence on the real start

***

Use the literal notation of the compactness research argument,
and assume sup 16^n|g_n|<infinity, Y_n=O((n+1)16^(-n)), and r>1/16.
On symmetric arrays indexed by j,k define the weighted c0 norm
sup|v_jk|r^(-j-k), tending to zero off finite sets. Put

    R=Y tensor g+g tensor Y+g tensor g,
    D=L tensor L,   256D(Y tensor Y)=Y tensor Y+R.

For finite symmetric a with <a,Y tensor Y>=1 and <a,D^i R>=0 for i<h,
the minimum sum|a_jk|r^(j+k) is the reciprocal distance from Y tensor Y
to span{D^iR:i<h}. The distance proof of L12948 applies to this weighted
countable-index c0 space, including fixed-column constraint restoration.
Thus these costs are uniformly bounded exactly when there is a symmetric
a in weighted l1 obeying those constraints for every i. Symmetrization
preserves the source and constraints and does not increase the norm.
If c_jk=16^(-j-k)a_jk, the telescoping identity gives precisely

    q(n)=sum_jk c_jk Gamma_(n+j)Gamma_(n+k)=1.

At finite width, rational points are dense in the affine feasible set.
Undoing the factors 3^(O_j+O_k) and clearing denominators gives actual
integer quadratic relations of L12940 with their nonzero original source.

## Dependence on the real start

Fix the word and vary its real start, adding a constant delta to every
Gamma_n. Write B_j=sum_k c_jk and A=sum_j B_j. If the same c makes q(n)
constant for two distinct starts, subtraction shows sum_j B_j Gamma_(n+j)
is constant. Taking differences gives

    sum_j (16^j B_j)g_(n+j)=0.

The coefficients 16^j B_j have finite l1_r norm, since
sum|B_j|(16r)^j<=sum|a_jk|r^(j+k) and 16r>1.
Nonrationality and L12948 force B=0, hence A=0. The quadratic then
depends only on differences of the Gamma coordinates. If Gamma_n tends
to finite Gamma, setting epsilon_n=Gamma-Gamma_n gives
|q(n)|<=epsilon_n^2 sum|c_jk|, so this constant is zero. A conserved
value one on such data therefore cannot be shared by two real starts.

For a conserved value one at one start, dominated convergence gives
A Gamma^2=1. Expanding at the limit gives

    sum_j B_j epsilon_(n+j)=O(epsilon_n^2),
    sum_j B_j=Gamma^(-2)!=0.

The coefficients are absolutely summable. L12949 shows that on literal
nonnegative carry data this approximate annihilation already forces a
finite recurrence. Thus the quadratic consumer is available; obtaining
a bounded actual-source family remains the arithmetic gap. The real
translation argument alone neither admits the word as an integer orbit
nor supplies an upper price.

For an exact second-order identity, put D_nj=epsilon_n-epsilon_(n+j).
Expanding around Gamma-epsilon_n and using A Gamma^2=1 gives

    (2Gamma-2epsilon_n) sum_j B_j epsilon_(n+j)
      = -A epsilon_n^2 + sum_jk c_jk D_nj D_nk.

Every sum is absolutely convergent. This identity records the source
value as well as the second-order bound; it supplies no estimate producing
such a conserved quadratic from positive-integer admission.
