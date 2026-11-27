---
name: theory/models_computation/fixed_source_rigidity/L11305_normal_window_nonvanishing/_proof
title: "L11305: a single normal window forces a useful value \u2014 proof"
desc: "The natural 2-adic state coefficients forbid column membership; integer cheap spanning then contradicts the full divisor floor."
tags: []
sources: []
created: 2026-10-29T19:00:00Z
updated: 2026-10-29T19:00:00Z
---

# L11305: a single normal window forces a useful value — proof

***

Write beta=q/p and Y=(y_(m+r))_(r<N). Reversing N recurrence steps in each row gives

    Y=M mu+beta^N Y_next, mu_i=-(c/p)beta^i,
    Y_next=(y_(m+N+r))_(r<N).

The endpoint is exactly m+2N-1. Since D M^(-1) is an integral adjugate,
every coordinate of M^(-1)beta^N Y_next has valuation at least N a-v2(D).
The coefficient mu_i has valuation i a. A strictly larger error valuation
cannot cancel it, proving both assertions. When the bound is negative,
the congruence is in Q_2; no integrality of x is asserted.

If the state vector were in the first k columns, coordinate k of x would
vanish. The strict valuation hypothesis excludes that. Therefore every
Q-spanning integral set of the relation kernel contains a nonzero value.
For any relation row let Phi_i=sum lambda_r y_(m+r+i). Its first k digit
contacts imply q Phi_(i+1)=p Phi_i, hence q^k Phi_k=p^k Phi_0. Ordinary
integrality and coprimality give q^k dividing Phi_0. A nonzero such value
has absolute value at least q^k, while |Phi_0|<=W.

With a common odd denominator d, apply the same recurrence to d Phi_i.
The floor is d W>=q^k. Omitting d is false already at p/q=9/8, states
(440/729,55/81,8/9,1), digits (0,1,0), N=2,k=1. The matrix M is the
anti-identity. Its first-column relation (1,0) has nonzero value and
price 440/729<8. The common denominator is 729 and the corrected price
is 440>8. The binary valuation of the value is exactly 3.

For a positive ordinary path, y_(n+1)+1<=rho(y_n+1), where rho=p/q.
Thus a spanning height Gamma suffices for exclusion whenever

    Gamma (y_m+1)rho^(N-1)<q^k.

This is a conditional upper-price consumer, not an existence theorem
for such a spanning set. Signed fixed points 0 and -1 have constant
words and no eligible normal order. A shift retains y_m: replacing it
by the original head costs the factor rho^m.

The full shifted original pair is obtained from
C_j=q^j y_j-p^j y0 and alpha=sum lambda_r p^r q^(N-1-r):

    (a_o,b_o)=(a p^m alpha,
        b p^m alpha+h sum lambda_r C_(m+r)q^(N-1-r)),
    a_o n+b_o=h q^(m+N-1)Phi_0.

Here y0=(a n+b)/h is the unchanged physical chart. Every earlier carry
is retained. Dividing the whole pair by its full gcd divides this value
and its state-price bound by the same factor, so it does not manufacture
an extra conductor or remove the odd denominator obligation.
