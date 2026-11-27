---
name: theory/g0_cycles/L2925_grouped_block_cycle_exclusion
desc: "A complete conductor divisor and explicit logarithm remainder exclude every grouped power of the expanding and contracting bounded-run blocks."
tags: []
sources: []
id: L2925
statement: |
  For all integers r,t>=1 with
  Delta=2^(11r+8t)-3^(7r+5t)>0, one has Delta>256^t-243^t.
  Consequently, with P=(1,2), U=P^3 (2) and V=P^2 (2),
  no positive ordinary 3x+1 odd cycle has cyclic exponent word
  U^r V^t, or a repetition of such a word.
status: proved
tier: 0
depends_on: [L2921]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T03:18:31Z
---

# theory/g0_cycles/L2925_grouped_block_cycle_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2925_grouped_block_cycle_exclusion/_proof|_proof]]: The integer cut forces a small full divisor, contradicted by an explicit analytic tail and all 2047 monotone finite representatives.

[[theory/g0_cycles/L2925_grouped_block_cycle_exclusion/evidence/_index|evidence/]]: Complete grouped-block finite remainder, exact tail constants, fixed-point divisibility and scope controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) uses a
full ordinary divisor, an explicit infinite tail and a complete
2047-pair finite remainder. No cycle floor or coprimality of r,t is
assumed. The [evidence](evidence/_index.md) recomputes the entire
finite remainder with exact integers.

**Dependency role.**
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921 supplies
the positive logarithm bound]] with n=3r+2t and c=r+t. Only
its logarithm assertion is used, at its author standing.

The [[research/g0_cycles/dyadic_hole_lifting/reset_height/bounded_runs/_index|full
bounded-run attempt]] records why the grouped divisor does not extend
by counts alone to arbitrary interleavings. The rational height
family of L2924 lies inside this excluded ordinary class.

## Roadmap

The grouped class is excluded at author standing. Arbitrary U/V
interleavings, and physical words outside this alphabet, remain
outside the theorem. L526 remains open.
