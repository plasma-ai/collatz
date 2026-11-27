---
name: theory/g2_divergence/L1020_complementary_return_certificates/_proof
title: Proof of complementary return certificates
desc: Complete ordered deposits expose an odd divisor and retain the original seed through arbitrary preceding returns.
tags: []
sources: []
created: 2026-10-25T00:50:00Z
updated: 2026-10-25T00:50:00Z
---

# Proof of complementary return certificates

***

Use the conventions of [[theory/g2_divergence/L1020_complementary_return_certificates/_index|the statement]].
At an odd shortcut step z=x+1 maps to 3z/2; at an even step it maps
to (z+1)/2. A word w of length l therefore has the exact affine map

```text
2^l z'=3^O z+E(w),
E(vw)=3^(O_w)E(v)+2^(length(v))E(w).
```

Each even step at position j contributes `2^j 3^(remaining odds)`.
Consequently `0<=E(w)<=3^l-2^l`, by bounding the remaining odd count
by l-j-1 and summing the geometric series. These are identities at
the actual endpoints, without a depth or gap assumption.

## The explicit odd divisor

For u=(u_0,...,u_(k-1)), ordered composition gives

```text
E_u=sum_(j=0)^(k-1) E_(u_j) P^(k-1-j) Q^j,
R=sum_(j=0)^(k-1) P^(k-1-j) Q^j=(U-V)/(P-Q).
```

P is odd and Q is even, so P differs from Q and R is positive and
odd. Complementation gives `E_u+E_bar(u)=(E_0+E_1)R`. Therefore

```text
U^2-V^2=R(P-Q)(U+V),
E_(u bar(u))=U E_u+V E_bar(u)
            =R((P-Q)E_u+V(E_0+E_1)).
```

These are R times A and B in the statement. If E_min and E_max
are the smaller and larger deposits, then E_u lies between
E_min R and E_max R. Hence B lies between the nonnegative numbers
`E_min U+E_max V` and `E_max U+E_min V`; their order reverses when
P<Q. In particular B>=0 and

```text
h=|A|+|B|
 <=2(|P-Q|+E_max)max(P,Q)^k
 <=4*3^(L(k+1)).
```

A is odd. This remains true for contracting returns, when A is
negative; replacing the signed constant coefficient by a positive
surrogate is neither needed nor permitted.

## Pull back to the same integer

Suppose the completed word is an actual orbit segment from z_t to
z_(t+2kL). Its affine identity gives

```text
R(A z_t+B)=2^(2kL)(z_(t+2kL)-z_t).
```

Because R is odd, `2^(2kL)` divides A z_t+B. If this form vanished,
the actual endpoint would equal the starting point, making the future
periodic. Thus it is nonzero on a divergent orbit. This is the exact
nonvanishing premise in the contracting case.

The actual prefix of length t satisfies `2^t z_t=3^o z_0+E_t`.
It follows that

```text
A_0=A*3^o,  B_0=A E_t+2^t B,
A_0 z_0+B_0=2^t(A z_t+B).
```

The precision is t+2kL. A_0 is odd, so its gcd with B_0 is odd and
any further primitive division preserves that precision. Retaining
both signs and using E_t<=3^t-2^t gives the convenient bound

```text
H_0=|A_0|+|B_0| <=3*3^t h <=12*3^(L(k+1)+t).
```

Since `3^5<2^8` and `12<16`, the surplus exceeds

```text
t+2kL-log_2 H_0 > (2kL-8L-3t)/5-4.
```

If k>=4t+16, this last expression is at least t+4/5 for L>=1.
Every form still concerns the same original z_0. For that positive
integer,

```text
2^(t+2kL) <= |A_0 z_0+B_0| <= z_0 H_0.
```

Thus unbounded surplus along such occurrences is impossible. This
inequality uses an ordinary nonzero integer, not a two-adic seed or
a family of positive lifts.

## P5 specialization

The depth blocks 23 and 32, with one even step after each odd run,
have parity words 1101110 and 1110110. Their transformed maps are

```text
F_0(z)=(243z+172)/128,
F_1(z)=(243z+136)/128.
```

For any half word u of length k, put U=243^k, V=128^k,
R=(U-V)/115. The reduced coefficients are

```text
A=115(U+V),
B=115E_u+308V,
136R<=E_u<=172R.
```

Both coefficients are positive, so nonvanishing at positive z_0
needs no divergence assumption. Their height obeys

```text
A+B<=287U+251V<538*243^k<2^(8k+10).
```

A positive integer following the prefix u bar(u) therefore satisfies
`2^(14k)<=A z_0+B<=z_0(A+B)`, giving
`log_2 z_0>6k-10`. The sharper surplus is
`(14-5 log_2 3)k-log_2 538`. No restriction is imposed on the order
or complexity inside u.

## Controls

For odd branch `(a x+c)/2`, set z=(a-2)x+c. Odd steps map z to
az/2 and even steps to (z+c)/2. The same computation has P=a^O,
Q=2^L and deposits cE_i. For 3x-1, c=-1 reverses the deposit sign,
so the positive-coefficient nonvanishing assertion is lost. Exact
zero forms on its cycle through 5 satisfy the algebra. The general
nonvanishing implication still requires divergence.

For 5x+1 retain the lattice z=3x+1. The 23/32 specialization still
has a positive asymptotic margin, since `5^5<2^14`. The general
3x+1 estimate does not transport: `5^O` can exceed `2^(2L)`.
The genuine cycles through 1 in 3x+1 and 5x+1 also give zero forms
and fail the divergence hypothesis. None is a contradiction to the
conditional integer consumer. ∎
