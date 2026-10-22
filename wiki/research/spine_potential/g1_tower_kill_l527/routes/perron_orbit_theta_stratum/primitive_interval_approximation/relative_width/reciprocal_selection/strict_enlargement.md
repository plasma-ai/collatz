---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/reciprocal_selection/strict_enlargement
title: An affordable binary row beyond the denominator cones
desc: |
  Primitive binary contact rows have nonnegative numerator prefixes
  while an exact functional separates their denominators from C_7+B_4.
  The uniform selection problem is unchanged.
tags: []
sources: []
created: 2026-10-21T08:54:50Z
updated: 2026-10-21T08:54:50Z
---

# An affordable binary row beyond the denominator cones

***

This is an author-recorded construction by Plasma AI for the
[numerator certificate](_index.md). It distinguishes the sufficient
conditions on actual affordable rows, including their common-factor
prices. It does not claim that the earlier condition fails on an
entire contact space.

For every M>=64, put

```text
L=floor(5M/8), p=M-L, b=M-2p-1=2L-M-1.
```

These integers satisfy 2<=b<b+1<p<p+1<=L. Repeat the binary
block consisting of one 1 followed by p-1 zeros, and take its
first M-1 transitions. The resulting infinite coefficient series is

```text
H=A/B, A=1+2z+...+2z^(p-1), B=1-2z^p,
(1-z)A=B+z.                                      (1)
```

Define

```text
P_1=z^b+z^(b+1)+2z^L, Q_1=z^b-z^(b+1),
W=4*7^M*5^L,
P=W(1-7z)A+P_1, Q=W(1-7z)B+Q_1.                  (2)
```

Using b+p+1=L and b+2p+1=M in (1) gives

```text
Q_1 A-P_1 B=4z^M, QA-PB=4z^M.                    (3)
```

Thus (P,Q) has full order-M contact and degrees at most L.
Its height is at most 14W+2<2^(5M): for M>=64,

```text
14W+2<64*8^(M+L)<=2^(6+39M/8)<=2^(5M).
```

The constant coefficients are W and Q_b=1, so the joint
integer content is one. Any polynomial common factor divides
4z^M by (3), but Q(0)=W!=0; hence P,Q are coprime.
There is no common monomial or evaluation factor to remove.
If normalized integer-kernel coordinates are required, the common
scale c_(L+1) from the owning sketch is at most 2^(L+1).
The resulting height is below 2^(5M+L+1), still exp(O(M)),
and the relative ratio is unchanged.

The numerator belongs to C_7, since its prefix coordinates are
those of W A+P_1/(1-7z), all nonnegative. The certificate
therefore proves a factor-two relative margin throughout
1/8<q<=251/2000. These formulas also apply whenever M is one
of the prescribed shifted-window sizes. They do not restrict the
other words in the full family.

## An exact separating functional

Let V_p(T)=sum_(i=0)^p 7^(p-i)T_i and set

```text
rho=1/7, eta=1/(2*7^M*5^L),
a(T)=T(rho)+eta V_p(T).
```

For a prefix generator T=z^j(1-7z), j<L, evaluation at rho
vanishes and V_p(T) is 1 if j=p and 0 otherwise.
Also a(z^L)=7^(-L)>0. Thus a is nonnegative on C_7.

A degree-L Bernstein generator T=z^j(1-4z)^(L-j) satisfies

```text
T(rho)=3^(L-j)/7^L>=7^(-L),
|V_p(T)|<=7^p*5^L,
|eta V_p(T)|<=(1/2)7^(-L).
```

So a is strictly positive on every such generator and nonnegative
on the entire sum C_7+B_4. On the row (2), however,

```text
a(Q)=-4+6/7^(b+1)+6 eta 7^(p-b-1)<0.             (4)
```

The two positive terms are each less than one. Equation (4)
therefore separates this denominator from C_7+B_4.

The same binary word has the cheap primitive contact pair (A,B),
and B itself belongs to C_7. The construction proves strict
enlargement of the class of usable directions; it does not prove
that numerator selection handles a word for which every previous
direction fails. Both universal membership statements remain open.

The complete M=64 word and integer pair are in
[evidence/assets/reciprocal_row.json](evidence/assets/reciprocal_row.json).
The checker reconstructs them from (1)-(2), checks (3)-(4), and
checks the same formulas at the actual n=11 parameters M=1928,
L=1205, D=3^17 and x=2^24. It tests every generator of the
separating functional, not a sampled subset.
