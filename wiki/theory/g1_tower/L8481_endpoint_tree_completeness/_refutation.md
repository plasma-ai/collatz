---
name: theory/g1_tower/L8481_endpoint_tree_completeness/_refutation
desc: Endpoint-only binary refinement trees do not always minimize the full toll product.
tags: []
sources: []
created: 2026-10-27T23:44:25Z
updated: 2026-10-27T23:44:25Z
---

# theory/g1_tower/L8481_endpoint_tree_completeness/_refutation

***

Fix the ordered exponents
$$
(D_0,D_1,D_2)=(7,4,1),\qquad (K_0,K_1,K_2)=(4,6,10).
$$
For intermediate banks $m,n$, the tolls are
$$
16m-2187,\qquad64n-81m,\qquad1024-3n.
$$
Positivity forces
$$
137\le m\le269,\qquad
\lfloor81m/64\rfloor+1\le n\le341.
$$
Both banks must be prime to $6$; this also ensures the toll coprimalities.

At $m=143,n=181$ these tolls are $101,1,481$, with product $48581$.
The complete finite census in the evidence finds this as the minimum.
The counterexample needs only its feasibility and the larger
endpoint-tree minimum below.

There are two ordered binary tree shapes. For the shape splitting after
the first edge, take only the first and last admissible $m$ in $[137,269]$,
then the first and last admissible $n$ in its conditional interval.
For the other shape, positivity first gives $173\le n\le341$; for each
endpoint $n$, take endpoint $m$ in
$[137,\lfloor(64n-1)/81\rfloor]$. Endpoints are taken separately in
each unit residue class modulo $6$. These intervals are exactly the
positive split segments: the intermediate bank changes by one when the
split parameter changes by one, up to sign.

Enumerating both shapes gives minimum $53635$, attained at
$m=137,n=341$ with tolls $5,10727,1$. Therefore
$$
48581<53635,
$$
so no endpoint-only tree attains the true minimum for this ordered list.

## Controls and scope

The same complete calculation, using units modulo $2q$, includes:

| Domain | Ordered D | Ordered K | Full minimum | Endpoint-tree minimum |
| --- | --- | --- | --- | --- |
| $3x-1$ | $(8,5,2)$ | $(6,8,9)$ | $5446055$ | $7419433$ |
| natural $5x+1$ | $(7,4,1)$ | $(5,6,17)$ | $12062481$ | $40966569$ |

The native failure is not a failure of concavity for a single split.
Changing a split changes the remaining optimization problem.
The assertion here fixes the ordered exponents; it does not claim that
every algorithm allowing exponent repartition misses this root.
The fixed-interior-word minimization of L8482 repairs the precise
pruning error by retaining the whole interior toll word.
