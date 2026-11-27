---
name: theory/g1_tower/L12391_formal_h1_irrational_source
desc: One fixed formal H1 source is irrational and has unbounded margins in every rank-two image lattice.
tags: []
sources: []
id: L12391
statement: |
  For the formal parity word formed by concatenating
  O^(i+8) E^floor(7(i+9)/5), i>=1, let F be its complete odd-index
  source and C2=-F(2/3) in Z_2. This word satisfies formal H1 and C2
  is irrational. For every rank-two sublattice I of Z^2,
  the primitive margins v2(a C2+b)-v2(gcd(a,b))
  -bit_length((|a|+|b|)/gcd(a,b)), for nonzero (a,b) in I,
  are unbounded. Thus a fixed rank-two through-run contact image has
  no unrestricted margin bound by its finite truncation price plus a constant.
  No coefficient-height bound or positive-integer H1 source is asserted.
status: proved
tier: 0
depends_on: [L12389, L12386]
created: 2026-10-29T21:26:42Z
updated: 2026-10-29T21:26:42Z
---

# theory/g1_tower/L12391_formal_h1_irrational_source

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12391_formal_h1_irrational_source/_proof|_proof]]: One fixed formal H1 source is irrational and has unbounded margins in every rank-two image lattice.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes the stated algebraic scope. It does not prove L527 or an all-H1 price estimate.

**Dependency roles.** [[theory/g1_tower/L12389_formal_h1_block_controls/_index|L12389 supplies the complete formal-H1 future-score verification]] for this exact word. [[theory/g1_tower/L12386_unrestricted_actual_price/_index|L12386 supplies the rank-two image and irrational-source margin classification]]; the proof also gives the finite pigeonhole argument used here.

**How to verify.** Read the proof and run [[research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/_index|the complete evidence entry point]], which rebuilds full integral contacts and the stated exact finite tests.

**Research role.** [[research/spine_potential/g1_tower_kill_l527/direct_confluence/gap_class_pricing|The gap and full-class argument]] uses this result while keeping cofinal acquisition and the quantitative H1 estimate open.

## Roadmap

The statement is established at author scope. The source-conditioned estimate needed by L527 remains separate and open.
