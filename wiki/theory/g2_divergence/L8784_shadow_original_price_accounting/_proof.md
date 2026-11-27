---
name: theory/g2_divergence/L8784_shadow_original_price_accounting/_proof
title: "Shallow shadow returns retain their original excursion cost: argument"
desc: "Author-recorded argument with literal integer scope, dependency roles and controls."
tags: []
sources: []
created: 2026-10-28T04:07:56Z
updated: 2026-10-28T04:07:56Z
---

# Shallow shadow returns retain their original excursion cost: argument

***

Use [[theory/g2_divergence/L8774_lossless_odd_spine_graph/_index|L8774's full port graph]].
Direct substitution gives, for $0\leq j\leq N-1$,

$$U_j=2^{3(N-j)-2}9^j-1,\qquad T^{3j}n=4U_j-1.$$

These cores are odd and prime to three. The first $N-1$ transitions have
word 110, remain at depth two, and satisfy $U_{j+1}+1=(9/8)(U_j+1)$.
At $j\geq1$ the top inverse port is exactly

$$8U_j-1=9U_{j-1},\qquad v_3(8U_j-1)=2.$$

Thus its local coefficient $8/9$ merely reverses one forward return.
Composing $j$ of them after $j$ returns gives coefficient one and restores
the additive term as well. Arbitrarily many such finite positive local
contractions need not compose to strict original payment.

The two non-top children at spine $j$ have depth zero and cores
$12U_j-1$ and $18U_j-1$. The top child of the original spine is
$(8U-1,0)$, with core one modulo three. Its inverse continuation is
$W\mapsto2W-1$, always depth zero, always increasing, and has no branch
or paid vertex. The displayed shadow vertices are distinct and form a
chain: their top inverse edges go backwards along it, and non-top
children cannot equal a depth-two vertex. A simple path to a cheaper
order must leave through one of these non-top ports, or traverse the
last shadow vertex and its forward exit. Its price in the former case
is at least

$$12U_j-1=12(9/8)^jB-13.$$

No assertion that a finite increasing prefix excludes a later cycle is
needed. For a proposed peak bound $K$, a non-top departure at $j$ requires
$(9/8)^j\leq(K+13)/(12B)$. If $N\geq23$, the last shadow core also
exceeds $12U-1$, because $9^{22}>12\cdot8^{22}$. The result then recovers
the global lower bound in L8777, without asserting its attainment.

**Controls and scope.** The arbitrarily long prefixes are ordinary positive
integer witnesses. The infinite negative cycle $-5,-7,-10$ has the same
profile and bounded complete envelopes, but is not a positive divergent
counterexample. Neither finite prefixes nor local coefficient counts supply
the full H2 forcing inequality. Native signed and quinary port constants
are different; the accounting principle alone excludes no control cycle.
