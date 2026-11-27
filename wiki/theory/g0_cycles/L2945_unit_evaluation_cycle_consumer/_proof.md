---
name: theory/g0_cycles/L2945_unit_evaluation_cycle_consumer/_proof
desc: "Polynomial division at three and the intersection of dyadic and odd-denominator rational numbers give the literal consumer."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2945_unit_evaluation_cycle_consumer/_proof

***

Let S=Z[1/2]. The source recurrence is `(Y-3)C=bW`. Since
`Y^K=2^A I` and D is nonzero, the inverse exists over the rationals:

    (Y-3)^(-1) = (Y^(K-1)+3Y^(K-2)+...+3^(K-1))/D.

Write `q(Y)=q(3)+(Y-3)Q(Y)` with Q in S[Y]. All these polynomials
commute. Multiplying the assumed forcing relation by `b(Y-3)^(-1)`
therefore gives

    q(3)C' = a(Y)C - bQ(Y)T.

The right side lies in S^K, and q(3) is a unit in S. Hence C' is dyadic.
Each T_i is a unit in S too, so every y_i=C'_i/T_i is dyadic. The equation
`(Y-3)C'=bT`, divided rowwise by T_i, is

    3y_i+b = 2^f_i y_(i+1).

The exponents telescope to sum A. Composition at every cyclic phase
expresses y_i as `b rho_(f,i)/D`, with an integer positive numerator
rho_(f,i) and odd D. Thus y_i has both a power-of-two denominator and an
odd denominator in lowest terms; it is an integer. The positive inverse,
b>0 and T_i>0 give positivity. Reducing the recurrence modulo two gives
oddness, since every f_i>=1 and b is odd.

No invertibility of q(Y) was used. In particular no assertion about the
coefficients of its inverse is needed. Arbitrary positive dyadic T_i with
a common odd factor cannot replace powers of two: division by that common
factor need not remain in S. The cofactor C' may itself have powers of two
in its denominator before normalizing T_0 to one, but the literal states
y_i are integral as proved. The conclusion contains no minimum, maximum,
block-count or primitive-period inequality.

For the native 3x-1 controls b is negative, and for the native 5x+1 controls
the multiplier is different. The lemma therefore does not exclude those
cycles. Even within its hypotheses it is a conditional consumer, not an
existence or exclusion theorem.
