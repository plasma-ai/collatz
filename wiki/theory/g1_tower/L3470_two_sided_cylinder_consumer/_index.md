---
name: theory/g1_tower/L3470_two_sided_cylinder_consumer
desc: Two-sided marked cylinders force reciprocal summability if their moduli stay near actual heights; uniform finite endpoint charging is false.
tags: []
sources: []
id: L3470
statement: |
  Suppose every sufficiently late value x of one divergent positive
  shortcut-T orbit has an actual past/future context of total length ell
  with at least 2ell/5 marked odd letters. Assume that for each length
  and split the possible mark masks number at most C ell^k C_600(ell),
  with fixed C,k>=0, where C_600 is the prefix count of L3468. If the
  cylinder modulus N=3^S_p 2^ell_f satisfies x+1<=N<=C'(x+1)^(1+epsilon)
  for fixed C' and 0<=epsilon<log_3(16/15), then sum_t 1/T^t(n)<infinity.
  H1 is not asserted to supply these contexts. Separately, no uniform
  constant bounds the reciprocal mass of every finite shallow gap by
  the sum of reciprocals at its two designated deep anchors, even for
  positive integer realizers of words with arbitrarily large positive
  positional pd clearance and formal H1 extensions.
status: proved
tier: 0
depends_on: [L3468]
created: 2026-10-27T20:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3470_two_sided_cylinder_consumer

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3470_two_sided_cylinder_consumer/_proof|_proof]]: Exact contraction of two-sided marked contexts, its conditional height-shell consumer, and shallow valleys defeating constant endpoint charge.

[[theory/g1_tower/L3470_two_sided_cylinder_consumer/evidence/_index|evidence/]]: Exact weighted allocations, actual finite CRT windows and finite integer shallow valleys with increasing endpoint-charge ratios.

***

**Standing.** Author-recorded conditional theorem and finite-family
counterexample, tier 0. [_proof.md](_proof.md) proves the weighted
context bound and keeps the missing height-window supplier explicit.
`evidence/main.py` checks 87,462 exact allocations, actual finite CRT
contexts, and the unbounded endpoint-charge family.

[[theory/g1_tower/L3468_parity_cylinder_reciprocal_bound/_index|L3468 supplies the mask count and both residue identities]].
[[theory/g1_tower/L3469_pd_reciprocal_mass/_index|L3469 motivates transferring pd mass to shallow interiors]];
it is not a premise of the conditional counting theorem.

Even a proof of the supplier under H1 would exclude only the divergent
real-source branch. A primitive guarded supplier or another argument
would still be needed for the convergent real-source branch of L527.
No strictly weaker keystone standing is claimed.

## Roadmap

The stated conditional two-sided cylinder consumer and uniform-endpoint-charging counterexample are closed at author standing (tier 0; no independent review or Lean formalization). Supplying the height-window premise under H1 for the divergent real-source branch, and separately settling the convergent real-source branch of [[theory/spine_potential/L527_g1_tower_kill/_index|L527]], remain open.
