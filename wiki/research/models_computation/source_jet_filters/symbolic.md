---
name: research/models_computation/source_jet_filters/symbolic
title: "Symbolic source filters and denominator price"
desc: "Source-independent propagation gives polynomial conductor identities, but exact saturation refunds do not by themselves pay a useful direction."
tags: []
sources: []
created: 2026-10-29T03:09:42Z
updated: 2026-10-29T03:09:42Z
---

# Symbolic source filters and denominator price

Let lambda=p/q, R=p-q, a_i=lambda^i and b_0=0,
b_(i+1)=lambda*b_i-R*s_i/q. Requiring constant shifted sums of
s_i, a_i*s_i and b_i*s_i makes

```text
P_gamma(X)=sum gamma_i[(p+q)(a_i X+b_i)^2
                      -2p(a_i X+b_i)s_i+R*s_i]
```

propagate as a polynomial under q^2 P_(j+1)=p^2 P_j. These are
three groups of rational constraints. Each full row denominator and
integer content is paid when forming the integer kernel. This differs
from L11168's two-group constraints specialized at one source.

At an admitted integer w0, q^(2L)|P_gamma(w0). The quadratic
A(X)=q^(2T)P_gamma(X) has integer coefficients. With m=T+L,

```text
q^(2m)|A(w0),   q^m|A'(w0),   q^(2m)|disc(A).
```

For the middle assertion compare the two finite integral lifts w0 and
w0+q^m and expand A. For native cosets use R*q^m instead, with
gcd(R,q)=1. The last assertion follows from
disc(A)=A'(w0)^2-4*A_2*A(w0). This is a proof of a polynomial
identity, not permission to replace the original in an arithmetic consumer.

At shift j the two growing rows have denominator-cleared entries bounded
by2*p^(T+j); the s rows stay bounded. For L approximately alpha*T,
0<alpha<1/3, the direct image-box bound is

```text
log H/T <= alpha*(2+alpha)*log p/(1-3alpha)+o(1).
```

This particular guarantee exceeds2*alpha*log q even before the full
endpoint size. It is not a lower bound for the optimal vector. To test the
possible saturation refund, the evidence verifies full integer-kernel bases
and the exact identity

```text
det(C C^t)=d(C)^2 det(K K^t)
```

when the constraint rows C are independent. With W_i=ceil(64*lambda^(2i))
and k=rank K, Minkowski gives the valid first-minimum upper bound
H2<=sqrt((T+1)k)*det(K W (K W)^t)^(1/(2k))/64. At the three
retained generic L=8,T=32 native windows this upper bound exceeds
q^(2L)/(p+q). The checker makes that comparison by an exact integer
inequality, not floating logarithms. Smaller actual minima and better
asymptotic estimates remain possible, and a useful polynomial direction
would still be required.

There is an exact cost for the constant-polynomial escape. If P_gamma=c
is a nonzero constant, evaluate it at the actual integer for divisibility
and formally at X=0 for size. Since -(lambda^i-1)<=b_i<=0,

```text
q^(2L)<=|c|<=(p+q)sum |gamma_i|lambda^(2i).
```

For s_i=1 the coefficient at X=0 is bounded by
(p+q)(lambda^i-1)^2+2p(lambda^i-1)+R
=(p+q)lambda^(2i)-2q lambda^i; for s_i=0 the bound is immediate.
No admissibility at X=0 is assumed. Thus a nonzero constant cannot
avoid the conductor's price by eliminating the source variable.

The retained finite domain has twelve symbolic windows. At each ratio a
single finite native original supports its nested L=3,5,8 windows. All
nine generic polynomial images have rank3 and together have83 basis rows
with exact sufficient sign certificates on X>1. The other windows are
constant0, constant1 and periodic001 at9/8. The checks preserve full
native polynomial denominators and contents. These are finite construction
tests; a rank-three image or sign certificate is not a uniform height theorem.

**Standing.** Author derivations and finite tests. No source-conditioned
infinite exclusion or independent verification is asserted.
