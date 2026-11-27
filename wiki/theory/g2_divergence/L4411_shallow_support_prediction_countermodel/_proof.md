---
name: theory/g2_divergence/L4411_shallow_support_prediction_countermodel/_proof
title: Ascents and long descending blocks in one fixed tape
desc: Disjoint even blocks and sparse odd ascents retain shallow depths and the ternary height bound while forcing an unbounded excess prediction cost.
tags: []
sources: []
created: 2026-10-26T22:20:00Z
updated: 2026-10-26T22:20:00Z
---

# Ascents and long descending blocks in one fixed tape

We prove [[theory/g2_divergence/L4411_shallow_support_prediction_countermodel/_index|the
support countermodel]]. Start with x_0=201. At each stage let r
be the number of already written entries and H their maximum.
Define

$$
L=(r+201)^8,\qquad B=\min\{2j:2j>H\},\qquad T=B+2(L-1).
$$

While the current x satisfies 3x<2T, append the least unused
integer y congruent to 1 modulo 4 in [4x/3,3x/2]. Then append
the block T,T-2,...,B of length L and repeat forever.

## Existence, distinctness, and the full shallow condition

All ascents preceding the immediately previous stage lie below
the current starting value. In the previous ascent, successive
odd values have ratio at least 4/3. The ratio of the endpoints
of [4x/3,3x/2] is 9/8, so this interval contains at most one
previously used ascent value. Its length is x/6 and x>=201;
it contains several integers congruent to 1 modulo 4. Thus an
unused choice always exists. Current-ascent entries lie below
the current x. The new even block lies above all old even
entries and cannot collide with any odd ascent. This proves
distinctness of the entire infinite sequence.

Every ascent increases x by a factor between 4/3 and 3/2.
On leaving the loop, x<T and T<=3x/2, so the jump to the
block top also satisfies the height bound. Descent only
decreases x. Hence at every step

$$
x_{t+1}+1\leq\tfrac32(x_t+1).
\tag{1}
$$

Odd entries are 1 modulo 4 and have depth one; even entries
have depth zero. Every odd entry is therefore pd against the
whole infinite future. There are odd ascents at arbitrarily
late stages because the next top grows faster than the previous
maximum. Block minima tend to infinity, so x_t tends to infinity.
All literal pd projectors at these depth-one cuts vanish as
required. Iterating (1) also gives the usual bound with 27/32.

The construction fails the actual forcing immediately:
x_1=269 while T(201)=302. It supplies no actual divergent orbit.

## The energy comparison

At a block end, write F=P+G where P has R earlier monomials and

$$
G=s^R u^T D_L(s/u^2),\qquad D_L(z)=\sum_{j=0}^{L-1}z^j.
$$

Every nonzero translation-Gram offset for G has opposite signs
in time and space. No such offset connects (0,0) to a different
nonnegative coefficient index. The origin component of
I+M_G^*M_G is therefore isolated, with diagonal L+1. Thus

$$
E(G)=L+1.
\tag{2}
$$

On the torus, z=s/u^2 is Haar distributed and
|1-z|^2(1+|D_L(z)|^2)<=8. The circle mean of log|1-z| is zero,
so

$$
M(G)\leq\log 8.
\tag{3}
$$

Since |P|<=R, the triangular matrices sending (1,G) to (1,G+P)
and conversely have norms at most R+1. Consequently

$$
(R+1)^{-2}(1+|G|^2)\leq1+|F|^2
                     \leq(R+1)^2(1+|G|^2).
$$

Taking quadratic minima and logarithmic means gives

$$
E(F)\geq\frac{L+1}{(R+1)^2},\quad
e^{M(F)}\leq8(R+1)^2,\quad
\frac{E(F)}{e^{M(F)}}\geq\frac{L+1}{8(R+1)^4},
\tag{4}
$$

and

$$
\left(\frac{e^{M(F)/2}}{E(F)}\right)^2
 \leq\frac{8(R+1)^6}{(L+1)^2}.
\tag{5}
$$

The previous maximum is at most 201 plus twice the number of
previous block entries. The ascent to the new target therefore
uses O(log(r+201)) steps, by its minimum multiplier 4/3.
Thus R=r+O(log(r+201)) while L=(r+201)^8. The lower bound
in (4) tends to infinity and the upper bound in (5) tends to
zero. By [[theory/g2_divergence/L4408_phase_corrected_graph_projection/_index|L4408]],
these are the claimed projection and origin quantities.

Let N be the time of the first odd ascent entry immediately
following each block. Then x_N is pd of depth one and F_N is
exactly the block-end prefix under the convention t<N. If the
cut state is included instead, at most one extra monomial is
added; replacing R by R+1 preserves both conclusions.
