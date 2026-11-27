---
name: theory/spine_potential/L8944_three_renewal_dyadic_half_moment/_proof
desc: "An exact binary-prefix moment and deterministic later-size bounds pay every time through the third renewal."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-31T21:28:12Z
---

# theory/spine_potential/L8944_three_renewal_dyadic_half_moment/_proof

***

Put d=log_2(3), eta=c^2=32/27 and a_n=v_2(n+1). L8943 gives

```text
u(n)^2 <=169 eta^a_n (n+1)^(-5/2).                      (1)
```

Dropping the indicator 3 not dividing n+1 only increases this bound.
For n in B_k=[2^k,2^(k+1)), write o=o_k(n). The condition a_n>=r,
for r<=k, says exactly that the first r shortcut inputs are odd.
The first k parity words are a complete binary period. Therefore, for
any eta>0 and q>0,

```text
sum_(n in B_k) [sum_(r=0)^a_n eta^r] q^o_k(n)
  = sum_(r=0)^k eta^r q^r(1+q)^(k-r) + eta^(k+1)q^k.    (2)
```

The last term belongs to the unique endpoint n=2^(k+1)-1, whose
a_n=k+1. It cannot be dropped. Since eta>1, (2) also upper-bounds the
sum with eta^a_n in place of its partial sum. If
theta=eta*q/(1+q)<1, it is at most

```text
[(1-theta)^(-1)+eta]*(1+q)^k.                           (3)
```

For q=1 the bracket is 27/11+32/27<4. All t<k have
lambda_t(n)^(1/2)<=(3/2)^(k/2), so the first ordinary segment costs at
most

```text
676 k (sqrt(3)/4)^k.                                   (4)
```

For the later two segments, L8933's bound lambda_k(n)>=(6/7)R(n)/n
gives R(n)<=(7/6)3^o n/2^k<(7/3)3^o<3^(o+1). For every x>=1, every
point through tau(x) ordinary steps is less than 3*x^d: the all-odd
upper bound is (3/2)^tau(x)(x+1)-1, and x=1 is checked separately.
Hence for k<=t<=T_3(n),

```text
T^t(n) < 3^(d^2 o+d^2+d+1),
lambda_t(n)^(1/2) <=27*2^(-k/2)*q^o,
q=3^(d^2/2).                                          (5)
```

The second line uses positive carry and d^2+d+1<6. From 3^5<2^8,
d<8/5 and d^2<8/3; moreover 3^4<(9/2)^3. Thus q<9/2,
theta<32/33 and the bracket in (3) is less than 35. Equations
(1), (3), and (5) bound the cost at any one of these times, with its
source-dependent time included, by

```text
169*27*35 * [(1+q)/8]^k <159705*(11/16)^k.              (6)
```

Here (5) is a common pointwise majorant for every such time, so differing
segment lengths do not require averaging a new parity period. More
explicitly, the sum of that majorant over B_k is bounded by (6).

The size bounds give
tau(Rn)<=d(k+1), tau(R^2 n)<=d^2(k+1)+d, hence
T_3(n)<8(k+1). There are fewer than 9(k+1) terms from k through T_3,
inclusive. Combining (4) and (6), and sqrt(3)/4<11/16, yields the
stated constant 2000000. Its size is immaterial to summability.
Source n=1 has a finite explicitly bounded prefix and is added separately.

This proof ends at the stated horizon. Continuing the same deterministic
majorant to four renewals gives the base
(1+3^(d^3/2))/8>1: the certificates 3^12>2^19 and
19^4>6*12^4 imply d^4>6, hence 3^(d^3/2)>8. This is failure of that
majorant, not divergence of the actual fourth-prefix sum or the full
norm. A later source population is not a fresh complete binary period.
