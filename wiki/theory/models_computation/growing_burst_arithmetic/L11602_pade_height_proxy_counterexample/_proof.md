---
name: theory/models_computation/growing_burst_arithmetic/L11602_pade_height_proxy_counterexample/_proof
title: "Proof of L11602"
desc: "Complete author argument at the displayed scope."
tags: []
sources: []
created: 2026-10-29T09:07:23Z
updated: 2026-10-29T09:07:23Z
---

# Proof of L11602

***

The kernel equations are a_t+a_(t+2)+a_(t+3)=0 for 0<=t<L. Propagate each of the three unit initial states, and add the free coordinate units at indices L+3,...,N. The leading coefficient 1 makes this an integral basis.

For theta=128/243, put D=1-theta-theta^3>0. Summing absolute values of the recurrence with weights theta^j gives, including any finite truncation,

    D H_theta(a) <= (1-theta)|a_0|
                    +theta(1-theta)|a_1|+theta^2|a_2|.

The three initial units and all free units consequently have norm at most(1-theta)/D=6790635/4693483.

The word polynomial is E=X^(N-2)(1+X+X^3), at precision M=N+1+L. Division of X^M by E has quotient Q_L and remainder of degree at most N. Hence A=-Q_L, with its corresponding remainder, is a relevant Pade pair of maximum degree at most N. Q_L is integral and monic, so already primitive.

Write 1/(1+X^2+X^3)=sum c_j X^j. Reversed polynomial division gives

    Q_L=sum_(j=0)^L c_j X^(L-j).

The cubic 1+X^2+X^3 has exactly one real root alpha, with 7/5<|alpha|<3/2, and two nonreal conjugate roots of modulus |alpha|^(-1/2). Its critical values are positive, and the cubic changes sign between-3/2 and-7/5, which verifies these assertions using the product of roots. All roots are simple. The reciprocal's partial fraction coefficients are nonzero. Its nonreal modes have size |alpha|^(j/2), and its real mode decays. Two adjacent real coefficients determine the rotating nonreal mode through a fixed invertible real matrix; the nonzero imaginary part gives invertibility. Therefore

    max(|c_L|,|c_(L-1)|) >= C_0*|alpha|^(L/2)

for a positive constant and all sufficiently large L. The two coefficients occupy powers 0 and 1 of Q_L, so its weighted norm is at least min(1,theta) times that maximum. This proves the exponential lower bound.

The last minimum stays bounded by the explicit integral basis, while even one of the proposed primitive denominators has positive linear logarithmic growth. This defeats the stated proxy. The words change with N; no infinite positive integer chart path is constructed or excluded.
