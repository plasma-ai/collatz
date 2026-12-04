---
name: theory/spine_potential/record_incidence/L8726_absolute_fourier_endpoint_cost/_proof
title: "Proof of the absolute Fourier cost bound"
desc: "Exact pair-sum separation and second and fourth Fourier moments at a fixed empty window."
tags: []
sources: []
created: 2026-10-28T03:04:11Z
updated: 2026-10-28T03:04:11Z
---

# Proof of the absolute Fourier cost bound

***

The following family shows why passing to the exact swap/permutation formula
and then taking absolute values of all frequencies does not automatically
pay one endpoint unit.

Take the one-B words A^i B A^(n-i-1). Their residues modulo d=2^(n+2) are

```text
r_i=-2^i 3^(-(i+2)) mod d,
r_i=d t_i/3^(i+2) -(2/3)^i/9,                      (C4)
```

where t_i is coprime to three. Set Y=floor((3/2)^n), m=floor(n/8), and use
the subfamily 0<=i<m. For every n>=24,

```text
d/3^(m+1) > 2(3/2)^n+1 >=2Y+1.                   (C5)
```

This is checked exactly at n=24,...,31 and propagated by n->n+8: the two
terms after dividing by d contract by 3^9/2^16 and 3/2^8, respectively.
Every r_i is greater than Y, so this family's actual initial-interval count
is zero at every such depth.

The rational numbers t_i/3^(i+2) have distinct exact denominator exponents.
Their unordered pair sums are distinct modulo one: in a nontrivial equality,
the greatest denominator exponent occurs with coefficient +1,-1,+2 or -2,
none divisible by three, which cannot cancel terms at smaller denominators.
Distinct sums are separated modulo one by at least 3^(-(m+1)). The small
corrections in (C4) change a pair-sum difference by less than 2/9. By (C5),
the circular pair sums of the r_i are separated by more than 2(Y-1).

Let S(h)=sum_i exp(-2 pi i h r_i/d), and let D_Y(h) be the exponential
sum of the integer interval 1,...,Y. An absolute Fourier bound for a
translated interval count is

```text
M=(1/d) sum_(h mod d) |S(h)D_Y(h)|.
```

The separation just proved gives, by exact additive-energy counting,

```text
average_h |S(h)D_Y(h)|^2 = mY,
average_h |S(h)D_Y(h)|^4
   =(2m^2-m)(2Y^3+Y)/3.
```

Holder's inequality therefore forces

```text
M^2 >= 3m^2 Y^2 / [(2m-1)(2Y^2+1)]
      >= m^2/(2m-1).                              (C6)
```

The absolute-frequency cost grows at least as sqrt(m/2), although the exact
positive-origin count is zero. This is an all-depth, fixed-K=1 obstruction
to a bounded error for every separately charged same-count subfamily by
this absolute Fourier calculation. It is not an obstruction to signed
Fourier cancellation, to the full unpartitioned stratum, or to positive A/B exclusion.
Removing the zero-frequency main term changes the bound only by mY/d,
which tends to zero; the growing error is not the density main term.

## Elementary peeling and its finite scope

For a one-B word, r_i is divisible by 2^i and r_i>d/3^(i+2)-1. Thus retain
only positions satisfying

```text
2^i<=Y,     d<=3^(i+2)(Y+1).                      (C7)
```

This discards the early subfamily used above. The repair was tested
exactly, not assumed to work. For n=24,32,48,64,96,128,256,512 the entire
remaining one-B subfamily has zero points in [1,Y]; all its distinct pair
sums are nevertheless separated by more than 2(Y-1), as checked with
integers. Hence the same moment certificate applies. For example:

| n | Remaining positions m | Actual count | Certified M^2 lower bound |
|---|---:|---:|---:|
| 24 | 9 | 0 | >7 |
| 64 | 21 | 0 | >16 |
| 128 | 42 | 0 | >31 |
| 512 | 166 | 0 | >124 |

These last rows are finite exact certificates, not an all-depth pair-spacing
theorem. They refute the proposed unit error after the specific elementary
peeling repair at those depths. They do not refute eventual actual emptiness.

## Verification record

Author-recorded argument. The exact replay checks all eight induction bases
24 through 31, sixteen pair-spacing certificates through n=512, and four
small additive-energy identities. The proof of the early-family all-depth
statement is the rational-denominator separation and induction above. The
post-peeling rows remain finite certificates.
