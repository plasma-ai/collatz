---
name: theory/models_computation/moving_height_blocks/L9765_fixed_reserve_native_families/_proof
desc: |
  Complete native progression proof, fixed original-depth reserve and an exact first-boundary separation.
tags: []
sources: []
created: 2026-10-28T16:30:00Z
updated: 2026-10-28T16:30:00Z
---

# theory/models_computation/moving_height_blocks/L9765_fixed_reserve_native_families/_proof

***

## Native families

Let C0=287,C1=251 be the carries of M0,M1. The proposed incoming
words v0,v1 have length nine, total valuation thirteen and carries
E0=26387,E1=24083. The formulas in the statement give

\[
2^7y_i=3^5x_i+C_i,\quad
2^{13}y_i=3^9p_i+E_i,\quad 81p_i=64x_i-33.
\]

The last identity gives 0<p_i<x_i for all k>=0. Native replay at
k=0 yields the following positive odd paths:

| Word | Successive points, including source and endpoint |
| --- | --- |
| M0 | 9051, 13577, 10183, 15275, 22913, 17185 |
| M1 | 20391, 30587, 45881, 34411, 51617, 38713 |
| v0 | 7151, 10727, 16091, 24137, 18103, 27155, 40733, 15275, 22913, 17185 |
| v1 | 16111, 24167, 36251, 54377, 40783, 61175, 91763, 137645, 51617, 38713 |

Every consecutive numerator has exactly the prescribed valuation.
The common endpoint increment is 39366k=2*3^9 k. Along any reverse
prefix of length l<=9 and valuation sum A_l, its intermediate increment
is 2^(A_l+1)3^(9-l)k. It is even and nonnegative, so the native
oddness, exact valuations and positivity persist for every k>=0.
This also applies to the shorter reference words. Thus the affine
equalities are realized by actual integer orbits for every parameter.

Every source has bit length at least fourteen, whereas its five-edge
reference prefix has valuation sum seven. No block boundary or
absorption occurs before that meeting. Append the actual first-block
tail to v_i: its length is nine plus T-5, giving T+4. This proves
the strict envelope bound at the first actual boundary.

## Exact boundary separation

For x=20391, literal forward replay gives B(x)=36749>x at T=10.
The displayed companion p=16111 reaches it in fourteen edges.
The complete finite search described below finds no p<20391 within
ten incoming edges, proving m_10(36749)=20391. Another checked
witness is x=29787, p=23535, B(x)=161041 and T=11, with incoming
depth fifteen and no smaller source within eleven edges.

For completeness of the finite exclusions, an inverse step is at least
I(m)=(2m-1)/3. An inverse tail of R edges is at least

\[
I^R(m)=(2/3)^R(m+1)-1.
\]

After checking the current point against the threshold x, a branch can
be discarded when 2^R(m+1)>=3^R(x+1). For a proposed next valuation
b, retain it only if

\[
2^{b+R-1}m+2^R<3^R(x+1).
\]

This bounds b finitely and includes every possible smaller descendant
within the budget. The search checks the native congruence and positive
odd intermediate exactly. It has no coefficient ceiling. Exhausted
implementation limits raise an error, never an exclusion.

## Fixed reserve and induction

Fix q once at x. If an actual block has t odd edges, common-tail
transport gives m_(D+t)(B(y))<=m_D(y). Consequently

\[
V_j=\frac{m_{q+T_j}(B^j(x))}{x}
\]

is nonincreasing. The source x in its denominator and the initial
reserve q do not change at later boundaries. If V_j<1, the attaining
positive integer p<x converges under the strong-induction hypothesis;
since its actual orbit meets x's, x converges as well. Nonincrease
alone supplies no finite j with strict improvement.

The families have x=60 modulo 81 and 3 divides x, so no ancestor
at x itself supplies their smaller source. The gain happens at the
common later endpoint. A uniform theorem for this changed consumer
remains open. The original sixteen-boundary descent target is unchanged.

For the native controls, the four-reserve query leaves 3x-1 starts
5,17 and 5x+1 starts 5,17 unpaid. Under 5x+1 it can accept 13
using source 5 and 27 using source 17. Accepting those nonminimal
originals does not remove the nonconvergent minima.
