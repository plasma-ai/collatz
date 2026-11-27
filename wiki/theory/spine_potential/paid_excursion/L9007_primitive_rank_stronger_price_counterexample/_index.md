---
name: theory/spine_potential/paid_excursion/L9007_primitive_rank_stronger_price_counterexample
desc: "An exact sixteen-edge positive chain refutes two stronger constant-one rank prices."
tags: []
sources: []
id: L9007
statement: |
  With D as in L9003, D(2308)>=16, 16>2 log(2309), and
  (13/8)^16>2309 while (8/5)^16<2309. Thus neither
  D(z)<=2 log(z+1) nor (13/8)^D(z)<=z+1 holds for all positive z.
status: proved
tier: 0
depends_on: [L9003]
created: 2026-10-28T07:13:00Z
updated: 2026-10-28T07:43:22Z
---

# theory/spine_potential/paid_excursion/L9007_primitive_rank_stronger_price_counterexample

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9007_primitive_rank_stronger_price_counterexample/_proof|_proof]]: Proof of L9007.

***

**Dependency role.** [[theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank/_index|L9003 supplies the rank definition]].
The finite graph additionally computes D(2308)=16, but only the
displayed lower bound is needed for this counterexample. The open
[[theory/spine_potential/paid_excursion/L9005_primitive_rank_height_price/_index|8/5 price with a uniform constant]] is not refuted.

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
