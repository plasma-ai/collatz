---
name: theory/g1_tower/pointwise_slack/L8863_fixed_length_clock_threshold/_proof
desc: |
  Exact place product and an integral coefficient obstruction prove the fixed-length threshold from the Subspace Theorem.
tags: []
sources: []
created: 2026-10-28T15:26:19Z
updated: 2026-10-28T15:26:19Z
---

# theory/g1_tower/pointwise_slack/L8863_fixed_length_clock_threshold/_proof

***

All logs are base two. Put B_j=sum_(i<j)K_i, E_j=sum_(i<j)D_i,
N=B_r, E=E_r, M=m_0 and X=2^N m_r. The positive integral coordinates

```text
x_0=3^E M,
x_(i+1)=2^B_i 3^(E-E_(i+1)) C_i
```

sum to X. Their prefix P_j=sum_(i=0..j)x_i equals
2^B_j 3^(E-E_j)m_j.

First consider a nonzero integer relation sum a_i x_i=0. If all its
coefficients are equal to alpha, it says alpha X=0 and is zero, a
contradiction. Thus there is a first difference
a_0=...=a_j=alpha, a_(j+1)!=alpha. Modulo 2^(B_j+K_j), later
coordinates vanish, and alpha(P_j+x_(j+1)) vanishes by the path
equation. Consequently

```text
2^K_j divides a_(j+1)-alpha,
max_i |a_i| >= 2^(min K-1).                         (1)
```

This uses the actual integer intermediate bank and odd C_j. It is not
a statement about arbitrary sparse monomials. A second useful bound is
max |a_i|>=3^(min D): at the last nonzero coefficient a_j, necessarily
j>=1, all preceding terms have at least D_(j-1) extra powers of three,
so 3^D_(j-1) divides a_j. The dyadic bound suffices below.

Let H=max_i x_i and g=gcd_i x_i. The first coordinate is odd and the
last is prime to three. At every other prime the coordinate valuations
are those of M,C_0,...,C_(r-1). Hence

```text
g=gcd(M,C_0,...,C_(r-1)), gcd(g,6)=1.
```

At each of infinity,2,3 use the r+1 coordinate forms, replacing one by
their sum. At infinity omit a largest coordinate, at two omit x_0,
and at three omit x_r. Each system has determinant +/-1, and only r+1
choices of the real system occur. For z=x/g the exact product is

```text
product_(v=infinity,2,3) product_l |L_(v,l)(z)|_v
   =(X/H) 2^(-Lambda)/g^(r+1),
Lambda=N-log M-sum_i log C_i.                       (2)
```

Indeed the product over all original coordinate norms is M product C_i;
the replacement factors are X/H, 2^(-N), and 1. Normalization by g
changes only the real factors, by g^(-(r+1)).

If Lambda>=delta log X+log(r+1), positivity gives X/H<=r+1 and H<=X.
The product in (2) is at most X^(-delta)/g^(r+1), which is at most
(H/g)^(-delta). The rational specialization of
[[../library/evertse_1984_sums_of_s_units/_index|Evertse (1984), Theorem 4,
display (17)]] therefore puts z in a finite union of proper rational
subspaces, for each of the finitely many real systems. This is precisely
the source's finite-subspace conclusion for nonzero integral vectors
and fixed independent linear forms at the stated three places.

Enclose these subspaces in integer hyperplanes and let A>=1 bound the
maximum absolute coefficient in their chosen nonzero equations. A is
finite and depends only on r and delta. The homogeneous equations also
hold at x. Choose an integer k>=2 with 2^k>2A. Equation (1) excludes
every exceptional hyperplane when min K>=k, proving the strict inequality.
If the exceptional list is empty, any k>=2 works.

**Limits and controls.** No estimate on A as r varies is available here.
A bound on the number of subspaces does not bound their equation heights.
For signed tolls, H<=X is not valid. If their total X is positive and
0<delta<=1, the corrected absolute-value calculation is instead

```text
P(z) H(z)^delta
 =2^(-Lambda) X^delta (X/H)^(1-delta)/g^(r+1+delta)
 <=2^(-Lambda) X^delta (r+1)^(1-delta),
```

where Lambda uses absolute tolls. This permits the same fixed-length
argument in that range; it imports no positive-carry assertion into
native minus. Native five uses the places infinity,2,5 and the matching
unit hypotheses. Fixed-length thresholds do not exclude native cycles.

**Verification record.** Complete author deduction from the stated
published external premise. Its rational specialization is given above;
no reconstruction or independent audit of the underlying Subspace
Theorem, and no independent review of this deduction, is claimed.
