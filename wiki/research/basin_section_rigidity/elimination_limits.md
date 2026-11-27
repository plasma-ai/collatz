---
name: research/basin_section_rigidity/elimination_limits
desc: A finite Boolean coefficient-graph lemma and a concrete countermodel delimit what literal section elimination proves.
tags: []
sources: []
created: 2026-10-26T06:45:18Z
updated: 2026-10-26T06:45:18Z
---

# research/basin_section_rigidity/elimination_limits

***

## Finite Boolean elimination lemma

Consider finitely many variables $x_v$ with equality constraints
$x_u=x_v$ along edges of a graph and anchors $x_v=0$. A Boolean solution
labels each unanchored connected component independently by 0 or 1 and
each anchored component by 0. Thus a linear expression
$\sum_v\alpha_vx_v$ vanishes for every Boolean solution if and only if
the sum of its coefficients on each unanchored component is zero.

Necessity follows by labeling exactly that component 1; sufficiency follows
by summing component by component. The same criterion holds for arbitrary
rational-valued solutions. Therefore Booleanity adds no universal linear
consequence to this fixed finite equality graph.

This elementary author argument does not prohibit nonlinear rank bounds,
induction over a family of graphs, global integer information, or a proof
using infinitely many constraints. It identifies the precise limitation
of one proposed finite elimination step in the
[[research/basin_section_rigidity/_index|section-rigidity sketch]].

## A finite countermodel

On indices $1,\ldots,64$, retain every edge $x\leftrightarrow T(x)$
whose two endpoints are in that range, and anchor 1 at zero. The component

$$\{15,23,30,35,46,53,60\}$$

is unanchored. Its indicator satisfies every retained equality and has
value zero at 1, but its values at 22 and 23 differ. Thus these finite
constraints do not imply $b(3n+1)=b(3n+2)$ at $n=7$. The
[[research/basin_section_rigidity/evidence/_index|finite evidence]] checks
all retained edges. This is not a global invariant or a counterexample
to Collatz convergence.

## Formal coalescence has a narrower scope

On a fixed binary cylinder, equal affine endpoints from starts $3m+1$
and $3m+2$, after respectively $i,j$ shortcut steps with $u,v$ odd steps,
must have equal slopes $3^{u+1}/2^i=3^{v+1}/2^j$. Unique factorization
forces $i=j$ and $u=v$. The identity $T_-(-x)=-T_+(x)$, together with
$m\mapsto-1-m$, reflects these literal coalescence cylinders between signs.

This proves symmetry of those formal certificates. It does not prove
that every semantic identity of invariant functions on positive integers
has a certificate in this calculus. Integer-dependent witnesses and the
bottom orbit remain available outside a fixed normalization word. A
completeness assertion of that broader kind is unproved here.
