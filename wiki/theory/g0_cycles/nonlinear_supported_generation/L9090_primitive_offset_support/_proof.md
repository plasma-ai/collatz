---
name: theory/g0_cycles/nonlinear_supported_generation/L9090_primitive_offset_support/_proof
desc: "Proof and exact scope of L9090."
tags: []
sources: []
created: 2026-10-28T05:20:00Z
updated: 2026-10-28T05:20:00Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9090_primitive_offset_support/_proof

***

The word formula gives reduced denominators prime to $2m$.
In $mx+1=2^a y$, a denominator prime other than 2 or $m$ keeps its
full negative valuation. Hence every phase of a rational cycle has
the same reduced denominator. In particular each $z_i=dx_i$ is
coprime to $d$.

Write $y_j=u_j/d'$ in lowest terms. Clearing at $d$ gives
$t_j=(d/d')u_j$. If $d'<d$, choose any prime $p\mid d/d'$.
It divides every $t_j$, while it divides no $z_i$ and is neither 2
nor $m$. This contradicts the asserted support containment.

The cleared source is an ordinary offset-$d$ cycle, not an ordinary
unit-offset source unless $d=1$. Equality $d'=d$ removes only this
obstruction: the target numerators can still contain new primes.
