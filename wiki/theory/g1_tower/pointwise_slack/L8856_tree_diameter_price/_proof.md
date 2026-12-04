---
name: theory/g1_tower/pointwise_slack/L8856_tree_diameter_price/_proof
desc: |
  Complete author argument for L8856.
tags: []
sources: []
created: 2026-10-28T11:39:39Z
updated: 2026-10-28T11:39:39Z
---

# theory/g1_tower/pointwise_slack/L8856_tree_diameter_price/_proof

***

If r<R the right side is zero and the conclusion is immediate.
Otherwise delete unselected leaves and suppress unary vertices. Each remaining
proper internal vertex comes from a distinct proper vertex of the
original tree, with no larger diameter. Its arity remains at most R.
It therefore suffices to prove the bound for exactly the selected leaves.

For t in ((j-1)k,jk], partition this tree into its maximal subtrees
of diameter less than t. A subtree with m selected points has
diameter at least (m-1)k, so each part contains at most j points.
There are at least q>=r/j parts. Contracting them gives a tree with
q leaves and at most R children per vertex. If it has v internal
vertices, then q-1=sum_internal(r_v-1)<=(R-1)v.
Excluding its root leaves at least (q-R)/(R-1) proper vertices.
Each is a vertex of the original restricted tree with diameter at
least t. The lower bound may be fractional or negative; it remains valid.

The sum of nonnegative diameters is the integral, over t>0, of the
number of proper vertices with diameter at least t. Integrating just
over the first l=floor(r/R) intervals of length k gives

```text
sum_proper d_v >= sum_(j=1)^l k(r/j-R)/(R-1)
              = k(r H_l-Rl)/(R-1).
```

When l=0 this says only nonnegativity. Finite exact checks enumerate
all binary subset partitions through ten selected leaves and test
arbitrary higher-arity trees; the integration proof establishes the
unbounded-length statement.
