---
name: theory/models_computation/moving_height_blocks/L9769_ternary_inverse_reserve_barrier/_proof
desc: |
  Divisibility transfers the excess inverse word to the positive carry; a small integral ancestor and the absorbing orbit of 1 exclude payment.
tags: []
sources: []
created: 2026-10-28T18:00:00Z
updated: 2026-10-28T18:01:05Z
---

# theory/models_computation/moving_height_blocks/L9769_ternary_inverse_reserve_barrier/_proof

***

Put K=287/115<3. Write the reference identity as
2^A y=3^T x+C. L9764 gives Q=C/3^T<=K, and every
nonempty reference prefix is above x.

## Equal-depth companions

Suppose a positive odd m also reaches y in exactly T odd edges.
Comparing the two native inverse paths from y, L9764 gives
m=2^delta x+d. Either m=x, or delta>=1 and d is a positive
odd integer with

\[
0<d<2^{\delta}Q\le 2^{\delta}K.
\]

The other state permitted by L9764, (delta,d)=(0,2), cannot occur
at the source end. The last reference inverse valuation is the
first forward valuation, which is 1 for both M-words. The reverse
update is delta'=delta+b-1. A positive delta cannot reach zero.
From identity, b=1 preserves identity and larger native b gives
positive delta. From (0,2), the reference point is 2 modulo 3,
so its companion is 1 modulo 3 and b is even, at least 2.
This also gives positive delta.

## Any reserve paid by ternary divisibility

Let 0<=q<=r=v3(x). The original x attains the bound
m_(T+q)(y)<=x. Assume a smaller positive odd p reaches y within
T+q edges. L9764 excludes a path of at most T edges. Thus its
length is T+e for some 1<=e<=q. Put m=S^e(p), so m has
exactly T remaining edges to y.

The identity case m=x is impossible: 3 divides x, and a positive
odd multiple of 3 has no native inverse under S. In the other case
use the representation above. Reverse the e edges from m to p,
with valuations b_1,...,b_e and cumulative B_i. Since 3^e divides
x, the same reverse operations starting from d are integral. More
explicitly, write each intermediate as

\[
m_i=\frac{2^{\delta+B_i}}{3^i}x+d_i,\qquad
d_0=d,\qquad d_i=\frac{2^{b_i}d_{i-1}-1}{3}.
\]

The first term is an even integer, so d_i is odd and integral.
Starting from d>0, the recurrence makes every d_i positive.
Thus these are native positive inverse edges of d. At the end,
for a positive carry E,

\[
p=\alpha x+d_e,\qquad
\alpha=\frac{2^{\delta+B_e}}{3^e},\qquad
0<d_e=\frac{2^{B_e}d-E}{3^e}<\alpha K.
\]

If p<x then alpha<1, hence the positive odd integer d_e is
less than 3 and must equal 1. Its native forward orbit returns to
d after e edges, but S(1)=1. Therefore d=1. The identity
3^e d_e=2^{B_e}d-E then gives 2^{B_e}>3^e, contradicting
alpha<1. This proves the assertion for every q<=r, including
q=0 by L9764.

## Four additional edges when r>=6

Assume now r>=6 and a smaller source has length T+e with
r<e<=r+4. Put s=e-r, so 1<=s<=4. Reverse the first r
edges from m. The same divisibility argument gives

\[
m_r=a x+d_r,\qquad
a=\frac{2^{\delta+B_r}}{3^r},\qquad 0<d_r<aK,
\]

where d_r is a positive odd native r-step ancestor of d.
Every positive inverse edge is at least I(z)=(2z-1)/3. Iterating
this increasing affine map for the remaining s edges gives

\[
p\ge (2/3)^s(m_r+1)-1.
\]

If p<x, then

\[
a< (3/2)^s(1+1/x)
\le \frac{81}{16}(1+3^{-r}),\qquad
d_r<\frac{287}{115}\frac{81}{16}\frac{730}{729}<13.
\]

Hence d_r belongs to {1,3,5,7,9,11}. Their exact trajectories to 1
are

- 1;
- 3,5,1;
- 5,1;
- 7,11,17,13,5,1;
- 9,7,11,17,13,5,1;
- 11,17,13,5,1.

The odd counts t and valuation sums A_0 are respectively

| Source | t | A_0 |
| --- | --- | --- |
| 1 | 0 | 0 |
| 3 | 2 | 5 |
| 5 | 1 | 4 |
| 7 | 5 | 11 |
| 9 | 6 | 13 |
| 11 | 4 | 10 |

All t<=6 and A_0>=2t. Because r>=6, S^r(d_r)=d=1.
For this comparison one may use the raw native map at 1: each
additional edge has valuation 2, and removing such loops preserves
every at-most-depth minimum. Thus
B_r=A_0+2(r-t)>=2r and

\[
a\ge 2(4/3)^r
\ge 2(4/3)^6
>\frac{81}{16}(1+3^{-6})
\ge \frac{81}{16}(1+3^{-r}).
\]

This contradicts the upper bound on a. The larger reserve r+4
therefore still cannot produce a smaller source.

## Actual boundaries and unbounded native families

If p<x reached an actual boundary at reference depth T_j within
T_j+b(r) edges, append the actual remaining reference tail to y.
It would reach y within T+b(r) edges, contradicting the result.
The original prefix from x attains equality at that boundary.
The threshold and reserve remain those of the original x.

For any finite M-word and any r, its native source is an odd
residue modulo 2^(A+1), where A=7 times its letter count.
The Chinese remainder theorem combines this condition with
x=0 modulo 3^r. Positive solutions are unbounded; selecting a
lift not divisible by 3^(r+1) gives v3(x)=r exactly.
This proves realizability of the finite families, not that one
positive integer realizes infinitely many letters or any specified
number of moving-height boundaries.

The proof uses positive 3x+1 carry, odd integral inverse constants,
and S(1)=1. Its pair invariant is not available unchanged for 3x-1.
For 5x+1 the inverse modulus and carry bounds change, and the odd
orbit of 1 is not absorbing. No control convergence follows.
