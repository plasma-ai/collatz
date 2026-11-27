---
name: theory/models_computation/annular_gluing/L9290_cubic_finite_horizon/_proof
title: "All-original finite cubic horizon"
desc: "A finite small-original check and monotone coefficient bounds prove the cubic inequality through time 2965 for all originals."
tags: []
sources: []
created: 2026-10-28T05:27:32Z
updated: 2026-10-28T05:27:32Z
---

# All-original finite cubic horizon

***

Fix N=2^20. The retained entry point computes the first descent of every
odd 3<=p<N, using the exact native map and integer comparisons

\[
p^3 3^t-2^{A_t}\min(p,n_t)^3\ge pt3^t.
\]

It checks 524287 originals and 1825738 odd steps. Every first descent
in that range is finite and every comparison through it passes. Exhausting
the computation's step cap is a failure, not a passing result. This
settles the claimed horizon for all p<N. The following argument covers
every p>=N; no finite enumeration of large originals is used.

## Before the first coefficient crossing

At time t>=1 put alpha=3^t. Let L be the largest power of two below
alpha and U=2L the least power above it. Let tau be the first time
2^A_t>3^t, if it occurs. At times t<tau one has
x_t<=L/alpha<1. Also n_t=(p+C_t/alpha)/x_t>p, so no actual descent
can precede tau. For p>=N, the censored cubic inequality follows from

\[
N^2(\alpha-L)-t\alpha\ge0. \tag{F1}
\]

Indeed p^2(1-x_t)>=N^2(1-L/alpha)>=t.

## At the first coefficient crossing

At tau=t all prior cumulative valuations satisfy
A_i<=floor(log2(3^i)). Define the exact word-majorant carry by

\[
C^{\max}_0=0,\qquad
C^{\max}_t=3C^{\max}_{t-1}+2^{\lfloor\log_2(3^{t-1})\rfloor}.
\]

The affine carry recurrence proves C_t<=Cmax_t. At the crossing,
2^A_t>=U and n_t=(alpha*p+C_t)/2^A_t. Thus

\[
x_tn_t^3=\frac{(\alpha p+C_t)^3}{\alpha 2^{2A_t}}
 \le\frac{(\alpha p+C^{\max}_t)^3}{\alpha U^2}.
\]

It suffices to prove

\[
F_t(p)=\alpha U^2(p^3-pt)-(\alpha p+C^{\max}_t)^3\ge0. \tag{F3}
\]

After dividing by p^3, the expression is
alpha*U^2-alpha^3 minus a sum of positive constants times 1/p,
1/p^2 and 1/p^3. It is increasing for p>0. Therefore F_t(N)>=0
suffices for every p>=N. This yields CP at the crossing. Since x_t>1
and p^3-x_t*n_t^3>=pt>0, it also forces n_t<p. Hence this first
coefficient crossing is the first actual descent whenever it is within
the checked horizon.

## Exact finite obligations and scope

The retained entry point evaluates F1 and F3 in integers for every
1<=t<=2965; both are nonnegative. The case t=0 is equality. Combining
these coefficient comparisons with the small-original check proves
the statement through min(2965,sigma(p)) for every odd p>1.

At t=2966, U=2^4701, F1 remains positive and F3(N)<0. The proof stops
at a failed sufficient majorant, not at an orbit counterexample.
For comparison, replacing Cmax_t/alpha by the coarser t/3 gives

\[
27U^2(N^3-Nt)-\alpha^2(3N+t)^3\ge0, \tag{F2}
\]

which first fails at t=2301, U=2^3647. Both failure boundaries are
recomputed by the evidence. Neither may be turned into an unbounded
claim by resetting the original or repeating the finite horizon.

The target beyond this finite statement is the open
[[theory/models_computation/annular_gluing/L9289_censored_cubic_price/_index|censored cubic inequality]].
Original-compatible carry tests at the two majorant failures are described
in the [[research/models_computation/annular_gluing/coupled_payment/return_interactions|research continuation]].
