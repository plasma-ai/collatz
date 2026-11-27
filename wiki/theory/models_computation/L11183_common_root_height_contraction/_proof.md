---
name: theory/models_computation/L11183_common_root_height_contraction/_proof
title: "Integral common-root division and its complete refund"
desc: "Complementary partial sums prove integrality, coordinate divisibility, row preservation and strict contraction."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-31T21:28:12Z
---

# Integral common-root division and its complete refund

***

Write q=a/b in lowest terms, a,b positive, e_j=binom(j,2)+Jj
and W_j=q^(-e_j). Put f_k=q^binom(k,2)h_k and
H_l=sum_(k<l)f_k. No special hypothesis on h is needed for the
operation. Let lambda be nonzero and integral, annihilate the n rows
A_(t,j)=q^(tj)h_(J+t+j), and satisfy

```text
mu_j=W_j*lambda_j, U=sum mu_j=0,
V=sum mu_j*H_(J+j)=0.
```

## Integrality and the whole common factor

For 0<=j<d set eta_j=sum_(i<=j)mu_i. The two expressions

```text
eta_j/W_j = sum_(i<=j)lambda_i*q^(e_j-e_i),
eta_j/W_j = -sum_(i>j)lambda_i*q^(e_j-e_i)
```

place the same rational number in Z[1/b] and in
b^(J+j)Z[1/a], respectively. The second inclusion uses
e_(j+1)-e_j=J+j and monotonicity of e. Coprimality gives

```text
Z[1/b] intersect b^(J+j)Z[1/a] = b^(J+j)Z.
```

Thus lambda_raw_j=eta_j/W_j is an integer divisible by b^(J+j).
The raw vector is nonzero: if every eta_j were zero, successively
mu_0,...,mu_(d-1) and then mu_d=U would be zero. Its full gcd g
is therefore a positive integer divisible by b^J. Division by g
leaves a primitive nonzero integer vector lambda'.

## Every new cancellation row

Define Phi_t=sum_j mu_j*f_(J+t+j). The binomial identity gives
Phi_t=q^binom(J+t,2) A_t*lambda. Finite summation, using U=0,
gives for every t>=0

```text
sum_(j<d)eta_j*f_(J+t+j)
 = -sum_(i<=d)mu_i*H_(J+t+i)
 = -V-sum_(s=0..t-1)Phi_s.
```

The right side vanishes for 0<=t<=n. Consequently lambda' lies
in Gamma(n+1,d-1,J). Appending one zero also places it in the
original Gamma(n,d,J).

Since |eta_j|<=(d+1)max_i|mu_i| and g>=b^J,

```text
max_(j<d)|W_j*lambda'_j|
 <= (d+1)b^(-J)max_(i<=d)|W_i*lambda_i|.
```

When b^J>d+1 this contradicts minimality if lambda was a shortest
nonzero vector. Such a shortest vector exists because the weighted
integer kernel is a discrete lattice. For b=3^8 and the designated
d,J the inequality holds for every n>=1. Applying L11179 to the
first minimum proves the stated uniform nonzero-pair bound, with
exactly the same error term; no extra leading-height allowance is used.

An arbitrary vector can instead be processed while U=V=0. After s
steps it lies in Gamma(n+s,d-s,J). The nonzero square minors of L13280
force 2s<=d-n for a nonzero vector. Thus at most floor((d-n)/2)
divisions are possible, and a nonzero coefficient pair is reached.
Every intermediate vector uses the same source and the same J.

## Polynomial interpretation and necessary boundary condition

Set F(Z)=sum f_k Z^k and H_l(Z)=sum_(k<l)f_k Z^k. Define

```text
Q(Z)=sum_(j=0..d)mu_j Z^(d-j),
P(Z)=sum_(j=0..d)mu_j Z^(d-j) H_(J+j)(Z).
```

Then Q(1)=U, P(1)=V, deg Q<=d, deg P<=J+d-1, and

```text
Q(Z)F(Z)-P(Z)
 = Z^(J+d)sum_(t>=0)q^binom(J+t,2)(A_t*lambda) Z^t.
```

The new polynomials are Q/(Z-1) and P/(Z-1), followed by division
by g. The factor Z-1 is a unit at zero, so the formal order is
unchanged. The finite summation proof above also works without any
analytic specialization. If only U=0, the first new row is
-V/q^binom(J,2) before division by g. Thus V=0 is essential.

The operation is not a narrow operator preserving the whole kernel:
its domain is the joint-zero subspace, it is a dense partial sum,
and it refunds a proved common factor. Existence of joint-zero
vectors at the same quadratic leading height in L11179 is consistent
with this theorem: each refund saves a linear logarithmic cost.
