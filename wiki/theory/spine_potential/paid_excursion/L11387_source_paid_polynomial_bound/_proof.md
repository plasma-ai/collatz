---
name: theory/spine_potential/paid_excursion/L11387_source_paid_polynomial_bound/_proof
desc: "A denominator-localized endpoint identity, its integer lower bound, and a real sign argument for delayed polynomials."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T05:24:15Z
---

# theory/spine_potential/paid_excursion/L11387_source_paid_polynomial_bound/_proof

***

## The finite inequality

Iterating the actual recurrence, without dropping its terminal, gives

    pZ_0+cF_N(beta)=q^N Z_N/p^(N-1).                         (1)

All terms are rational numbers with denominators powers of p. If
QF_N-P=z^N R for an integer polynomial R, then

    A=p^D [(pZ_0+cF_N(beta)) Q(beta)-c beta^N R(beta)]

is a multiple of q^N in Z[1/p]. But A=pZ_0 Qhat+c Phat is an
integer. Coprimality of p and q therefore implies q^N divides A
in Z. Integrality of the actual endpoint Z_N is used precisely
here. Arbitrary rational terminal states do not give this conclusion.

Each cleared evaluation is bounded by H S_D, where

    S_D=sum_(j=0..D) q^j p^(D-j)
       =(p^(D+1)-q^(D+1))/(p-q).

Positivity of Z_0,c gives |A|<=H(pZ_0+c)S_D. If A is nonzero,
integer divisibility gives |A|>=q^N. One cannot omit the condition
A!=0, even if P,Q are coprime and nonzero.

## Delayed polynomials at one hypothetical infinite original

Suppose all the hypotheses in the infinite part hold, and write
H=H_n,C=C_n. The binary series F converges in the real metric at
beta in (0,1). It is positive: if every e_j were zero, integer
admission would imply q^N divides the fixed positive Z_0 for all N.
Let j_0 be its first nonzero coefficient; it is a fixed index of this
one tape.

The delay in Q yields

    |Q(beta)-C| <= H beta^n/(1-beta)=o(C).

For a coefficient of QF, the triangle inequality gives magnitude at
most (3n+1)H. Since QF-P vanishes below degree 4n and P has degree
at most 3n,

    |Q(beta)F(beta)-P(beta)|
        <= (3n+1)H beta^(4n)/(1-beta)=o(C).

Both little-o statements follow from log(H/C)=o(n). Thus Q(beta)>C/2
eventually. As F(beta)>=beta^j_0>0, the second bound also gives
P(beta)>0 eventually. Consequently A is positive, not merely a
nonzero polynomial vector.

Apply the finite inequality with N=4n and D=3n to the first 4n
steps of the same original. Since S_(3n)<p^(3n+1)/(p-q),

    H > (p-q)/[p(pZ_0+c)] * (q^4/p^3)^n.                    (2)

The multiplicative factor depends on the unchanged original but
not on n. Taking logarithms contradicts
limsup log(H_n)/n<log(q^4/p^3). This proves the consumer. Clearing
denominators in a rational solution contributes to both C_n and
H_n; it cannot be treated as a free normalization.

## Actual native counterexamples to shortcuts

For the 9/8 recurrence and carries 10, v_0=7 gives v=7,8,9.
With D=1 and P=Q=8-9z, both evaluations and A vanish. With
D=0 and P=Q=1 on the same word, A=64=q^2: the source term exactly
pays the bound.

Coprimality does not fix the issue. At v_0=56, carries 01, take
Q=63-71z and P=63z. They are coprime, QF-P vanishes to order 2,
Qhat=-1, Phat=504, and A=9*56*(-1)+504=0. This positive native
path is not a wholly live prefix.

There is also a wholly live example. At m=31739, v_0=15872,
the carry word 00010 is the literal word 110110110101110, ending
at 57199, and all shortcut prefix coefficients are at least one.
Take D=3, Q=2511-3178z^2, P=2511z^3. These are coprime,
QF-P vanishes to order 5, Qhat=-9, Phat=1285632, and A=0.

Normalizing Q(0)=1 does not ensure positive real evaluations.
The wholly live word 0001011 at m=4029435, v_0=2014720, ends at
9189929. For D=3, Q=1-z^2-z^3 and P=z^3, the approximation
has order 7 and height 1, but Qhat=-359 and Phat=512. Even
existence with Q(0)=1 is not automatic: e=001, N=3,D=1 forces
that constant coefficient to zero.

For the infinite positive ceiling orbit with p=3,q=2 starting at
v_0=1, the evidence includes a 33-digit, degree-16 certificate of
height 4 with Qhat=9 and Phat=-27. Thus A=0 even though the
purported lower bound without that condition would fail, its two
sides having ratio 536870912/129009091>1. This control also has
q^4<p^3, so the delayed parameters of the consumer do not exclude it.

The negative native block cycle v=-1, with all e=1, admits
Q=1-z,P=1 and A=0. It corresponds to the actual shortcut cycle
-7,-10,-5,-7. Its reflected positive 3x-1 cycle changes the carry
sign. The positive-original, positive-carry sign argument cannot
be transported across that reflection. Native five has affine
blocks (25x+7)/8 and (25x+9)/8, and 8^4<25^3; it also fails
the growth comparison used by these particular delayed parameters.
