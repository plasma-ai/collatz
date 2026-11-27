---
name: research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/branch_gain
desc: Exact source margins permit a delayed mixed repair but give no uniformly positive first-branch or residue-weighted gain.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/branch_gain

***

## Full source margin

Fix the original numerical source n. For an actual inverse state x
with positive relative coefficient lambda, put A=(n-x)/lambda.
Then A>0 is exactly original numerical descent.
For the compressed inverse branch E^(k-1)O of the native map,

```text
x' = (2^k*x-c)/a,
lambda' = lambda*2^k/a,
A'-A = ((a*n+c)/2^k-n)/lambda.                (1)
```

This identity retains the full affine carry. It does not replace an
actual guard by a probability. With a=3,c=1,n>1, k=1 has positive
gain (n+1)/(2lambda), and every k>=2 has negative gain.
At x=1 modulo 3, every legal k is even, hence at least two.
Every first-branch average with nonnegative weights then loses
the full margin. This occurs at the actual pairs (n,x)=(159,319)
and (871,8383), so a uniformly positive one-branch drift is false.

A variable-length block can still recover. At the matching cut of
the [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/reference_transport|159/27 merger]], x=319,
lambda=2 and A=-80. The first compressed branch has k=2,
x'=425, lambda'=8/3 and A'=-399/4. Keeping the full mixed path
then reaches the first paid state 155, with

```text
T^31(155) = T^12(159) = 2308,
v155 = 1101111010011101101111110011110,
lambda155 = 2^19/3^12 = 524288/531441,
A155 = 531441/131072 > 0.
```

The continuation eventually reaches 27 with 23 excess odds.
Thus negative local drift is not an obstruction to a delayed paid
block. Conversely no look-ahead block at the fixed endpoint 8383
can reach a source below 871, by the complete finite all-clock
control. A forcing argument must use later endpoints as well.

**Open link.** Prove a source-conditioned variable-block inequality
from actual H1 windows that forces A>0 somewhere. Formula (1) and
these two controls define the required test. They do not themselves
supply a positive accumulated drift.

## All viable integer-reference branches

For a positive ternary unit reference p, write

```text
p_j = (2^(j+1)*p-1)/3,
mu_j = 2^(j+1)/3.
```

The branches retaining a ternary unit reference have two j residues
per period six. Their exact reciprocal coefficient sum is:

| p modulo 9 | Allowed j modulo 6 | Sum of 1/mu_j over all j>=0 |
| --- | --- | --- |
| 1 | 1,3 | 20/21 |
| 2 | 0,2 | 40/21 |
| 4 | 1,5 | 17/21 |
| 5 | 2,4 | 10/21 |
| 7 | 3,5 | 5/21 |
| 8 | 0,4 | 34/21 |

Each row follows by summing a geometric series of ratio 1/64.
Their average is exactly one; the worst row is already subcritical.

Keeping the affine term does not repair all rows. At p=7,
sum(p/p_j)<1/4 over all viable branches. The evidence sums k=j+1
through 30 exactly and bounds the rest by 6/2^30, using
3p/(2^k*p-1)<6/2^k. Thus the test is an upper bound on the
whole infinite row, not a truncation mistaken for the whole sum.

## Residue weighting alone has no uniform surplus

On the compact ternary unit space with normalized Haar measure, let

```text
Lf(r) = sum (3/2^k)*f((2^k*r-1)/3),
```

where k>=1 and the sum keeps only those branches with a ternary
unit image. For each k, put z=(2^k*r-1)/3. Then
r=(3z+1)/2^k, so the image of the unit domain has Haar measure
scaled by 1/3. Therefore, for bounded nonnegative f,

```text
integral Lf = sum_(k>=1) 2^(-k) integral f = integral f.
```

No positive locally constant residue weight can satisfy
Lf>=(1+epsilon)f uniformly for epsilon>0: integrate to get a
contradiction. The same holds for any fixed iterate of L.
An assertion for all sufficiently large positive unit integers would
also extend to this compact space, by their density and uniform
convergence of the weighted series.

This is a precise obstruction to a uniform finite-residue weighting
of this integer-reference operator. It is not a theorem against a
weight using ordinary height, the original source, a thin H1-selected
subtree, or a variable stopping block. Nor does filtering this
operator after reserve exhaustion enumerate all actual incoming heads:
[[theory/g1_tower/L3920_deferred_reference_conductor/_index|the reference may then be rational]].

For general odd prime a and c prime to a, the analogous unit branch
operator has weights a/2^k and inverse change of variable
r=(az+c)/2^k, with Haar factor 1/a. It has the same integral
identity. Thus this averaging mechanism alone does not distinguish
3x+1 from 3x-1 or 5x+1. Formula (1) is tested in all three native
maps by the [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/evidence/_index|shared checker]].
