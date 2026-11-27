---
name: theory/g1_tower/coherent_carry/L12617_late_pd_completion
desc: Every finite increasing three-run pattern can occur at genuine pd heads after the original source bitlength on a convergent integer orbit.
tags: []
sources: []
id: L12617
statement: |
  For every integer d>=1 there exist a positive odd integer M,
  B=bitlength(M), and n>=B+1 such that its shortcut-3x+1 orbit has
  the complete word 1^d 0 1^(d+1) 0 1^(d+2) 0 starting at n.
  The three run heads n, n+d+1 and n+2d+3 are consecutive pd run heads
  for the full future, with ties included, and the orbit subsequently
  reaches 1. The original M and B are unchanged along each construction;
  they are allowed to vary with d.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T21:24:49Z
updated: 2026-10-29T21:40:10Z
---

# theory/g1_tower/coherent_carry/L12617_late_pd_completion

[[theory/g1_tower/coherent_carry/_index|..]]

[[theory/g1_tower/coherent_carry/L12617_late_pd_completion/_proof|_proof]]: Every finite increasing three-run pattern can occur at genuine pd heads after the original source bitlength on a convergent integer orbit.

***

**Standing.** Author-recorded proof, tier 0. No independent review is recorded.

This makes the [[research/spine_potential/g1_tower_kill_l527/coherent_carry/periodic_defects|changing-defect countercells]] actual late pd cells. It does not construct an infinite rising-depth orbit or bound the original height uniformly across patterns.

The [proof](_proof.md) supplies the mathematical warrant.
The [[research/spine_potential/g1_tower_kill_l527/coherent_carry/evidence/_index|shared evidence entry point]] reconstructs the finite fixtures; it does not establish an infinite conclusion from samples.

## Roadmap

The stated result is complete. The [[theory/g1_tower/coherent_carry/L12613_original_height_odd_bill/_index|cumulative original-height bill]] remains open.
