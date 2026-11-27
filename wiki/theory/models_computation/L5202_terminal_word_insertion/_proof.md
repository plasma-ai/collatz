---
name: theory/models_computation/L5202_terminal_word_insertion/_proof
desc: "The terminal affine contraction gives the fixed candidate, strict maximum bound, and exact integrality condition."
tags: []
sources: []
created: 2026-10-26T12:16:17Z
updated: 2026-10-26T12:16:17Z
---

# theory/models_computation/L5202_terminal_word_insertion/_proof

Use the notation of
[[theory/models_computation/L5202_terminal_word_insertion/_index|L5202]].
A nonzero positive cycle contains an odd letter. The affine map of w is
F(z)=(Az+B)/Q, with B>0. Since F(X)=X, D=Q-A=B/X>0.
Also X>1, since a cycle containing 1 is the terminal orbit.

The composite H^r F has a unique fixed point, since its slope
3^r A/(4^r Q) is less than one. Using
H^r(z)=1+(3/4)^r(z-1) and F(X)=X gives

    D_r=4^r Q-3^r A,
    Z_r=1+3^r D(X-1)/D_r.

Here 0<3^r D<D_r because their difference is Q(4^r-3^r)>0.
Thus 1<Z_r<X.

Every kept phase is an affine prefix applied to Z_r rather than X.
Its slope is positive and its constant term is nonnegative, so it is
positive and strictly lower than the corresponding source phase.
The value F(Z_r) at the start of the inserted blocks lies between
Z_r and X: subtracting the two values gives
F(Z_r)-Z_r=(1-A/Q)(X-Z_r)>0.
Successive inserted odd inputs decrease toward 1 and remain below X.
Each inserted even intermediate value is twice the following odd input,
so it is below 2X.

The predecessor of the source minimum X must be 2X.
An odd predecessor would be (2X-1)/3<X, impossible at a minimum.
The old maximum is therefore at least 2X. Every new phase is strictly
below that maximum.

For completeness, an affine fixed candidate for any finite branch word
of T_(m,s), with odd m and s and nonzero 2^p-m^k, has the prescribed
parities. Each phase is the fixed point of a rotated word, so its
denominator divides the same odd number 2^p-m^k. In the ring of rationals
with odd denominator, reduction of
2z_(t+1)=(1+(m-1)e_t)z_t+s e_t modulo 2 gives z_t=e_t.
If one phase is an integer, the literal branch recurrence makes all
phases integers. Applied here, integrality of Z_r suffices.

Since gcd(D_r,3)=1 and X,D are integers, Z_r is integral exactly when
D_r divides D(X-1). For r=1,
gcd(4Q-3A,Q-A)=gcd(Q,Q-A)=1, giving the stated reduction to X-1.

Finally an integral output cannot be terminal. Its entire prescribed word
would then be cyclically alternating. It ends in (10)^r, so an even-length
prefix w would also be cyclically alternating, forcing its unique fixed
cycle to be {1,2}. An odd-length total word cannot be a word of a terminal
cycle at all. Both alternatives contradict the source being nonterminal.
