---
name: research/spine_potential/g2_prime_top_density_kill_l528/coarsening_phase_banks/dictionary
title: Complete original-source coarsening banks
desc: Exact aligned quotient rows, charged negative levels and primitive height at one ordinary source.
tags: []
sources: []
created: 2026-10-27T09:50:00Z
updated: 2026-10-27T09:50:00Z
---

# Complete original-source coarsening banks

***

Use the positive shortcut map T(x)=x/2 for even x and (3x+1)/2
for odd x. For one ordinary positive integer n, put x_j=T^j(n), z_j=x_j+1,
z_0=n+1, O_j equal to the number of odd steps before j, and retain the entire
original shifted carry:

```text
P_j=3^O_j,                 2^j z_j=P_j z_0+E_j,
E_0=0,                    E_(j+1)=3E_j on an odd step,
                          E_(j+1)=E_j+2^j on an even step.
```

In particular E_j>=0. No intermediate state replaces the original seed.
Write K_n(j)=2^j z_j/3^O_j. Finiteness of sup K_n is a separate premise when
used; the finite coefficient identities below need no convergence theorem.

## The complete two-channel bank

Let the palette be a finite set of distinct positive odd integers prime to 3,
containing 1. Its size is k and its common denominator is D=lcm(palette).
For each threshold a define the unique integer ell_a(j) by

```text
2a*3^ell_a(j) <= z_j < 6a*3^ell_a(j),
O'_a(j)=O_j-ell_a(j).
```

Fix an adjacent pair t,t-1, t>=1. A current column uses initial time u=t
and divisor factor b=3; a previous column uses u=t-1 and b=4. At shift s>=0
put T=t+s, j=u+s, M=T+2, and

```text
Delta_(a,u)(s)=O'_a(u+s)-O'_a(u),
Omega_s=max_(a,u) Delta_(a,u)(s),
w_(a,u)(s)=3^(Omega_s-Delta_(a,u)(s)),
N_(a,u)(s)=w_(a,u)(s)*floor(z_j/(ba*3^ell_a(j))).
```

Append a literal constant column N_const=1. The maximum includes all current
and previous columns, so every alignment exponent is nonnegative.
For negative ell, the quotient is evaluated as

```text
floor(3^max(0,-ell)*z_j / (ba*3^max(0,ell))).
```

Its numerator and residue are both charged. To define its integer pair, put
q=3^max(0,-ell), h=ba*3^max(0,ell), rho=q*z_j mod h, and

```text
A_(a,u) = (D*w*2^(M-j)/h)*q*P_j,
B_(a,u) = (D*w*2^(M-j)/h)*(q*E_j-2^j*rho).
```

At the baseline O'_1(T)>=1 these are integers. For current columns this
source coefficient is 4(D/a)w*3^(O'_a(T)-1); for previous columns it is
2(D/a)w*3^O'_a(T-1). The constant column is (0,D*2^M).
Every column has A_(a,u) z_0+B_(a,u)=D*2^M N_(a,u).

For any integral coefficient vector gamma in the order of all current
thresholds, all previous thresholds, then the constant, define

```text
J_s=gamma dot N(s),    A_s=gamma dot A(s),    B_s=gamma dot B(s),
A_s z_0+B_s=D*2^M J_s.
```

This J_s is a row evaluation, not the proper source height denoted J(x) in
the separate descent construction. A bank consists of rows required to
vanish before a selected nonzero firing. Its integer kernel is saturated;
neither a rational preimage nor a chosen set of unordered rows supplies
chronological occurrence.

## Primitive quality and cost

For a nonzero evaluation let g=gcd(A_s,B_s)>0, (A*,B*)=(A_s/g,B_s/g),
nu=v2(A*z_0+B*), h*=|A*|+|B*|, and Q=2^nu/h*. The odd decoder is
(A*z_0+B*)/2^nu and is retained. If c is the odd part of g, then

```text
Q=2^(M+v2(J_s))*c/(|A_s|+|B_s|).
```

If A_s=0, its primitive form is a unit constant and Q=1. Changing coordinates
from z_0 to n replaces (A,B) by (A,A+B), preserves gcd and precision, and
changes the coefficient l1 height by at most a factor of two.

The elementary fixed-integer consumer is

```text
0 < 2^nu <= |A*z_0+B*| <= z_0*(|A*|+|B*|),
Q <= z_0.
```

Thus an unbounded same-source Q supplier would contradict the existence of
that ordinary integer. The raw coefficient cost ||gamma||_1, the sum of
absolute column charges, and primitive height are different quantities.
No reverse conversion to a different raw-deposit dictionary is asserted.

## Ideal phases

For a fixed palette with nonnegative levels, normalize z_T to q in [2,6)
by a power of 3. In the ideal row replace the previous shifted value by 2z_T
and its odd count by the current odd count. An actual odd step gives exactly
this row after the simultaneous change of one ternary level and odd count.
An actual even step uses 2z_T-1 instead. Away from the finitely many
normalized cuts b_a=norm_3(a) and c_a=norm_3(2a), the two rows coincide.
The ideal row is constant on each intervening half-open cell.
At an initial even step landing exactly on b_a, use its actual previous
profile, whose normalization is still below that cut. Negative-level
crossings can occur across a fractional threshold in an interval of length
one and are outside the exact-cut classification.
