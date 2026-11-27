---
name: theory/spine_potential/paid_excursion/L12951_critical_tight_source_consumer/_proof
title: "L12951: Critical tightness and polynomial Hilbert costs retain the source"
desc: "Critical tightness and polynomial Hilbert costs retain the source."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# L12951: Critical tightness and polynomial Hilbert costs retain the source

***

For the shortcut map, X_n=T^(4n)(m), O_n is the number of odd
steps through time 4n, and

    16X_(n+1)=3^(O_(n+1)-O_n)X_n+b_n,
    lambda_(4n)=3^O_n/16^n,  Y_n=X_n/3^O_n,
    g_n=b_n/3^O_(n+1),  Gamma_n=16^n Y_n,
    h_n=Gamma_(n+1)-Gamma_n=16^n g_n.

The literal carry list, in parity lexicographic order, is
0,8,4,20,2,14,10,38,1,11,7,29,5,23,19,65. Every finite relation
retains the original source and the complete terminal record. The shift is
(Lv)_n=v_(n+1). A positive coefficient survivor has lambda_u>=1 for every u.

## 1. Compactness with an arbitrarily slow proper weight

For a finite original integer relation c killing rows i<h, let its
actual source be S=sum c_j X_j!=0 and set

    beta_j=c_j lambda_(4j)/S.

Then sum beta_j Gamma_j=1 and sum beta_j h_(i+j)=0 for i<h. These are
exact original-source identities, with all selected columns included.

Let w_j>=1 be fixed, with w_j tending to infinity, at any rate. If at
unbounded heights h there are finite original relations satisfying

    sum_j |c_j| lambda_(4j) w_j / |S| <= C_m,           (TW)

then the beta vectors are uniformly bounded and tight in l1:

    sum_(j>=J)|beta_j| <= C_m / inf_(j>=J) w_j ->0.

A coordinatewise subsequence therefore converges in l1. Since Gamma_j
and each fixed shifted h_(i+j) are bounded, the actual source pairing
and every row pass to the limit. The limiting beta gives the conserved identity of L12949 at d=1: sum beta_j Gamma_(n+j)=1
for all n, by telescoping its vanishing carry rows. L12949 then excludes
a positive survivor using L11424.

For degree d, use the corresponding normalized tensor and any fixed
proper weight on its multi-index set (outside every finite set the
weight tends to infinity). The same strong l1 compactness passes the
source and conservation identities and feeds L12949.

Thus the fixed strict exponential margin of L12945 can be replaced by
any prescribed slowly diverging weight, or directly by bounded critical
l1 cost and uniform tightness. This is a change of sufficient norm,
not a proof of its arithmetic bound. It is strictly a weaker functional
norm condition on arbitrary coefficient families; on literal survivor
data every successful universal supplier still implies the whole target.

Conversely, a bounded tight family in l1 has a bounded moment for some
proper weight. Choose J_l increasing so that all tails beyond J_l have
mass at most 2^(-2l), and put w_j=2^l between J_l and J_(l+1), with
weight 1 on the initial finite set. Summing the tail bounds gives a
uniform finite weighted norm. The weight can depend on the one source,
but it is fixed across its horizons.

## 2. Polynomial Hilbert costs and their exact boundary

Let u_j>0 be fixed and sum_j u_j^(-2)<infinity. If finite relations at
unbounded heights have

    sum_j (c_j lambda_(4j) u_j/S)^2 <= C_m^2,          (HC)

then their critical coefficients beta are bounded and uniformly tight:

    sum_(j>=J)|beta_j|
      <=C_m (sum_(j>=J)u_j^(-2))^(1/2) ->0.

Therefore HC also feeds L12949. The simple choice u_j=j+1 is enough. More
generally u_j=(j+1)^p works for p>1/2. No exponential weight is needed.
The statement retains actual S and all original lambda values; replacing
S by an assumed source 16^h is not allowed.

The square-summability condition on reciprocals is necessary for this
general Hilbert compactness mechanism. Suppose instead sum u_j^(-2)
diverges, and use a nonrational literal control with Gamma_j->Gamma>0.
At each fixed h, its source and h carry rows are independent on some
fixed finite set of columns. A dependence among carry rows gives a finite
recurrence. A relation Gamma=sum_i a_i L^i h, after applying L-1,
gives h=sum_i a_i(L^(i+1)-L^i)h, a nonzero recurrence since its
polynomial has value one at 1. Both contradict nonrationality. On a far interval [J,K] set

    beta_j = Gamma_j/(u_j^2 Z),
    Z=sum_(j=J)^K Gamma_j^2/u_j^2.

The source is exactly 1 and the squared Hilbert cost is 1/Z. For fixed J,
Z can be arbitrarily large. Its first h carry residuals tend to zero as
J tends to infinity: Gamma_j is bounded below and h_(i+j) tends to zero,
while sum beta_j is uniformly bounded. Restore all h rows and the source
on the fixed independent columns; those corrections tend to
zero in every fixed finite-dimensional weighted norm. Thus the finite
height infimum is zero. If the u_j^2 are rational, all coefficients are
rational and can be cleared to exact literal relations. In particular
u_j=1 and u_j^2=j+1 give exact rational boundary controls.

This is a formal-word control and supplies no ordinary positive survivor.
It proves that the missing source mass cannot be recovered below the
Hilbert threshold just by enforcing exact finite rows.

## 3. Arithmetic standing and controls

The all-odd formal word admits a finite conserved linear form, hence
finite costs for every proper weight and every Hilbert weight above.
The polynomial and exponential aperiodic literal controls do not:
they have nonrational G and finite positive Gamma. For any of them,
bounded critical norms can coexist with source escape; bounded tight
norms cannot. The square-root nonliteral walk remains a counterexample
to nonlinear L12949 without the finite literal alphabet.

Negative expanding cycles have Gamma=0. Native five must use its own
multiplier in lambda and h, and no arithmetic upper supplier is asserted
there. Ordinary positive integrality enters the final L11424 contradiction
and the fixed-source admission that an upper supplier must exploit.

L12953 gives exact orthogonal energy accounting for this polynomial cost.
The present compactness argument makes that cost sufficient; it does not
bound it.
