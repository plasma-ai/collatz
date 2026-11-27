---
name: theory/spine_potential/paid_excursion/L8993_reinjected_finite_orbit_census
desc: "Reinjecting compressed endpoints improves the finite distinct-orbit census to exponent 24/25."
tags: []
sources: []
id: L8993
statement: |
  Assume L6000's finite distinct-orbit census. For every pairwise distinct
  finite positive shortcut segment x_0,...,x_L, every integer k>=0 and
  every real X>=1,
  #{i<=L:x_i<=2^k}<=18*2^(24k/25) and
  #{i<=L:x_i<=X}<=36*X^(24/25).
status: proved
tier: 0
depends_on: [L6000]
created: 2026-10-28T02:25:59Z
updated: 2026-10-28T02:25:59Z
---

# theory/spine_potential/paid_excursion/L8993_reinjected_finite_orbit_census

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L8993_reinjected_finite_orbit_census/_proof|_proof]]: Proof of L8993.

***

**Dependency role.** [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies the initial census at compressed endpoints]].
This is an author deduction from that author-recorded premise, not a novelty
claim for reciprocal-summability methods. The
[[research/spine_potential/paid_excursion/consumer|maximum consumer]] obtains a larger hypothetical-survivor
lower coefficient from it. It provides no upper bound.


## Verification

Author-recorded proof; no independent verification tier is asserted. Read [the complete argument](_proof.md). Finite witnesses are replayed by [[research/spine_potential/paid_excursion/evidence/_index|the shared exact evidence]], whose scope is finite. From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/evidence/main.py`.

## Roadmap

The stated proposition has no open proof obligation at author standing. [[research/spine_potential/paid_excursion/_index|The whole-target sketch]] keeps the missing original-source upper charge separate from these results.
