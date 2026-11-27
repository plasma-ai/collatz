---
name: theory/g0_cycles/L2838_canonical_unit_defect_wedge/_refutation
desc: "A negative endpoint-sum defect can coexist with reversal even for canonical ordinary unit half paths."
tags: []
sources: []
created: 2026-10-27T13:00:00Z
updated: 2026-10-27T13:00:00Z
---

# theory/g0_cycles/L2838_canonical_unit_defect_wedge/_refutation

[[theory/g0_cycles/L2838_canonical_unit_defect_wedge/_index|..]]

***

Take $t=29,a=46,h=2$ and the following unit words:

$$
e=(1,2,2,3,1,1,2,1,1,2,1,1,2,2,1,2,1,2,4,3,1,1,1,2,1,1,1,1,4),
$$

$$
f=(4,3,2,1,1,1,1,2,2,1,2,1,1,1,2,1,1,1,2,3,1,1,2,1,2,1,1,1,1,1).
$$

Their canonical starts are $(2347,581)$ and their endpoints are
$(577,2429)$. The exact evidence checks each forward valuation and
each inverse residue, all 58 distinct initial values above one,
primitive word period and nonconstant height. The normalized data are

$$
S_0=4671,\quad S_t=4737,\quad\varepsilon=-66,
\quad U_0=23,\quad U_t=-121.
$$

These satisfy every displayed hypothesis and give a negative product.
Both unit prefix recursions automatically have no additions.

Here $D=1738366812781$ and $F=12764248498225875$, with $D\nmid F$.
The identity $F=DS_0-2^a\varepsilon$ checks this failure exactly.
Lifting the canonical starts by nonnegative integers $k,l$ changes
the defect to $-66+2D(4k+l)$, which never vanishes. Therefore this
witness cannot refute the proposed assertion restricted to exact sum
closure. An inductive cone must keep the congruence $2D\mid\varepsilon$;
a real sign neighborhood cannot replace it.
