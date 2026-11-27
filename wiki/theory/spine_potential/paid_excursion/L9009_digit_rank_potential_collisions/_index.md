---
name: theory/spine_potential/paid_excursion/L9009_digit_rank_potential_collisions
desc: "Native primitive edges preserve specified whole-integer digit feature vectors while gaining too little height for a rank charge."
tags: []
sources: []
id: L9009
statement: |
  Let E_(b,k)(y) contain the base-b digit length, first and last k-1
  digits, and all overlapping pattern counts of lengths 1 through k.
  There are positive literal primitive edges n->z of L9003 with
  (z+1)/(n+1)<8/5 and equal features at n+1 and z+1 for each of
  the three specifications: E_(2,6); the pair E_(2,2),E_(3,3);
  and the pair E_(2,4),E_(3,1). Consequently a potential
  log_(8/5)(x+1)+h(E(x+1)), with arbitrary h, cannot increase by
  at least one on every primitive edge for any of these specifications.
status: proved
tier: 0
depends_on: [L9003]
created: 2026-10-28T07:13:00Z
updated: 2026-10-28T07:43:22Z
---

# theory/spine_potential/paid_excursion/L9009_digit_rank_potential_collisions

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9009_digit_rank_potential_collisions/_proof|_proof]]: Proof of L9009.

***

**Dependency role.** [[theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank/_index|L9003 supplies the edge guards]].
These digit functions can have an unbounded correction, so their
failure is separate from [[theory/spine_potential/paid_excursion/L9008_finite_valuation_rank_potential_barrier/_index|the finite valuation-bank barrier]].
The feature collisions do not refute the rank-price statement itself.

## Verification

Author-recorded proof, with the dependencies stated below; no independent
verification tier or whole-target conclusion beyond the stated implication
is asserted. Read [the argument](_proof.md). The
[[research/spine_potential/paid_excursion/primitive_rank/evidence/_index|exact evidence]] checks the retained finite
objects, comparisons and native controls, not unproved infinite statements.
From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/primitive_rank/evidence/main.py`.
The optional `--quick` reduces only the rank and cylinder-cover ranges.

## Roadmap

The stated proposition has no open proof obligation at author standing. The [[research/spine_potential/paid_excursion/primitive_rank/_index|rank route]] retains its open integer-height supplier.
