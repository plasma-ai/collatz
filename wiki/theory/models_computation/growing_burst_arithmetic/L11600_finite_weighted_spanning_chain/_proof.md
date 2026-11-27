---
name: theory/models_computation/growing_burst_arithmetic/L11600_finite_weighted_spanning_chain/_proof
title: "Proof of L11600"
desc: "Complete author argument at the displayed scope."
tags: []
sources: []
created: 2026-10-29T09:07:23Z
updated: 2026-10-29T09:07:23Z
---

# Proof of L11600

***

Put z_h=sum_i a_i*y_(b+h-i). Each kernel row satisfies q*z_(h+1)=p*z_h for L transitions. Integrality and coprimality imply q^L divides z_0, the conductor also recorded in L8204. Since y_j<=(y_0+1)r^j,

    |z_0| <= (y_0+1)r^b H_theta(a).

Every row in the assumed family has z_0=0. Rational spanning makes the entire source row vanish on the rational kernel. Row-space duality therefore gives a nonzero polynomial F_t of degree at most L_t-1 with

    y_j=F_t(S)e_j,  1<=j<=N_t+1.

Here S shifts forward. The nonzero polynomial P_t=(qX-p)F_t-c has degree d_t=deg F_t+1, between 1 and L_t, and annihilates e_j for 1<=j<=N_t. Its leading coefficient extends the first d_t entries to a rational sequence agreeing with the actual word through N_t+d_t. Its generating function has numerator degree less than d_t and denominator degree at most d_t, with nonzero constant denominator. No nonzero constant coefficient of P_t is required; zero characteristic roots and initial transients are allowed.

At adjacent scales both extensions agree with the actual word for at least d_t+d_(t+1) digits, because d_(t+1)<=L_(t+1)<=N_t and d_t<=N_(t+1). Their cross-multiplied difference has numerator degree less than this sum, hence is zero. All extensions are one rational sequence. Its minimal forward recurrence length h is at most L_1 and at most d_s.

The states W_j=(e_j,...,e_(j+h-1)), 1<=j<=N_s+1, are binary. They form a Krylov sequence under one rational companion matrix. If their full span has dimension d<=h, its first d states are independent and span all subsequent states: the first dependence is preserved by applying the same shift. At the last scale, F_s(S)e_j is a linear functional on these states. Choose d coordinates on which W_1,...,W_d form a nonsingular binary integer matrix. Its determinant has absolute value at least one. Cramer's rule and the elementary cofactor bound d^(d/2) give a representing functional v with

    ||v||_1 <= d^2 d^(d/2) y_d
              <= h^(2+h/2)(y_0+1)r^h.

This bounds y_j at every retained binary state. Since y_j>=y_0*r^j and (y_0+1)/y_0<=2,

    r^(N_s+1-h) <= 2 h^(2+h/2).

Increasing h to L_1 only weakens this inequality, proving the assertion. On an infinite gluing chain it is impossible with h bounded.

For the finite corollary, an L by N+1 binary matrix of rank rho has a rational-spanning family of integer kernel rows given by Cramer's rule. Each coefficient is bounded by rho^(rho/2)<=(N+1)^(L/2); rank zero uses unit vectors. Thus

    H_theta(a) <= p/(p-q) * (N+1)^(L/2).

The evidence checks every N from 452 through 1899 with B=3*2^453 by the exact strict inequality

    B^2*p^(2N+4)*(N+1)^L < (p-q)^2*q^(2L+2N+2).

This makes those spanning rows cheap for every y_0+1<=B. The same certificate checks

    p^(2*(1900-339)) > 4*339^(339+4)*q^(2*(1900-339)),

contradicting the state bound with L_1=339. The largest required state is y_(1900+1424), so3324 transitions suffice. These integer comparisons are the finite computational part of the claim. No uniform estimate in an unbounded source parameter is inferred.
