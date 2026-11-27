---
name: theory/models_computation/burst_compression/L4461_positive_burst_group_budget/_proof
title: "Exact positive grouped form product"
desc: "All binary separators, ternary contents and primitive source factors remain in the grouped product."
tags: []
sources: []
created: 2026-10-27T16:43:58Z
updated: 2026-10-27T16:43:58Z
---

# Exact positive grouped form product

***

Use r complete transitions, indexed i=0,...,r-1, and their r+1 odd
endpoints. Put

```text
z_i=n_i+1=2^(k_i) v_i,
e_i=v2(3^(k_i) v_i-1),
2^(k_i+e_i) z_(i+1)=3^(k_i) z_i+2^(k_i)(2^(e_i)-1).
```

Let N=sum_(i<r) k_i, D=sum_(1<=i<=r) k_i+sum_(i<r)e_i,
A_j=sum_(1<=i<=j)k_i+sum_(i<j)e_i, and
B_j=sum_(j<i<r)k_i. Then

```text
X=3^N v_0,
U_j=(2^(e_j)-1) 2^(A_j) 3^(B_j),
X+sum U_j=2^D v_r.
```

The identity at each intermediate endpoint is

```text
X+sum_(j<h) U_j = 2^(A_h) 3^(sum_(h<=i<r) k_i) v_h.
```

Thus the prefix and U_h both have exact valuation A_h, and
A_(h+1)-A_h=e_h+k_(h+1). For a contiguous group [s,t],

```text
G=2^(A_s) 3^(B_t) C,
E=2^L z_(t+1)-3^O z_s,
C=E/2^(k_s) is positive and odd,
rho=E/2^L>0,
L=sum_(s<=i<=t)(k_i+e_i), O=sum_(s<=i<=t)k_i.
```

Iterating the recurrence locally shows that E is a sum of positive
deposits. Its first summand has exact 2-valuation k_s and every later
summand has larger valuation, so C is odd. Its last summand, after division
by 2^L, is 1-2^(-e_t)>=1/2, proving rho>=1/2.

At infinity and at 3 use coordinates; at 2 replace X by their total.
The full form product is exactly

```text
P=core(v_0) prod_l core(G_l)/2^D
 =core(v_0) prod_l rho_l /
   [2^(sum_(b in boundary) k_b) 3^(sum_l v3(E_l))],           (CI)
```

where boundary consists of the internal group starts and the final endpoint
r, and core removes all powers of 2 and 3. Indeed
core(G)=E/[2^(k_s) 3^v3(E)], and the sum of the local L is the total
elapsed time. Subtracting all group-start depths and D from that sum leaves
minus the boundary-depth sum. This proves (CI). In particular rho_l>=1/2 gives

```text
log2 P >= log2 core(v_0)-m-sum_boundary k_b
          -log2(3) sum_l v3(E_l).                          (B)
```

The correct height is H=max(X,G_1,...,G_m), computed in the exact tests.
On the 1-cycle with four complete bursts and one group, X=3^4=81,
G=4^4-3^4=175 and D=8, so H=X is false. On some tested windows it happens
to hold; it is never assumed.

The endpoint reading of v3(E) also requires its stated inequality. When
v3(z_end)<O+v3(z_start), v3(E)=v3(z_end). When these valuations are equal,
extra cancellation is possible. An actual complete one-burst family is

```text
e=2*3^h,
z_0=2(5*2^e+1)/3, k_0=k_1=1, z_1=6.
```

Its E=2(2^e-1) has v3(E)=h+1, although v3(z_0)=0 and v3(z_1)=1.
For the valuation assertion, start with v3(4-1)=1 and repeatedly use
v3(a^2+a+1)=1 when a=1 modulo 3, in a^3-1=(a-1)(a^2+a+1).
Thus even the endpoint depths and 3-valuations may be fixed while the
deposit's 3-content grows. The full cost identity keeps this content and the
large source core. The budget theorem does not need to estimate it away.


## Budget deduction

All coordinates are positive integers. Apply [[theory/models_computation/burst_compression/L4460_distinguished_subsum_budget/_index|L4460 with all coefficients one and T={2}, S={2,3}]].
Every subsum containing X is positive. Therefore for every fixed m and
delta>0 only finitely many vectors have P<=H^(-delta), and decreasing a
positive constant to cover that finite set gives the stated lower bound.
The number of complete bursts can grow; the number of coordinate groups
cannot grow in this application. Enlarging S to any other fixed finite
prime set is covered by the same theorem. Neither fixed primes nor
primitive rescaling supplies a cofinal small-product construction.

The complete identity is derived by iterating the displayed burst recurrence
and dividing by 2^k_0. This establishes it directly for this application;
no uniform constant from a fixed-burst theorem is assumed.
