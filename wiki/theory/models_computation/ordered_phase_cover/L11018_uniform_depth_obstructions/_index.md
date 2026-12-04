---
name: theory/models_computation/ordered_phase_cover/L11018_uniform_depth_obstructions
desc: "Unbounded confined ordinary prefixes and surviving common end choices refute two fixed-depth shortcuts, while leaving full cyclic completion open."
tags: []
sources: []
id: L11018
statement: |
  For every N there is one positive odd integer whose first N ordinary
  3x+1 odd steps all lie strictly above its initial value h and at most
  3h+1. Separately, for every fixed d, all 2^d assignments in a depth-d
  end-choice interval-congruence cover of L11017 survive with at least
  two candidate odd integers in every sufficiently large good band cell
  0<A-r log_2(3)<1/r. The latter statement concerns the interval and
  congruence tests before full digit completion. Neither assertion
  produces a completed nonterminal positive cycle.
status: proved
tier: 0
depends_on: ["L10996", "L11017"]
created: 2026-10-29T08:05:00Z
updated: 2026-10-29T08:14:32Z
---

# theory/models_computation/ordered_phase_cover/L11018_uniform_depth_obstructions

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11018_uniform_depth_obstructions/_proof|_proof]]: Complete author argument with original-unit integrality and exact limits.

***

For every N there is one positive odd integer whose first N ordinary
3x+1 odd steps all lie strictly above its initial value h and at most
3h+1. Separately, for every fixed d, all 2^d assignments in a depth-d
end-choice interval-congruence cover of L11017 survive with at least
two candidate odd integers in every sufficiently large good band cell
0<A-r log_2(3)<1/r. The latter statement concerns the interval and
congruence tests before full digit completion. Neither assertion
produces a completed nonterminal positive cycle.

**Standing:** proved, tier 0 (author-recorded). The proof and any finite
computational reduction have not had independent examination or a kernel check.

**Significance:** Unbounded confined ordinary prefixes and surviving common end choices refute two fixed-depth shortcuts, while leaving full cyclic completion open.

**Dependency roles.** [[theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_index|L10996]] supplies arbitrarily large good cells and the complete common choices; [[theory/models_computation/ordered_phase_cover/L11017_common_level_covers/_index|L11017]] defines the end-choice cover whose fixed-depth tests are obstructed.

The [complete argument](_proof.md) states the exact scope, failures and controls.
The [[research/models_computation/ordered_phase_cover/evidence/_index|shared evidence]] regenerates the declared
finite inputs and checks their full native equations. Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/main.py
```

## Roadmap

This is a restricted result in the
[[research/models_computation/ordered_phase_cover/sketch|complete cycle-exclusion sketch]]. The uniform
unbounded-period consumer, arbitrary heights, noncoprime and nonidentity-order
sources, and a strict ordinary unit-cycle descent remain open. No solution of
L526 or of a divergence statement is asserted.
