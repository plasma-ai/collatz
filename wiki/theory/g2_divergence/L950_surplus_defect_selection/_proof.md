---
name: theory/g2_divergence/L950_surplus_defect_selection/_proof
title: Proof of selection across the surplus defect family
desc: |
  A uniform signed-run argument qualifies every defect position.
  Two paid quotient seeds and an integral reciprocal correction
  give direct selectors and all rational quotient directions.
tags: []
sources: []
created: 2026-10-21T13:44:56Z
updated: 2026-10-21T13:44:56Z
---

# Proof of selection across the surplus defect family

***

Write e=r+1=8192 and F0 for the unmodified prefix. The retained
L803 and L808 inputs give

```text
G=(1-X^8144)(1+X^16+X^32+X^48),
G F0=J modulo X^(3r+1), deg J<=e,
gcd_Q[X](G,J)=1, J(1)=558,
G(0)=1, leading(G)=-1, G(1)=0, W(G)=8.                (1)
```

All finite data used here are reconstructed in [evidence/main.py](evidence/main.py).
The base sign word is read literally and its channel formula is
checked. No private input or discovery search is required.

## Qualification on the entire interval

The modified index satisfies N>=18021>2r+1. In particular the
actual difference-complexity jump at lengths 16380 and 16381 is
unchanged. The base qualification also certifies nonsingularity
over F_23 of the sign Hankel matrix on a_1,...,a_(2r-1) and
the difference Hankel matrix on g_2,...,g_(2r). Both remain
unchanged. Columns r+1,...,2r of M_h form the sign matrix
up to reversals. In columns r,...,2r of the augmented matrix,
successive column differences produce the difference matrix above
an all-zero row, with the remaining last-row entry one. These
minors prove the claimed ranks at the same prime.

For the complexity surplus, put C=G/(1-X), of degree r with
C(0)=1, and D=sum_(j>=0)(a^h_(j+2)-a^h_(j+1))X^j, truncated
at the available differences. Identity (1) gives

```text
[CD]_j=0 for r<=j<N-2,  [CD]_(N-2)=delta.             (2)
```

Indeed X^2 D=(1-X)Fh-a^h_0-(a^h_1-a^h_0)X modulo
X^(3r+1), and the subtracted terms after multiplication by C have
degree at most r+1. The first modified coefficient of GFh is delta at N.
Thus C is a normalized order-r connection on the first N-2
differences. The earlier jump gives the matching lower bound r.

Work over F_23, where delta=2 or -2 remains nonzero. Let E
be any normalized connection of order l on the first N-1
differences. Write P=trunc_(r-1)(CD) and R=trunc_(l-1)(ED).
Then C R-E P=E(CD-P) modulo X^(N-1). The right side
has first nonzero coefficient delta at degree N-2 by (2) and E(0)=1.
The polynomial C R-E P has degree at most r+l-1. Hence

```text
l>=N-r-1=2r-h-1.
```

Complexity is nondecreasing on longer prefixes, proving the stated
bound at length 3r-1. At h=6552 it gives 9829, which is at
least 6r/5-1; decreasing h only strengthens it. This elementary
argument supplies the surplus without using any rational basis-degree
inference.

The complete base signed scan has longest agreement 47 and
maximum rational score 14630. At a fixed positive lag, flipping
one sign changes the comparison at at most two positions. Any
modified agreeing run that meets a changed comparison splits into
at most three old agreeing runs separated by those positions.
Its length t is therefore at most 3*47+2=143. If j=i+k is
its later start, meeting the modified source coordinate also gives
j>=N-(t-1)>=N-142. Its rational score is consequently at most

```text
1750*143-231*(18021-142)=-3879799<0.                  (3)
```

A run avoiding the changed comparisons was already an old run
and has score at most 14630. The old attainer (8,12,11,-1)
uses indices at most 30, so it survives every modification.
This proves the exact maximum over both signs, all positive lags,
overlaps, starts and boundary-truncated runs. Finally
243^250>2^1981 gives log_2(243/128)>231/250, and
14630<25r gives the strict E_r bound.

## The whole integer quotient

Apply [[theory/g2_divergence/L949_integral_defect_position_quotient/_index|L949's
complete quotient]] to (1), N=3r-h and delta=-2a^0_N.
Its full lattice has h+2 coordinates k_0,...,k_h,b and exactly
the coefficient congruences

```text
rem_G(u_h[-delta trunc_h(G sum_(j=0)^h k_j X^j)
                   +bX^(h+1)])=0 modulo d,            (4)
u_h/d=rem_G(X^(3r-h)J^(-1)).
```

The integer section and unique free shifts are those in L949.
The denominator d is common to all h. The character is
558 Q(1)=B(1). Thus (4) covers every integer vector, not
only the supplied short ones. The three- and four-coordinate
cases h=1,2 are also computed by complete congruence intersection
in the evidence.

## A direct selector with its total height paid

For each L808 seed Q_i*, let (k_i,b_i) be its retained parameter
pair. Its exact cross polynomial is

```text
Q_i* J-P_i G=X^(3r)(-2k_i+b_i X).                    (5)
```

These two parameter pairs are an integral basis of L808's plane.
Their fully reconstructed vectors have degree at most e, height
less than H0=2^20514, and sums respectively 7 and 21 modulo 23.
The retained parameters also have b_i even and |b_i|<4H0.
The evidence checks all these arithmetic inputs anew.

For epsilon=2/delta in {-1,1}, L949 constructs

```text
Q_(i,h)=Q_i*+G trunc_h((epsilon k_i X^h-Q_i*)/G).      (6)
```

It preserves the entire integer kernel equation and the sum, and
has degree at most e+h. Its parameter in (4) is
A=epsilon k_i X^h, b=b_i, with cross polynomial
B=X^h(-2k_i+b_i X). In particular this is an integral class
in the full lattice, with no denominator clearing left unpaid.

The exact formal reciprocal is

```text
1/G=(1-X^16)/[(1-X^8144)(1-X^64)].                    (7)
```

For h<=6552<8144, its nonzero coefficients up to h are
the positive terms at 64j and negative terms at 64j+16.
They do not overlap. Therefore

```text
I_h=sum_(j=0)^h |[1/G]_j|
    <=2(floor(h/64)+1)<=206.
```

The full reconstruction bound from L949 is

```text
H(Q_(i,h))<H0[1+8(1+206)]=1657 H0<2^20525<2^(3r).
```

Since 2*20525<9r, this also proves H(Q_(i,h))^2<=2^(9r)
by integer comparison. The construction uses p=23 for qualification
and escape at the same actual level throughout the interval.

## Restoring every rational quotient direction

The map (6) alone loses h independent directions, as L949 proves.
It can be completed without paying a new large denominator. For
each seed i and 0<=t<=h, define an integral backward representative

```text
V_(i,0)=Q_i*,
V_(i,t)=X^(-t)[Q_i*-G trunc_(t-1)(Q_i*/G)], t>=1.
```

The bracket has its first t coefficients zero, so the division by
X^t is integral. For t>=1 the result has degree below e and is
congruent to X^(-t)Q_i* modulo G. Set s=h-t and

```text
B_(i,t)=X^s(-2k_i+b_i X),
A_(i,t)=-(1/delta)trunc_h(B_(i,t)/G),
R_(i,t)=V_(i,t)+G trunc_h((A_(i,t)-V_(i,t))/G).       (8)
```

Both coefficients of B_(i,t) are even, while delta=2 or -2.
Thus A_(i,t) is integral. Moreover
-delta trunc_h(G A_(i,t))=trunc_h B_(i,t), so B_(i,t)
has the form required in (4). Equation (5) and the backward
congruence give R_(i,t)J=X^N B_(i,t) modulo G. The complete
quotient proof therefore shows R_(i,t) is an integer member of
ker M_h, of degree at most e+h, with
558 R_(i,t)(1)=B_(i,t)(1)=b_i-2k_i. Its sum equals Q_i*(1).

The two linear polynomials -2k_i+b_i X are independent over Q:
their determinant is -2 times the nonzero determinant of the two
parameter pairs. They span all polynomials of degree at most one.
Their shifts by s=0,...,h consequently span all polynomials of
degree at most h+1. The triangular map (A,b) to B in L949 is
an isomorphism over Q, because its first h+1 diagonal entries
are -delta and its final diagonal entry is one. Thus the
2(h+1) polynomials R_(i,t) span the entire rational quotient.
Adding X^(h+1)G,...,X^(r-1)G supplies the full rational kernel.

The backward step and (7) give H(V_(i,t))<1649H0 for every t.
Also W(B_(i,t))/2=|k_i|+|b_i|/2<3H0, so
H(A_(i,t))<618H0. Every coefficient in the last correction
in (8) is bounded by 206(1649+618)H0. Consequently

```text
H(R_(i,t))<[1649+8*206*(1649+618)]H0
           =3737665 H0<2^20536<2^(3r).               (9)
```

The free shifts have height one. This is a bound on every original
coefficient of the entire displayed family. No claim that it is an
integral basis, or that a basis index controls its height, is needed.

## Exact scope

Equations (3), (6) and (9) cover every integer h in the declared
interval, not just the controls selected for explicit reconstruction.
The full lattice description has no omitted integral directions.
The positive conclusion uses the special exact recurrence, its small
truncated reciprocal, and the two paid seed vectors. Complexity
surplus by itself supplies none of these three inputs.

Thus this family cannot refute the all-surplus rate 9/2 assertion.
It does not prove that assertion for other windows or provide
unbounded good levels on any fixed source. The source-uniform
SM(a) and SM(b) consumers and the extension beyond pair balance
remain separate obligations.

**Verification record.** Author argument and exact finite input
reconstruction. The elementary proofs, not sampled success, carry
the parameter interval. Independent verification is not recorded.
