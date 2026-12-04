---
name: theory/models_computation/ordered_phase_cover/L11014_native_prefix_language_bounds
desc: "Ordinary prefix separation and correlated rank languages exclude every nonconvergent band cell beyond 2^37."
tags: []
sources: []
id: L11014
statement: |
  For distinct odd integer trajectories of an odd native affine map, equality
  of the first n valuation letters of total V forces their input difference
  to be a nonzero multiple of 2^(V+1). In a primitive nonterminal positive ordinary
  3x+1 cycle, let h,M be its minimum and maximum, r its period under
  the odd-only map, and A the sum of its native valuation letters.
  If M<=3h+1, write alpha=log_2(3), t=A-r and delta=A-r alpha. Then h<(4t+5r)/(27 delta ln 2), A=ceil(r alpha),
  and whenever 2^floor(nA/r)>2h one has
  r<=(2n+3)2^ceil((n+1)t/r). Every such source with r>=2^37 has
  A/r an upper continued-fraction convergent of alpha.
status: proved
tier: 0
depends_on: ["L10996"]
created: 2026-10-29T08:05:00Z
updated: 2026-10-29T08:14:32Z
---

# theory/models_computation/ordered_phase_cover/L11014_native_prefix_language_bounds

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11014_native_prefix_language_bounds/_proof|_proof]]: Complete author argument with original-unit integrality and exact limits.

***

For distinct odd integer trajectories of an odd native affine map, equality
of the first n valuation letters of total V forces their input difference
to be a nonzero multiple of 2^(V+1). In a primitive nonterminal positive ordinary
3x+1 cycle, let h,M be its minimum and maximum, r its period under
the odd-only map, and A the sum of its native valuation letters.
If M<=3h+1, write alpha=log_2(3), t=A-r and delta=A-r alpha. Then h<(4t+5r)/(27 delta ln 2), A=ceil(r alpha),
and whenever 2^floor(nA/r)>2h one has
r<=(2n+3)2^ceil((n+1)t/r). Every such source with r>=2^37 has
A/r an upper continued-fraction convergent of alpha.

**Standing:** proved, tier 0 (author-recorded). The proof and any finite
computational reduction have not had independent examination or a kernel check.

**Significance:** Ordinary prefix separation and correlated rank languages exclude every nonconvergent band cell beyond 2^37.

**Dependency roles.** [[theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_index|L10996]] supplies the one common lift set and complete fixed-shift band word. Integer spacing and the positive offset supply the additional arithmetic restrictions.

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
