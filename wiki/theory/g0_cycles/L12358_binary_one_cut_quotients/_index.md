---
name: theory/g0_cycles/L12358_binary_one_cut_quotients
desc: "Complete binary runs pay canonical one-cut quotients with a positive-unit residue floor."
tags: []
sources: []
id: L12358
statement: |
  Let a complete positive odd binary 3x+c source, c>0 odd, contain an
  exponent one. At cuts before ones write t_j for the number of following
  twos, q_j=(X_j-c)/2 and u_j=q_j/3^t_(j-1). Then all X_i>c and all
  u_j are positive odd integers, with the complete cyclic recurrence
  2^(2t_j+1)u_(j+1)=3^(t_(j-1)+1)u_j+c and u_j=-c mod3.
  At actual c=1, u_j=5 mod6 and u_j>=5. Thus min(u_j)<5c is a
  sufficient ordinary exclusion. It holds on all206 retained classes but
  fails on the retained306-letter native source. That source has a paid
  quotient seed with a literal22-step near return of excess13, furnishing
  an L12356 certificate conditional on actual unit forcing.
status: proved
tier: 0
depends_on: [L12356]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L12358_binary_one_cut_quotients

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12358_binary_one_cut_quotients/_proof|_proof]]: Complete binary runs pay canonical one-cut quotients with a positive-unit residue floor.

***

**Standing.** Author-recorded, tier 0. The proof and exact finite checks have not received independent examination. L526 and both ordinary selection gaps remain open.

**Role.** [[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/_index|The complete-source sketch]] states the ordinary binary and nonbinary obligations.

**Verification.** [[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/evidence/_index|The shared evidence account]] gives exact inputs, replay commands, coverage and limitations.

## Roadmap

The stated result is complete at author standing. Uniform selection for arbitrary ordinary sources is not claimed.
