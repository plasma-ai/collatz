---
name: theory/models_computation/L5672_height_graph_rank_obstructions
desc: "Unbounded ternary-height excursions and rigidity of continuous scale-normalized scalar ranks."
tags: []
sources: []
id: L5672
statement: |
  For every integer N>=1 there are an integer t>=0, H=2*3^t and an odd integer b,
  1<b<H and 3 not dividing b, whose next N+1 odd Collatz iterates
  all lie in [H,3H) and are greater than b. Thus no fixed horizon
  independent of height completes every height-band excursion.
  If a continuous f:(0,3)->R satisfies f(C(n)/H)<=f(n/H) for every
  H=2*3^t with integer t>=0 and every odd n>1 coprime to three with n,C(n)<3H, then f
  is constant, where C(n)=(3n+1)/2^v2(3n+1). More generally, every
  coefficient of a finite expansion sum_(j=0)^r H^(-j) f_j(n/H)
  with continuous f_j and the same weak per-edge inequalities is constant.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:49:43Z
---

# theory/models_computation/L5672_height_graph_rank_obstructions

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5672_height_graph_rank_obstructions/_proof|_proof]]: Unbounded ternary-height excursions and rigidity of continuous scale-normalized scalar ranks.

[[theory/models_computation/L5672_height_graph_rank_obstructions/evidence/_index|evidence/]]: Exact reproducible checks for L5672.

***

The [proof](_proof.md) establishes the stated result. The
[exact checks](evidence/_index.md) have the finite scope described there.

**Standing.** Author-recorded proof and exact author checks, tier 0. No
independent examination or Lean proof is claimed. The checks do not prove
noncollision for arbitrary positive-conductor words.

## Roadmap

The stated result is established at author standing. Its role and remaining
limitations are explained in the
[[research/models_computation/constructive_cycle_residuals/whole_word_reachability|whole-word cycle-exclusion sketch, whose noncollision link remains open]].
