---
name: theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction/_proof
desc: >-
  Uniformly short binary inverse trees give square-summable incoming
  flows. Differences of their root exits are independent fixed vectors;
  doubling chains prove that the identity difference has nonclosed range.
tags: []
sources: []
created: 2026-10-24T09:25:00Z
updated: 2026-10-24T09:29:11Z
---

# theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction/_proof

This is the author-recorded proof of
[[theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction/_index|L1130]].
Throughout, `T` is the shortcut map on positive integers. Write `e_n`
for the standard unit vector and set

\[
(La)(y)=\sum_{T(x)=y}a(x).
\]

Every `y` has at most two predecessors. Cauchy-Schwarz and the fact that
each `x` has exactly one image give

\[
\|La\|_2^2\leq 2\|a\|_2^2.
\]

Thus the prescription on finitely supported vectors extends to a bounded
operator on `H=ell^2(N_{>=1})`.

## 1. Binary inverse trees with bounded edge lengths

For odd `y>1` not divisible by three, choose

\[
A(y)=
\begin{cases}
\{2,4,6\},&y\equiv1\pmod3,\\
\{3,5,7\},&y\equiv2\pmod3.
\end{cases}
\]

For `a` in this set, let `x_a=(2^a y-1)/3`. Each is an odd integer.
As `a` increases by two, `2^a y` runs through `1,4,7` modulo nine.
Exactly one `x_a` is therefore divisible by three. Discard it. The other
two satisfy

\[
x_a>y,\qquad 3\nmid x_a,\qquad
3x_a+1=2^a y,\qquad v_2(3x_a+1)=a\leq7.
\]

For the accelerated odd map `S(x)=(3x+1)/2^{v_2(3x+1)}`, they are two
distinct predecessors of `y`. Their shortcut paths to `y` consist of
the odd starting point followed by `a-1` even points, and take exactly
`a` steps.

Iterating this rule from any odd root `r>1` with `3` not dividing `r`
gives `2^d` distinct odd vertices at depth `d`. Equal-depth collisions
would contradict the unique forward `S`-image, inductively. If depths
differed, applying the shorter path to the root would identify the root
with a strictly larger descendant, also impossible.

## 2. Infinitely many disjoint trees in a known basin

For every integer `k>=2` with `3` not dividing `k`, put

\[
r_k=\frac{4^k-1}{3}.
\]

This is an odd integer greater than one. The order of four modulo nine
is three, so `3` does not divide `r_k`. Also `S(r_k)=1`, and the
shortcut path from `r_k` to `1` takes exactly `2k` steps. Every integer
on its inverse tree, and every intermediate even state, reaches `1`.

Two different root trees have disjoint odd vertices. Otherwise the
unique forward odd orbit of a shared vertex would have two different
last odd predecessors of `1`. All the constructed tree vertices exceed
their root, so the first visit to `1` is indeed after that root.

Give a vertex of tree depth `d` weight `2^{-d}`. For each non-root vertex
include the actual shortcut path from it to its odd parent, including
the starting point and excluding the parent, with that weight at each
state. Include the root's path to `1`, excluding `1`, with weight one.
Add coefficients where even paths overlap. Denote this vector by `f_k`.

Its odd coordinates contribute

\[
\sum_{d\geq0}2^d 2^{-2d}=2
\]

to the squared norm. At an odd parent `y` of depth `d`, the two child
paths can overlap only at the even states `2^j y`, `1<=j<=6`.
Their combined coefficient is at most `2^{-d}`. Different parents
give disjoint groups of even states, by uniqueness of the odd part.
Their total squared-norm contribution is at most

\[
6\sum_{d\geq0}2^d 2^{-2d}=12.
\]

The root's exit contributes `2k-1` even states of odd part one, disjoint
from those groups. Consequently

\[
\|f_k\|_2^2\leq 2k+13. \tag{1}
\]

These estimates also justify the definition coordinate by coordinate:
at most two child paths meet any even state in a parent group.

## 3. Boundary identity and independent fixed vectors

Let `f_{k,D}` include only tree depths zero through `D`, with the root
exit still included. A path from `v` to `w`, with its endpoint `w`
excluded, contributes `e_w-e_v` when acted on by `L-I`.
Every internal odd vertex cancels because the two child weights sum
to its own weight. Thus

\[
(L-I)f_{k,D}
=e_1-2^{-D}\sum_{v\text{ at depth }D}e_v. \tag{2}
\]

The omitted odd vertices have total squared norm `2^{-D}`. The omitted
even groups are indexed by parent depths at least `D` and have total
squared norm at most `12*2^{-D}`. Therefore

\[
\|f_k-f_{k,D}\|_2^2\leq13\,2^{-D}.
\]

The boundary sum in (2) has squared norm `2^{-D}`. Boundedness of `L`
allows passage to the limit, giving

\[
(L-I)f_k=e_1. \tag{3}
\]

Fix `r_2=5`. For every `k>=4` with `3` not dividing `k`, define
`h_k=f_k-f_2`. Equation (3) gives `Lh_k=h_k`. The coefficient of `h_k`
at `r_k` is one, whereas the coefficient of every other `h_j` in this
family at `r_k` is zero. This follows from disjointness of the odd
trees; root exits have no other odd vertices. Hence the `h_k` are
linearly independent.

All their support lies in the known basin of `{1,2}`. Their signed
coefficients and infinite support distinguish them from cycle
indicators. In particular this construction does not produce a
nontrivial cycle.

For finite truncations `h_{k,D}=f_{k,D}-f_{2,D}`, the two leaf sets
are disjoint. Equation (2) also gives the exact diagnostic identity

\[
\|(L-I)h_{k,D}\|_2^2=2^{1-D}. \tag{4}
\]

## 4. Dense nonclosed range

The adjoint is `F=L*`, where `(Fb)(n)=b(T(n))`. If `Fb=b`, then
`b(2^j n)=b(n)` for every `j>=0`. Square summability forces `b(n)=0`
for every positive `n`. Thus `ker(I-F)={0}`, and Hilbert-space duality
gives dense range for `I-L`.

For `M>=1`, set

\[
u_M=M^{-1/2}\sum_{j=0}^{M-1}e_{3\cdot2^j}.
\]

A multiple of three has no odd predecessor: an odd shortcut image
is two modulo three. Its sole predecessor is its double. Therefore

\[
Fu_M=M^{-1/2}\sum_{j=1}^{M}e_{3\cdot2^j},
\qquad \|u_M\|_2=1,
\qquad \|(I-F)u_M\|_2^2=\frac2M. \tag{5}
\]

Suppose `A=I-L` had closed range. Density would make it surjective.
The restriction from `(ker A)^perp` onto `H` is then a bounded
bijection of Hilbert spaces. The bounded inverse theorem gives a
constant `C` such that every unit vector `x` has a preimage `v` with
`||v||<=C`. For arbitrary `b`,

\[
|\langle b,x\rangle|
=|\langle A^*b,v\rangle|
\leq C\|A^*b\|_2.
\]

Taking the supremum over unit `x` yields `||b||<=C||A*b||`,
contradicting (5). The range of `I-L` is therefore not closed.
Both this failure and its infinite-dimensional kernel preclude
Fredholmness.

## 5. The constant coordinate

With `T(0)=0`, the full coefficient space decomposes as
`C e_0` direct sum `H`, and the transfer operator is `I` direct sum
`L`. Its identity difference has range zero direct sum `ran(I-L)`,
still nonclosed, and has infinite-dimensional kernel. The adjoint
fixed space is exactly `C e_0`. Identifying coefficients with power
series gives the stated result on the full Hardy space `H^2(D)`.
