---
name: theory/spine_potential/L10860_two_window_source_moment/_proof
desc: "Complete original-weight Holder proof of the second sampled-window estimate."
tags: []
sources: []
created: 2026-10-29T01:24:48Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/L10860_two_window_source_moment/_proof

***

**Verification.** Author-recorded argument. No independence of source valuations and parity is assumed.

Use T(x)=x/2 for even x and (3x+1)/2 for odd x. Put alpha=log_2(3),
ell(x)=max(1,floor(log_2 x)), R(x)=T^ell(x)(x), and let tau_g(z)
be the actual successive sample times. For each positive original z set

```text
x_g=R^g(z), gamma(z)=min{g>=1:x_g<=z/2}, infinity allowed,
lambda_t(z)=3^o_t(z)/2^t,
w(z)=2^((7/5)v_3(z+1))/(z+1)^(7/4),
B_H=[2^H,2^(H+1)), W_H=sum_(z in B_H)w(z),
r=49/80, theta_g=((g+64)/64)^2,
V_(H,g)=sum_(z in B_H)w(z)1_(g<gamma(z))lambda_tau_g(z)^r,
N_H=2^ceil(5H/8).
```

The original integer, price, threshold and actual future are unchanged
throughout each head. An infinite head is not discarded.

## Original-source two-window estimate

For a source z in B_H, let o be its number of odd inputs in the first H
steps and y=R(z). The parity-prefix bijection (the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only) and the positive/negative
integer affine comparison used in L10858 give

```text
3^o <= y < 2*3^o.                                         (13)
```

For clarity, write z=2^H+a, 0<=a<2^H. Then y=3^o+T^H(a).
Here 0<=T^H(a)<3^o because a-2^H is a negative integer with the same
first H parities, and T preserves negative integers. This proves (13).

The next window has length k=max(1,floor(log_2 y))<=1+alpha o and homogeneous
multiplier at most (3/2)^k. Thus, regardless of second-window parity,

```text
lambda_tau_2(z) <= (3/2)*2^(-H)*3^(alpha o).               (14)
```

Source Holder with conjugate exponents 9/8 and 9 retains the original
valuation weight. Its source factor is

```text
sum_(B_H) w(z)^(9/8) <= C*2^(-31H/32),
```

because 2^63<3^40 makes the divisor-layer series converge. The first H
parity bits biject with B_H, so summing the ninth power of (14), then
using W_H>=2^(-7/4)*2^(-3H/4), gives

```text
sum_(z in B_H)w(z)lambda_tau_2(z)^r <= C W_H 2^(b2 H),
b2= [log_2((1+3^(9r alpha))/2)-9r]/9 <55/64.              (15)
```

No independence between a source valuation and its future was assumed.
For the exact exponent certificate use

```text
3^5<2^8, hence alpha<8/5,
9r alpha^2 <1764/125,
(257/256)^16<2,
1764/125+1/16 <1+9r+9*(55/64).
```

Since 1764/125>8, these inequalities imply
log_2(1+3^(9r alpha))<1764/125+1/16, proving (15).
This bounds the complete un-killed second-window moment; imposing survival only decreases it. Therefore

```text
[V_(H,2)-(4/5)W_H]_+ <= C W_H 2^(55H/64).                (16)
```

This pays g=0 of (FH), with margin 7/8-55/64=1/64. The analogous
one-window calculation has exponent below 1/4, as in L10854.

The original beta<5/16 consumer cannot use (15) to close its early gap:
55/64 is too large. The exponent fits [[theory/spine_potential/L10859_finite_source_horizon_consumer/_index|the finite-horizon consumer]].
