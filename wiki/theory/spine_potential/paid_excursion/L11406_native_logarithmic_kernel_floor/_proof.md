---
name: theory/spine_potential/paid_excursion/L11406_native_logarithmic_kernel_floor/_proof
title: "L11406: Proof"
desc: "Complete finite admission, rational-power isolation and degree descent give a logarithmic lower bound on every integer kernel relation."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L11406: Proof

***

First take E=1. Let a positive integer native source be admitted through e_(M+J-2),
with endpoint N=M+J-1. Suppose an integer L>=1 satisfies

    (Z_0+1)L rho^(J-1) <= q^M,                           (I2)
    2L p^(G_L) < Z_0 rho^M.                              (I3)

Then ker_Z A_(M,J) has no nonzero c of l1 norm at most L. No
normal-index hypothesis is needed for this statement.

Proof: L11401 and (I2) force S_0=sum c_j Z_j=0, and hence S_i=0
for i=0,...,M. Put xi_N=Z_N rho^-N. Positivity gives xi_N>=Z_0,
and the complete terminal recurrence gives

    0 <= xi_N rho^n-Z_n <1,         0<=n<=N.

Using S_M=0 and P_c(x)=sum c_j x^j, one obtains

    |P_c(rho)| <= L/(Z_0 rho^M) < (1/2)p^(-G_L).

By L11405, P_c(rho)=0. Gauss's lemma for the primitive linear
polynomial qx-p gives P_c=(qx-p)R with R in Z[x]. Its coefficient
l1 norm is bounded by

    ||R||_1 <= ||P_c||_1/(p-q) <= L,                      (I4)

because division by -p(1-(q/p)x) has absolutely summable coefficient
norm 1/(p-q). This estimate is for the finite polynomial quotient;
the convergent formal inverse supplies a valid upper bound.

Let T_i=sum R_j e_(i+j). The kernel equations for c say
qT_(i+1)=pT_i for i<M. Consequently q^M divides the integer T_0.
But |T_0|<=||R||_1<=L<q^M by (I2), so T_i=0 for i=0,...,M.
Thus R is a kernel vector for A_(M+1,J-1), with the very same
endpoint N. Both (I2) and (I3) only improve when M increases and
J decreases. Repeating the argument strictly lowers polynomial degree.
A nonzero constant cannot evaluate to zero, a contradiction.

For J=2M, q^3>p^2, and one unchanged Z_0, take any

    0<kappa<1/log A,       L=floor(kappa log M).

For this asymptotic application choose
B_L=ceil(log(2L)/log rho). Condition (I2) holds eventually because its exponential margin is
M log(q^3/p^2), while log L is smaller. Also
G_L=O(log L * A^L)=o(M), so (I3) holds eventually. Therefore every
nonzero native kernel vector eventually satisfies

    ||c||_1 > floor(kappa log M).                         (I5)

The permissible A values for the three rows are19,9,118. The threshold
retains the original Z_0. An offset-one Hankel application uses the
same fixed shifted original Z_1 and the corresponding full endpoint.
There is no source reset at growing horizons.

For a fixed general alphabet 0<=e_n<=E, replace
Z_0+1 in (I2) by Z_0+E and 2L in (I3) by 2EL. The endpoint
error is less than E, and the quotient argument uses |T_0|<=E L.
The first condition still makes this strictly less than q^M. The same
logarithmic asymptotic restriction follows for every fixed E.

The alphabet E remains fixed in the asymptotic assertion. At fixed E, the same estimates of G_L and the original-source margin prove that assertion. The proof uses no normal-index assumption and retains the same terminal state in every degree-descent step.

A full-alphabet positive ceiling orbit satisfies this restriction; it is not a binary-specific upper-price theorem. Negative fixed cycles fail positivity, and the 3/2 and native-five 25/8 controls have q^3<p^2, so the asymptotic passage through the first paid inequality is unavailable.
