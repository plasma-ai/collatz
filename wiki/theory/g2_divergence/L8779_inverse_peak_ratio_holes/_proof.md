---
name: theory/g2_divergence/L8779_inverse_peak_ratio_holes/_proof
title: "Every fixed inverse excursion ratio misses integer cylinders: argument"
desc: "Author-recorded argument with literal integer scope, dependency roles and controls."
tags: []
sources: []
created: 2026-10-28T04:07:56Z
updated: 2026-10-28T04:07:56Z
---

# Every fixed inverse excursion ratio misses integer cylinders: argument

***

Use [[theory/g2_divergence/L8774_lossless_odd_spine_graph/_index|L8774's inverse ports and bounded-core depth cap]].
Run inverse paths from the actual positive vertex $(1,D)$. If a path
has leading coefficient $\rho$ and actual core $W$ there, its affine
operation is

$$\rho U-c=\rho(U-1)+W,\qquad 1\leq W\leq\rho.$$

The inequalities use the subtractive constant and positivity. Consider
paths whose every prefix coefficient is at most $L=2\lambda$. Their
actual cores at one are at most $L$, and the depth cap makes the projected
graph finite. Every directed cycle in this finite graph expands its
leading coefficient: its affine map $x\mapsto rx-c$, $c>0$, fixes a
positive core, so $(r-1)x=c>0$ and $r>1$.

There are finitely many simple cycles and simple paths. Deleting cycles
from a walk decomposes its multiplier into the product of a simple-path
multiplier and simple-cycle multipliers. The latter all exceed one by
a fixed positive amount; the former have a positive lower bound.
Consequently walks with coefficient at most $L$ have a bounded number
of cycle factors and bounded length. The entire prefix tree just specified
is finite, even when its projection has cycles.

Choose $K$ large enough to fix all valuations on this finite tree and its
one-edge boundary for $U=1\pmod{3^K}$. This is possible because each is a
finite exact valuation at a nonzero ordinary integer. For every odd
integer $U>1$ in this cylinder, each interior core is

$$\rho(U-1)+W\geq U.$$

At a first outgoing boundary edge $\rho>2\lambda$, while its core-one
value is still at least one. Its actual core is therefore greater than
$2\lambda(U-1)+1>\lambda U$, since $U\geq2$. A confined inverse path
can neither pay inside the tree nor leave it. This proves the assertion.

The cylinder can also satisfy $U=3(-1)^D\pmod4$ by CRT, the first-gap-one
condition relevant to the half-source comparison. That does not supply
the full grand-orbit floor or H2. The argument excludes no later mixed
join or source-dependent excursion.

**Controls.** In the native signed center, $(8U+1)/9$ fixes $U=1$ and
has coefficient $8/9$. Thus both $W\leq\rho$ and expanding cycles fail.
An analogous inverse obstruction holds for admissible positive-five
centered spines. An obstruction to a universal inverse supplier does not
exclude any control orbit.
