---
name: theory/g2_divergence/L10295_cycle_ratio_charge_obstruction/_proof
title: "Positive asymptotic cost of the cycle ratio charge: argument"
desc: "A particular time-outer Jensen charge has positive limiting cost on the fixed source-1 cycle, despite a uniform full-density mass bound."
tags: []
sources: []
created: 2026-10-28T19:50:00Z
updated: 2026-10-28T19:50:00Z
---

# Positive asymptotic cost of the cycle ratio charge: argument

***

All circle measures are normalized. The filter h=1-s^2 has constant 1
and total energy ||h||^2+||hF_N||^2+||hD_N||^2<=10 for every N>=1:
for N>=2 the three terms are 2,4,4, and for N=1 they are 2,2,2.
Jensen in time and space gives W_N<=log 10.

For fixed u, construct the normalized time outer factor p_A with
|p_A|^2 b_A=exp(integral_s log b_A). Testing it against b_B and applying
Jensen gives

    integral_s log b_B-integral_s log b_A
       <=log integral_s(b_B/b_A).

Integration in u proves the asserted upper charge. Its cumulative cost
is the issue. For N=2K write s=exp(i theta), u=exp(i phi), z=s^2 and

    Q=4+2cos theta+2cos(theta+phi), d=|1-z|^2,
    r_K=(d+Q|1-z^(K+1)|^2)/(d+Q|1-z^K|^2).             (1)

These formulas retain the complete even prefixes:
F_(2K)=(u+s u^2)D_K(s^2), D_(2K)=(1+s)D_K(s^2).
The ratio in (1) and its reciprocal are at most 12 uniformly. Indeed,
write b=1+Q|D_K|^2, replace D_K by D_K+z^K, and bound the cross term
using 2t/(1+t^2)<=1 and Q<=8. This gives 1+sqrt(8)+8<12;
subtracting the unit term gives the reciprocal estimate. The same bound
holds with an independent fast phase in (1), because
|(1-z e^(i psi))-(1-e^(i psi))|=sqrt d.

Away from theta=0,pi the independent-phase expression is continuous.
Cut out small neighborhoods of these two points and approximate uniformly
by trigonometric polynomials. For each polynomial, integration of the
substitution psi=2K theta removes every nonzero fast Fourier mode for all
sufficiently large K. The uniform ratio bound controls the removed arcs.
Thus for each phi the inner integral converges to its independent-phase
average. The elementary integrals of (A-B cos psi)^(-1) and
cos psi/(A-B cos psi) give, for fixed theta,phi,

    mean_psi r =1+(1-cos(2theta))
                    [(d+2Q)/sqrt(d^2+4dQ)-1].          (2)

The expression is at least 1. On theta in [pi/3,2pi/3], Q>=1,
d<=4 and 1-cos(2theta)>=3/2. Since

    (d+2Q)/sqrt(d^2+4dQ)>=3/(2sqrt(2))>21/20,

the normalized theta average of (2) is strictly greater than
1+(1/6)(3/2)(1/20)=81/80, uniformly in phi. The uniform bounds
1/12<=r_K<=12 allow bounded convergence through the logarithm and the
outer phi integral. This proves the asserted limiting lower bound.
Finally log(81/80)>=1/81>1/100, using log(1+x)>=x/(1+x).

The actual cycle has full-pd even cuts of depth 1. It is not legitimate
to delete it from a purported universal shallow-return mass supplier.
On the other hand it is not a divergent counterexample. The completed
signed refund and finite-slack construction can accept this cycle, so
this obstruction is confined to the specific q_K payment rule.
