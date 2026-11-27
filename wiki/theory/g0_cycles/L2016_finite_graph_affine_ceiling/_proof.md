---
name: theory/g0_cycles/L2016_finite_graph_affine_ceiling/_proof
desc: "Cycle gains give a strict weighted contraction; scaling its weights absorbs the affine constants."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2016_finite_graph_affine_ceiling/_proof

***

Unrolling the inequalities around a directed cycle gives
$P_v\ge\mu P_v+\beta$ with $\beta>0$. Nonnegativity of $P_v$
therefore forces $\mu<1$.

Conversely assume every cycle contracts. Choose $q\in(0,1)$ strictly
above the geometric mean gain of each simple directed cycle; there are
only finitely many. If there are none, choose any $q\in(0,1)$.
For each vertex $v$, let $\eta_v$ be the maximum product of
$\mu_e/q$ along a directed path ending at $v$, including the empty
path with value one. Deleting any repeated-vertex segment increases
this product, since every cycle in the rescaled graph has gain below
one. Thus the maximum is attained by a simple path and is finite.

Appending an edge $e:u\to v$ gives
$\mu_e\eta_u\le q\eta_v$. Choose $T>0$ so large that
$T(1-q)\eta_v>b_e$ for every edge into $v$. Then

$$T\eta_v>\mu_eT\eta_u+b_e.$$

So $P_v=T\eta_v$ is a strictly positive feasible vector. The inequalities
are strict and finite in number; approximating its entries by positive
rationals preserves them. In particular rational edge data admit a
rational certificate.

For a positive periodic lift, unroll the certificate around its closed
walk. If that walk has gain $\mu$ and constant $\beta$, its starting
value is $z=\beta/(1-\mu)$, and the same unrolling gives
$P_v\ge\beta/(1-\mu)$. Start at every phase to obtain the full bound.
Every closed walk decomposes into cycles, so the cycle hypothesis
indeed forces $\mu<1$.

This theorem uses only positive affine maps. It also holds for multiplier
five with positive forcing and therefore cannot by itself exclude such
cycles. For negative forcing the constants need not be positive, and
the stated necessity argument does not apply.
