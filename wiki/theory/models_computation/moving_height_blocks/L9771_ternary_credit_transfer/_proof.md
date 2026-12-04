---
name: theory/models_computation/moving_height_blocks/L9771_ternary_credit_transfer/_proof
desc: |
  A proper ternary-credit potential with exact original-source and reset-carry transfers.
tags: []
sources: []
created: 2026-10-28T21:00:00Z
updated: 2026-10-28T21:00:00Z
---

# theory/models_computation/moving_height_blocks/L9771_ternary_credit_transfer/_proof

***

## Properness and the one-edge interface

Write S(n)=(3n+1)/2^a, with a=v2(3n+1), and make 1 absorbing.
Since 3^r(n) divides n+1,

\[
\Phi(n)\ge\frac{n^2}{n+1}=n-1+\frac1{n+1}>n-1.
\]

Thus a nonempty collection of positive odd integers has a least Phi
value: choose one member, then minimize in the finite sublevel set it
defines. This is an order on actual integers, not a density argument.

For y=S(n), division by 2^a does not change a ternary valuation, so

\[
r(y)=v_3\bigl(3(n+1)+2^a-2\bigr).
\]

If a=1, this is r(n)+1, and for n>=3
Phi(y)/Phi(n)=(3n+1)^2/(12n^2)<1. If a is even, 2^a-2
is nonzero modulo 3, so r(y)=0. If a>=3 is odd, put
s=v3(a-1). Factoring 4^m-1, where m=(a-1)/2, gives
v3(2^a-2)=1+s. Indeed a 3-free exponent contributes valuation one,
and cubing a number congruent to 1 modulo 3 raises that valuation by one.
Consequently

\[
r(y)=
\begin{cases}
1+\min(r(n),s),&r(n)\ne s,\\
r(n)+1+v_3\left(\dfrac{n+1}{3^{r(n)}}+
                 \dfrac{2^a-2}{3^{r(n)+1}}\right),&r(n)=s.
\end{cases}
\]

Equal valuations do not force cancellation of the two units: 13 maps
to 5 with a=3 and r(13)=s=0, but r(5)=1. Keep the displayed unit sum.

When r(n)=0 and a>=2, y<n and Phi(y)<=y^2<Phi(n). Together
with the a=1 case, this proves one-edge payment outside the simultaneous
conditions n=1 modulo 4 and n=2 modulo 3, namely n=5 modulo 12.
It does not assert nonpayment at every member of that residue class.

## Original-source transfer

Keep the original x, with 2^A n=3^T x+C and C_next=3C+2^A.
Then

\[
\frac{\Phi(n)}{\Phi(x)}=
\frac{(3^Tx+C)^2 3^{r(x)}}{4^A x^2 3^{r(n)}},\qquad
r(n)=v_3(3^Tx+C+2^A).
\]

Set D=C+2^A-3^T. Direct substitution gives

\[
2^A(n+1)=3^T(x+1)+D,\qquad D_0=0,\qquad
D_{T+1}=3D_T+2^{A_T}(2^{a_{T+1}}-2).
\]

Every summand is nonnegative; valuation-one edges introduce no new
summand. More explicitly,

\[
D_T=\sum_{i=1}^T3^{T-i}2^{A_{i-1}}(2^{a_i}-2).
\]

Put r0=r(x). If D=0, r(n)=T+r0. If D>0 and
d=v3(D) differs from T+r0, then r(n)=min(d,T+r0). If they
are equal, putting u=(x+1)/3^r0 gives the exact tied value
T+r0+v3(u+D/3^(T+r0)). This coordinate retains the entire
original affine carry. It supplies no uniform decrease by itself.

For a general odd affine map d*n+c, the same shifted recurrence has
increment 2^A(2^a+c-d). At a=1 it is zero for 3n+1 and negative
for 3n-1 and 5n+1. Thus this sign argument does not pass unchanged
to either native control.

## Transport of a paid prefix

For a nonnegative integer depth D define

\[
V_D(y)=\min\{\Phi(p):p>0\text{ odd},\ S^s(p)=y\text{ for some }0\le s\le D\}.
\]

The choice p=y makes the set nonempty. Properness shows that its
minimum is attained, even though infinitely many inverse sources may
exist at a bounded depth. If y reaches z in t edges, concatenate that
path with a minimizing incoming path to obtain V_(D+t)(z)<=V_D(y).
In particular an actual prefix p of x with Phi(p)<Phi(x) remains an
incoming witness at every later actual boundary. No later credit reset
can erase it. Neither this transport nor the preceding algebra proves
that every original has such a witness within a uniform horizon.
