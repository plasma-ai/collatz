---
name: theory/g2_divergence/L11086_all_order_face_obstruction/_proof
title: "An all-order face obstruction on one automatic word \u2014 argument"
desc: "Complete argument, controls and exact limitations."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# An all-order face obstruction on one automatic word — argument

***

The exact base certificate has K=11, h=22 and Hankel matrix
H=(w_(i+j))_(0<=i,j<11) of determinant 1. The 34 coefficients
satisfy the characteristic recurrence

```text
f(T)=T^11-T^9-T^8+T^3+T^2-1.
```

Direct rational substitution gives f(147/125)<0<f(1177/1000).
Choose a real root rho in this interval. Solve
H*v=(1,rho,...,rho^10). The recurrence and these initial equalities
give sum_j v_j*w_(m+j)=rho^m for 0<=m<=23. Consequently every
triangular column pairs to rho^m*(rho-1)^d>0, all 253 of them.
This rules out every nonzero nonnegative contact vector.

An exact integer separator for those 253 columns is

```text
[-47435147584601350608234262, -40326380272673815207800912,
 13152194358917553485892523, 58616316362286350634263954,
 49831907017745966181245219, 42363954460689703069251449,
 36015170699934621991910593, 30617833888690099298874842,
 -21405790127269581374519813, -65633004588624721290785435,
 -55797054215094826180098159].
```

Its minimum integer pairing is 30855884. The evidence checks every
pairing, the determinant, recurrence and polynomial identities modulo f;
floating feasibility is not the certificate. The positive finite source

```text
11559030492859211573877793746498775827505931129511594245794832678855376896
```

is 106 modulo 115, realizes w under 128*y'=243*y+115*e, and has
Delta^d y_1>0 for d=1,...,22. The positive Bernstein identity
Delta^d y_m=sum_(j=0)^(m-1) binom(m-1,j)*Delta^(d+j)y_1
makes every triangular difference positive. Direct integer checking
also verifies them all. This finite source is distinct from the
18-digit GE fixture and is not extended beyond its guard.

To obtain one infinite word with bad scales, let
P(X)=sum_(j=0)^33(1-2w_j)X^j and
G(X)=sum_(n>=0)(1-2E_n)X^n. The base-digit definition gives, for
L=34^t,

```text
G(X)=Q_L(X)G(X^L),
Q_L(X)=product_(j=0)^(t-1) P(X^(34^j)), deg Q_L=L-1.
```

Let F=sum E_n X^n and put

```text
D=1-X^2-X^3+X^8+X^9-X^11,
A=X^6+X^7-X^8-X^9-X^10,
A_g=D/(1-X)-2A.
```

The base prefix gives F=A/D+O(X^34) and G=A_g/D+O(X^34).
Hence

```text
D(X^L)F(X)=A_L(X)+O(X^(34L)),
A_L=[D(X^L)/(1-X)-Q_L(X)A_g(X^L)]/2,
deg A_L<=11L-1.
```

D(1)=0 makes the quotient polynomial. A_L is integral because its
coefficients equal the corresponding prefix of the integral product
D(X^L)F. These are formal power series identities, not realizability
assertions.

The growing mode does not cancel. Put theta=rho^(-1/L). Since A,D
are coprime, A_g(1/rho)=-2A(1/rho)!=0. Coprimality follows also
from det H=1: a cancellation would give a proper rational function
of denominator degree at most ten whose first 21 coefficients are w,
forcing rank H<=10. Moreover P(1)=-4 and, for 199/200<=u<=1,

```text
P(u)<=P(1)+sum_(j=0)^33 |u^j-1|
    <=-4+561/200=-239/200<0.
(199/200)^34<1000/1177<1/rho.
```

Every factor of Q_L(theta) is therefore nonzero (Q_1=1).
At theta the numerator A_L is -Q_L(theta)A_g(1/rho)/2 !=0.

For precision, a recurrence z_(m+N)=sum_(i=0)^(N-1)c_i*z_(m+i)
with characteristic root sigma has a left companion eigenvector
v_j=sum_(i=0)^j c_i*sigma^(i-j-1); its last coordinate is 1.
If A_0 is its generating numerator then direct expansion gives
sum_j v_j*z_j=sigma^(N-1)*A_0(1/sigma).
Apply this with N=11L, sigma=rho^(1/L)>1 and numerator A_L.
The nonzero numerator produces pairings C*sigma^m throughout the
guarded recurrence, C!=0. Reverse the separator's sign if necessary.
Every difference column then has positive pairing
|C|*sigma^m*(sigma-1)^d. The largest required index is 33L,
inside the length-34L guard.

Thus one fixed formal word has obstructed unbounded scales. It does
not have a proved infinite ordinary source. In fact
[[theory/g2_divergence/L11087_automatic_word_paid_repairs/_index|L11087 supplies two paid constructions at other cuts of this same word]].
The obstruction leaves selected same-source renewal open.


**Verification record.** Author-recorded complete argument, not independently reviewed. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/evidence/_index|Finite executable evidence]] checks the displayed witnesses and algebra; it does not prove an unspecified infinite source estimate.
