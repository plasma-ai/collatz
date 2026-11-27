---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/volume_scope
title: "Native volume telescoping and forced multiplicity"
desc: "Exact image-volume identities, failed pointwise and positivity shortcuts, and the price of forcing rational roots."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T02:57:58Z
---

# Native volume telescoping and forced multiplicity

***

The complete finite exact sequence and volume identities are proved in
[[theory/models_computation/growing_burst_arithmetic/L8182_paid_native_integral_descent/_proof|L8182's argument]].
For a good order m and T=2m they retain the entire integer image lattice,
all its two-square minors, and the full native denominator at each aspect.
The kernel covolumes telescope. This does not control the image's
relative position with respect to the source-zero line.

## Pointwise and cumulative volume tests

Multiplication by Pz-Q has safe bounds (P-Q)^d and (P+Q)^d on
polynomial d-dimensional volume. The stronger pointwise lower bound P^d
is [[theory/models_computation/growing_burst_arithmetic/L8184_native_pointwise_volume_bound/_index|false on native data]].
Positivity also does not imply a zero-loss cumulative bound
([[theory/models_computation/growing_burst_arithmetic/L8185_positive_chain_volume_amortization/_index|L8185]]).
The fully native cumulative assertion is
[[theory/models_computation/growing_burst_arithmetic/L8186_native_cumulative_volume_bound/_index|refuted by a balanced m=12 example]]
with all 48 complete conductors and all 168 literal steps noncontracting.
Its normalized product has logarithm approximately -0.0624822 bits.
The 356 good balanced and 80 arbitrary-conductor passing tests remain
finite domains; they do not override this exact counterexample.

Even a loss estimate must retain the source-zero direction and its lift.
The lattice {(a,c): aV+c=0 mod2^b} has determinant 2^b, contains (1,-V),
and forces every nonzero row to have l1 height at least 2^b/V.
[[theory/models_computation/growing_burst_arithmetic/L8187_native_relative_image_saturation/_index|L8187]]
identifies this very lattice as the odd-saturated whole image of balanced
odd-good native banks. Primitive saturation alone does not buy escape.

## Exact loss balance on balanced banks

Let gamma_t be the actual multiplication factors, J_t the two-dimensional
Jacobian of Phi on K_(2m-t-1,t), and I_t=D_n Phi(K_(2m-t-1,t)). Define

    L_m=(m^2-m)log2 P-sum_t log2 gamma_t,
    H_m=sum_t log2 J_t+2m^2 log2(P/Q).

The early denominator is D_n=P^(2m-t). The native uniform precision is
beta_t=14m+kappa_t, where kappa_t is the minimum of the retained
k_(2(T-i))-k_0. Without a final endpoint chart guard its range is
[-2,1]; with the integral final z_T of L8187 it is [-1,1]. A balanced
prefix alone does not prescribe the next k, which may be one.
L8182's exact image telescope gives

    0 <= sum_t log2(det I_t/2^beta_t)
       = 2m log2 P+H_m+L_m-sum_t kappa_t.                (V)

Indeed the denominator sum contributes (3m^2+m)log2 P, the leading
multiplication volume contributes (m^2-m)log2 P, and the real Jacobians
contribute -2m^2 log2(P/Q). All quadratic terms cancel.

For any auxiliary formal binary extension set
q_infinity=c sum_(j>=0)v_j lambda^j, c=4/(P*2^k_0). Its tail bounds the
finite coefficient vectors without claiming any native infinite extension:

    B_i-q_infinity A_i
      =-c lambda^(2m)sum_(j>=0)v_(2m-i+j)lambda^j.

Consequently

    J_t <= B0 sqrt(n+1)lambda^(2m),
    B0=43c/((1-lambda)sqrt(1-lambda^2)).

Even granting L_m<=C m, this only gives
H_m<=m log2 B0+(1/2)sum_t log2(2m-t), leaving positive linear and
m log m terms. A successful compression estimate would need, at some
actual good order, H_m+L_m<sum kappa_t-2m log2 P. No such estimate is
proved. Naming this sufficient inequality does not supply it.

On the native example the exact sum of image-index excesses is
approximately +136.95561 bits. All that index is odd by L8187.
Replacing I_t by its odd saturation changes the telescope by those
index costs and leaves precisely the congruence index, with no negative
margin. The [relative-image analysis](relative_images.md) retains the
next useful operation and its unproved lift-height estimate.

## Forced rational-root multiplicity

At a good order m, set n=2m-t-1 and M=m-t, and require

    p=(Pz-Q)^M r, deg r<=m-1, p in K_(n,t).

There are t constraints on m integer coefficients after clearing their
denominators, so nonzero candidates exist for t<m. During the first M
divisions the slope A stays zero. If every intercept B also vanished,
the exact sequence would place the nonzero final quotient in
K_(m-1,m)=0. Hence some intermediate affine row is a nonzero constant.
Its primitive row is (0,+1) or (0,-1), with certificate at most zero.
No such initial p has C(p)>0: the positive local increment would preserve
positive charge to that impossible constant row or the zero final kernel.

First tests at m=6, t=0,2,4 on 27, 17*2^40-1 and the full primitive
short chain r=4 all give a nonzero constant at the first stage. The initial
charges range from -112.54 to -56.31 bits; the primitive gains are zero
or -1. The construction removes the source coefficient instead of buying
an inexpensive direction transverse to the source-zero line.

The generic first-vector guarantee also pays the initial multiplicity.
For balanced pairs the increment matrix, after a common scale, has entries
34 or 43. Multiplication by (Pz-Q)^M bounds the residual matrix entries
by 43(P+Q)^M. Pigeonholing m coefficients against t constraints at fixed
theta=t/m<1 gives

    log2 ||p||_1 <= m log2(P+Q) + O_theta(log m).

Here beta=14m+O(1) and D_n=P^(2m-t). Consequently the conservative
charge guaranteed by this estimate has linear coefficient

    14-(2-theta)log2 P-log2(P+Q)
      < 14-log2(243)-log2(371) = -2.4600878802... .

This is a negative guarantee from an upper bound on construction cost,
not an upper bound on the best possible charge. It refutes neither every
multiplicity method nor the native source-conditioned input. It prevents
counting the per-division reward while omitting the initial root cost.

Post-mortem: telescoping and paid division remain exact operations.
The native zero-loss premise is false; its loss balance has no automatic
negative margin. The surviving input must jointly control source-sensitive
relative minima, integral lift heights and coverage of a genuinely
nonzero evaluation on the same ordinary positive source.
