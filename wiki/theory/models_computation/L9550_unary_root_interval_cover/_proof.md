---
name: theory/models_computation/L9550_unary_root_interval_cover/_proof
desc: "A disjoint guarded interval representation preserves every original root of a prescribed native unary prefix below a fixed dyadic cut."
tags: []
sources: []
created: 2026-10-28T08:50:00Z
updated: 2026-10-28T08:50:00Z
---

# theory/models_computation/L9550_unary_root_interval_cover/_proof

An escaping root is odd. The initial cover is the single integer
interval with $x=1+2t$, $0<x<Y$ and $3x+1\ge2Y$. Each state stores

$$x=r+Mt,\qquad v=e+Vt,\qquad l\le t\le h,$$

where $M,V$ are positive integers. It also implicitly specifies the
previous inverse letters. Both expressions concern the same original
root; the current ancestor is never assigned an independent lift.

The possible native predecessors of a positive $v<Y$ are $2v$, when
$2v<Y$, and $(2v-1)/3$, when $v\equiv2\pmod3$. The latter is then
a positive odd integer below $Y$. Thus exactly one predecessor exists
in precisely the following disjoint cases:

* $2v<Y$ and $v\equiv0$ or $1\pmod3$: take $v\mapsto2v$;
* $2v\ge Y$ and $v\equiv2\pmod3$: take $v\mapsto(2v-1)/3$.

Every height restriction is an integer lower or upper bound on $t$.
For a required residue $v\equiv d\pmod3$, if $3\mid V$, either all
or none of the current interval passes according to $e\pmod3$.
Otherwise set $s\equiv(d-e)V^{-1}\pmod3$, $0\le s<3$, and substitute
$t=s+3u$. This updates both expressions to

$$x=(r+Ms)+3Mu,\qquad v=(e+Vs)+3Vu,$$

and updates the bounds to
$\lceil(l-s)/3\rceil\le u\le\lfloor(h-s)/3\rfloor$.
The permitted inverse map then updates $(e,V)$ by $(2e,2V)$ or
$((2e-1)/3,2V/3)$; the latter divisions are integral after the guard.

By induction the cases are exhaustive and disjoint within each previous
cylinder, and roots from different cylinders remain disjoint. This proves
the representation at every finite $n$ and the correctness of an empty
answer. At fixed $Y$ no escaping component has a cycle; every unary
prefix is finite, so eventual emptiness also follows with a crude bound
depending on $Y$. It is not a logarithmic bound.

The retained implementation raises an error if its finite execution cap
is met while states remain. A cap is never reported as emptiness.
Its full tests check all escaping roots at $q=4,\ldots,12$ independently
and compute exact interval covers at the larger listed cuts through
$q=665$ in the shared evidence. The largest such test empties at
prefix length 660 with at most 464 simultaneous cylinders.

## Exact remaining limitation

A unary prefix can end either at a leaf or at a branching vertex. The
cover does not bound the remainder of the ancestry tree. Moreover, a
vertex with two full native predecessors can become unary after image
pruning. At $Y=4096$, the predecessors 911 and 2734 of 1367 have
heights 73 and zero; only the former survives the first pruning.
The full-tree guard here cannot be reused for that pruned tree. An
extension needs certified sibling-height conditions at the same original
root. Neither that extension nor maximal-image pressure is proved.

All restrictions use ordinary integers and their actual source. This
algorithmic certificate alone implies no boundedness theorem and does
not remove native control cycles.
