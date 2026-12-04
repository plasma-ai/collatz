---
name: theory/models_computation/source_elimination/L10018_additional_block_reductions
desc: "Two exact integer block conjugacies, finite lifts and periodic exclusion, with a one-way generalized Z-number implication; positive aperiodic survival remains open."
tags: []
sources: []
id: "L10018"
statement: "Positive infinite native shortcut concatenations of {110,101} are equivalent under h=(x+5)/2 to integer paths 8h_next=9h+epsilon with epsilon in {0,1}, h=-epsilon modulo 8 and h>=3. Positive infinite concatenations of {11110111000,11110110100} are equivalent under h=139(x+17)/128 to 2048h_next=2187h+139epsilon, h=-epsilon modulo 2048, h=0 modulo 139 and h>=139. Every finite branch word has a positive admissible lift; no eventually periodic branch word has a positive survivor. In each case exclusion is equivalent to the least admissible n-block lift tending to infinity. A positive xi with 0<=frac(xi*(p/q)^n)<1/q for all n, for (p,q)=(9,8) or (2187,2048), yields the respective positive divergent native block path after a finite prefix."
status: "proved"
depends_on: []
tier: 0
created: "2026-10-28T20:15:00Z"
updated: 2026-10-28T20:22:49Z
---

# theory/models_computation/source_elimination/L10018_additional_block_reductions

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10018_additional_block_reductions/_proof|_proof]]: Native affine words and integer inverse maps give the two reductions and the elementary one-way Z-number bridge.

***

Positive infinite native shortcut concatenations of {110,101} are equivalent under h=(x+5)/2 to integer paths 8h_next=9h+epsilon with epsilon in {0,1}, h=-epsilon modulo 8 and h>=3. Positive infinite concatenations of {11110111000,11110110100} are equivalent under h=139(x+17)/128 to 2048h_next=2187h+139epsilon, h=-epsilon modulo 2048, h=0 modulo 139 and h>=139. Every finite branch word has a positive admissible lift; no eventually periodic branch word has a positive survivor. In each case exclusion is equivalent to the least admissible n-block lift tending to infinity. A positive xi with 0<=frac(xi*(p/q)^n)<1/q for all n, for (p,q)=(9,8) or (2187,2048), yields the respective positive divergent native block path after a finite prefix.

The [proof](_proof.md) is author-recorded, tier 0. It has not received independent adversarial verification or formal verification.

The Z-number implication is one-way; no converse or reduction to the
classical 3/2 problem is asserted. Its consequence is that Collatz would
imply emptiness of these two specific generalized Z-number sets. Their
separate literature status is not established here. No embedding of
arbitrary block starts into the L5511 family is supplied.

**Research role.** [[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/_index|The fixed-original payment analysis]] states the remaining pointwise obligations and the controls. [[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/evidence/_index|The common evidence]] checks the finite clauses; it is not an independent examination of an infinite theorem.

## Roadmap

The stated auxiliary conclusion is closed at author standing. Its pointwise use in a complete Collatz proof remains open.
