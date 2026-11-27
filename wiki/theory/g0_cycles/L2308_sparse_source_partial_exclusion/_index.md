---
name: theory/g0_cycles/L2308_sparse_source_partial_exclusion
desc: "One exact proper rational source defeats all ordinary pairs, specified bounded support classes and complete pencils at 87 anchors."
tags: []
sources: []
id: "L2308"
statement: "For the literal rational cycle defined by evidence/assets/source190537.json in the sparse_sources research owner, all ordinary pairs, all original canonical triangles and bounded pair-plus-triangle values supported below height 60, the two-low/one-high triangle and bounded-correction class, the one-low/two-high canonical triangle class, and the complete phase pencils at the 87 specified anchors satisfy the precise nonstrictness and distinct-gap bounds in clauses 1-5 of this card. Low means floor(log2 x)<60 and high means floor(log2 x)>=400. No full-source bounded or norm-gap supplier is refuted."
status: "proved"
tier: 0
depends_on: ["L2309"]
created: 2026-10-27T11:09:00Z
updated: 2026-10-27T11:13:11Z
---

# theory/g0_cycles/L2308_sparse_source_partial_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2308_sparse_source_partial_exclusion/_proof|_proof]]: Exact source reconstruction, valuation bounds and literal determinant sieves certify only the declared finite classes.

***

Let $w$ be the exact word in
`wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/sparse_sources/evidence/assets/source190537.json`.
Its length is $K=190537$, exponent sum $E=301994$. Define
$S$ by starting $S=0,e=0$ and replacing $S\leftarrow3S+2^e$,
$e\leftarrow e+a$ at each exponent $a$. Put
$d=2^E-3^K$ and $x_0=S/d$, and follow the literal rows
$x_{i+1}=(3x_i+1)/2^{a_i}$. These form one primitive positive proper
rational cycle, with $\gcd(S,d)=1$ and minimum above one.

For $h_i=\lfloor\log_2 x_i\rfloor$, put $H=\max h_i$,
$l_i=2^{H-h_i}$, $u_i=l_ix_i$. An original canonical triangle has
primitive coefficients $(l_j-l_k,l_k-l_i,l_i-l_j)$ in increasing $u$
order, with fallback $(1,-2,1)$ when all weights agree. A bounded sum
means the actual primitive vector $pP+qT$, where $P=e_s-e_t$ has
$l_s=l_t$, the pair and triangle share a label, and
$0<|p|,|q|\le3$, $\gcd(p,q)=1$. Zero values are not norm certificates.
Let low mean $h<60$ and high mean $h\ge400$.

The following finite clauses hold for this source:

1. All 18,152,078,916 ordinary pairs have norm at least one.
2. Every nonzero bounded sum whose active pair and triangle labels are low
   is nonstrict. All 171,700 low canonical triangles are nonzero and
   nonstrict, and their distinct norms differ by at least two.
3. Every triangle with two low labels of different heights and one high
   label has norm greater than $2^{147}$. Adding any bounded same-height
   low pair at either low anchor gives, after actual primitive division,
   norm greater than $2^{146}$.
4. Every triangle with one low label and two high labels of different
   heights has norm greater than $2^{198}$. Equal-height high endpoints
   instead reduce to clause 1.
5. At each of the 72 exponent-one anchors whose two states are low, and
   at the 15 additional anchors
   $1000,10000,50000,100000,150000,68177,111503,162645,110593,85581,
   54644,32644,32029,155794,42636$, every common-phase $2:1$ pencil,
   with all admissible third labels, has no zero or strict member and no
   pair of distinct nonzero norms less than two apart. Labels are zero-based.

The [[theory/g0_cycles/L2308_sparse_source_partial_exclusion/_proof|proof and replay obligations]]
state exactly how these finite conclusions follow. They do not cover every
bounded support, every canonical norm gap, or every pencil anchor. Neither
original global supplier, nor the pair-or-complete-pencil repair, is refuted.
This is author-recorded computational mathematics, tier 0, not an integer
counterexample to L526.

## Roadmap

The stated claim has no remaining author-proof obligation. The global
selection problems remain open in
[[research/g0_cycles/dyadic_hole_lifting/unit_selection/sparse_sources/remaining_suppliers|the remaining suppliers]].
No independent review or higher verification tier is claimed.
