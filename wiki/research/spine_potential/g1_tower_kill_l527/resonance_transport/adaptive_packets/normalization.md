---
name: research/spine_potential/g1_tower_kill_l527/resonance_transport/adaptive_packets/normalization
desc: "Quality-derived exhaustive coefficient and clock ranges, finite signed repairs, and the exact scope of the next width obstruction."
tags: []
sources: []
created: 2026-10-26T20:40:00Z
updated: 2026-10-26T20:40:00Z
---

# research/spine_potential/g1_tower_kill_l527/resonance_transport/adaptive_packets/normalization

***

## One finite orbit and its pole query

Compose the depth list d_0,...,d_r and gaps g_0,...,g_(r-1) using
(D,K,A)->(D+d,K+g+d',3^d A+2^K(2^g-1)). Put h=d_r,
a=D+h and C=3^h A+2^K. Choose N sufficiently large in the
progression 2^N=C modulo 3^a, and put L=N-K. Then

```
M_0=(2^N-C)/3^a,
M_r=(2^L-1)/3^h
```

are positive odd integers on the prescribed actual reset chain. At a
prefix (D_j,K_j,A_j), its suffix satisfies

```
a_j=a-D_j, N_j=N-K_j,
C_j=(C-3^(a-D_j)*A_j)/2^K_j,
M_j=(2^N_j-C_j)/3^a_j.                               (1)
```

The modular lifting and positivity checks establish every intermediate
bank without expanding the enormous integer 2^N. Different support
choices at a suffix all refer to this same M_j.

The basic exact fixtures are as follows. Unlisted gaps equal one.

| Depths | Gaps | D | K | a | C | N |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 2,2,2,2,2 | 1,1,1,1 | 8 | 12 | 10 | 26281 | 19698 |
| 3,3,3,3,3 | 1,1,1,1 | 12 | 16 | 15 | 1209121 | 9057076 |
| 3,3,2,2 | 1,1,1 | 8 | 10 | 10 | 5659 | 27472 |
| 2,3,2,3,2,3 | 1,1,1,1,1 | 12 | 18 | 15 | 4581091 | 2214522 |
| 2,3,4,5,6 | 1,1,1,1 | 14 | 22 | 20 | 735784441 | 1913499148 |
| 2,3,3,5,6 | 1,1,1,1 | 13 | 21 | 19 | 265058387 | 121480095 |
| 4,1,2,1,4 | 1,2,1,1 | 8 | 13 | 12 | 77285 | 132961 |
| 3,3,2,2 | 2,3,1 | 8 | 13 | 10 | 42113 | 20347 |

The packet class fixes bank exponent a and uses marked coordinate
b*2^s*3^a M_0, b positive and prime to 6. Corrections are signed
c_i*2^u_i*3^v_i, with c_i prime to 6, minimum dyadic clock zero,
u_i<=N+s and envelope a+delta. For unchanged exact total the correction
sum is b*2^s C. At lambda=3/2,kappa=1/2, positive gain over the
terminal pole's quality Q_0=L-h/2 is exactly

```
P^3 < 2^(2K-D+2s-delta), P=b*product_i |c_i|.          (2)
```

Overall sign can be reversed to make b positive. A packet with positive
relative gain is strong for these sufficiently large N. All nonempty
subsum checks, including bank-containing ones, remain required.

## Complete one- and two-correction searches

First fix s=0. Equation (2) forces 0<=delta<2K-D and
P<=floor(cuberoot(2^(2K-D-delta)-1)); every coefficient and b is
bounded by P. A single correction is determined by factoring bC.
With two corrections, exactly one is odd. Enumerating its coefficient
and ternary exponent determines the other by exact subtraction and
normalization. Hence this is an exhaustive search, not a chosen
exponent cap. Five fixtures, from the alternating chain through the
mixed-gap chain, have no positive-gain support in this class.

For depths 3,3,2,2 the unique positive-gain support in this class is

```
5659=3^3+11*2^9, P=11, 11^3<2^12.                  (3)
```

This repairs a larger-priced support obtained by merging the earlier
terms, and every tested common-denominator block partition fails on
this fixture. It illustrates why the full signed identity matters.

For s>=1 and strict envelope a, primitivity forces both corrections
to be odd. From their sum and product,

```
b^2*C*2^s <= 2*3^a*P,
C^3*2^s < 2^(2K-D+3)*3^(3a).                        (4)
```

This bounds s and b. The smaller ternary clock is at most v3(C).
After dividing it out the remaining equation is c_1+Q*c_2=T,
Q a power of 3, T>0. Under |c_1*c_2|<=B, all possible c_2 lie in
the two rational intervals

```
|c_2|<=2B/T  or  |c_2-T/Q|<=2B/T.
```

Indeed if |c_2|<=T/(2Q), then |T-Qc_2|>=T/2; otherwise the product
bound controls the second distance. Enumeration followed by the exact
product check exhausts both intervals. All eight strict-envelope
shifted two-correction classes are empty. Their largest shifts allowed
by (4), in table order, are 22,33,25,31,39,38,29,22.

## Wrapping in the same two-correction class

Allow the correction total b*2^s C+q*2^(N+s+1), so that the exact
valuation is still N+s. For s>0 its valuation is s. The two odd terms
give 2^s<=2*3^a*P, hence the q-independent bound
2^s<2^(2K-D+3)*3^(3a). At every such s the exact coefficient bound
Pmax from (2) satisfies

```
Pmax*(C*2^s+2*3^a)<2^(N+s+1),
```

forcing q=0. The maximum shifts checked are
66,94,62,98,128,122,78,68. At s=0, write R=bC-c*3^v after the
odd correction. It cannot be zero because the remaining even term
would exceed the allowed dyadic clock N. Put B=Pmax*(C+3^a).
Its clock is v2(R), and
B*(1+Pmax*3^a)<2^(N+1) again forces q=0. All these inequalities are
checked exactly. This excludes wrapping only at this fixed marked
exponent and strict envelope with at most two corrections.

## Complete three-correction search and signed repairs

Fix s=0 and an envelope a+delta. At least one correction is odd;
enumerate it as c_1*3^v_1 within (2). The remaining sum R is even
and cannot be zero. If the other two dyadic clocks differ, their
smaller clock is v2(R); choosing that term determines the last term
uniquely. If the two clocks agree, their common value is less than
v2(R); divide it out and use the two-interval enumeration above.
The common value zero includes three odd corrections. These cases
are exhaustive. When delta>0, some correction attains a+delta;
solving the corresponding ternary congruence accelerates enumeration
without dropping solutions.

Each of the following is the unique strict-envelope positive-gain
three-correction support for its fixture, up to term order:

```
735784441=17*3^16-35*2^3*3^6+2^22,
P=595, 595^3=210644875<2^30;

265058387=41*3^3-2^10*3^9+17*2^24,
P=697, 697^3=338608873<2^29.                          (5)
```

Including the bank, these have width four. The second correction
clock 24 exceeds its prefix K=21 but is below the packet valuation
N=L+21; a prefix-only clock cap would wrongly discard it. Requiring
two unit correction coefficients also misses both repairs. Correction
subsums are checked exactly; bank dominance excludes all others.

## A larger width-four failure and its repair

For depths 2,3,4,5,6,7, unit gaps give

```
D=20, K=30, a=27, A=735784441,
C=1610234314291, N=2802534563208.
```

There is no positive-gain support with s=0, marked exponent 27,
unchanged exact total and at most three corrections, at these prices.
Every possible envelope is included: (2) forces delta=0,...,39 and
all forty are exhausted. Bank multipliers and arbitrary signed
coefficients are bounded by quality, not chosen cutoffs. This excludes
neither bank shifts, wrapping, changed marked exponent, other prices,
nor intermediate carriers of nonpositive relative gain.

Width five repairs it:

```
C=17*3^23-35*2^3*3^13+2^22*3^7+2^30,
P=595, 595^3<2^40.                                  (6)
```

A separate bounded construction test uses b in {1,5,7,11}, shifts
1,...,12, ternary slack at most six, and two odd correction
coefficients of absolute value at most 31. It solves and prices the
third coefficient exactly. Its 13,446,048 pairs yield no support.
This is a bounded failed construction, not an exhaustive obstruction.
The [[research/spine_potential/g1_tower_kill_l527/resonance_transport/adaptive_packets/ordered_loss|ordered
path tests]] show how (5)-(6) behave across their same-bank suffix lists.
