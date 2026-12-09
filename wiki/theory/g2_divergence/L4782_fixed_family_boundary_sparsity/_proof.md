---
name: theory/g2_divergence/L4782_fixed_family_boundary_sparsity/_proof
title: "Guarded cylinders and exact family fibres"
desc: "Word entropy below one combines with an exact two-adic fibre period; dyadic parameter blocks give the fixed-family sparsity exponent."
tags: []
sources: []
created: 2026-10-28T04:10:00Z
updated: 2026-12-09T08:21:53Z
---

# Guarded cylinders and exact family fibres

***

Let a_t count words of time t. Then a_0=1 and
a_t=a_(t-3)+a_(t-4), with negative indices zero.
If theta^4=theta+1, induction bounds a_t<=theta^t.
In particular s=log_2(theta)<1.

A specified word of time t is a single departure cylinder modulo
2^t. On that cylinder the affine endpoint map is a bijection from
its lifts modulo 2^(t+h) to residues modulo 2^h. (This parity-vector residue bijection and affine shift law are [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], and [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) The first crossing
of a time T has t in [T,T+3]. At precision k=T+7, its terminal
depth-two-or-three guard occupies

```text
(3/16)*2^(k-t)<=24
```

classes. Thus fut_D(z)>=T selects at most
24*sum_(t=T)^(T+3)a_t=O(theta^T) residue classes modulo 2^k.
These are exact cylinders, without a probabilistic independence
assumption.

Write a=v_2(A), q=v_2(Q) and e=v_2(o). For sufficiently large k
and two distinct parameters whose values are integral,

```text
z_n=z_l mod 2^k
 iff n=l mod 2^(k+q-a-2-e).                        (1)
```

Indeed, after multiplying the difference by Q, the condition is
v_2(3^(o(n-l))-1)>=k+q-a. For a large right side the exponent
o(n-l) must be even; elementary lifting then gives
v_2(3^(o(n-l))-1)=2+e+v_2(n-l).
This proves (1), including its converse. Odd-prime integrality
can only discard parameters.

Within a parameter interval of length X, each selected residue
therefore contributes at most O_F(X/2^k+1) parameters, where F
denotes the fixed A,B,Q,o. Hence

```text
#{n<=X:fut_D(z_n)>=T}<=O_F(theta^T*(X/2^T+1)).       (2)
```

On n in (Y/2,Y], take T=ceil(log_2 Y). For any fixed lambda>0,
eventually lambda*n>=T. Equation (2) bounds the relevant
parameters in this interval by O_F(Y^s). Summing over dyadic
intervals proves O_(F,lambda)(X^s).

Because A,Q,o are positive,
floor(log_2 z_n)=o*log_2(3)*n+O_F(1) for all sufficiently
large n. A full hit therefore has fut_D(z_n)>=lambda*n
for some fixed positive lambda. Scales b<=M come from n=O_F(M),
so their number is O_F(M^s). Taking a fixed finite union
preserves the exponent and yields zero density.

For the exact-power family Z_N, even N=2j satisfies

```text
v_2(Z_(2j)-Z_(2l))=2+v_2(j-l).
```

At precision k the parameter N has period 2^(k-1). Thus the
explicit existing special-case bound is
24*sum_(t=T)^(T+3)a_t*(X/2^(T+6)+1). The checker independently
reverses cylinders and enumerates powers of nine for T=3,...,10.
For the seven periodic fixtures at modulus 2^16 the fibre
periods are 4096,4096,4096,512,4096,128,512.
Their changes depend on v_2(C) as well as the slope o.

The argument counts fixed families. It also applies to signed
or quinary fixed families with their own cylinders and power
fibres; it supplies no universal orbit exclusion for either.
A density-zero exceptional parameter set may contain an
individual infinite future. Nothing in (2) pays a family list
or coefficient set that grows with X.
