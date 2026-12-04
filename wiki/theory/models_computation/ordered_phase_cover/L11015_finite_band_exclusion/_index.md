---
name: theory/models_computation/ordered_phase_cover/L11015_finite_band_exclusion
desc: "Certified period languages and exact common-integer cylinders exclude the band through q_35227 without an irrationality-measure premise."
tags: []
sources: []
id: L11015
statement: |
  Let q_n be the denominator of the nth regular continued-fraction
  convergent of log_2(3), indexed with a_0=1 and q_-2=1,q_-1=0.
  There is no primitive nonterminal positive ordinary 3x+1 cycle with
  minimum h, maximum M<=3h+1, and odd-only-map period r<=q_35227.
  This is a finite, band-restricted exclusion; the unbounded-period
  band case and arbitrary heights are not concluded.
status: proved
tier: 0
depends_on: ["L11014"]
created: 2026-10-29T08:05:00Z
updated: 2026-10-29T08:14:32Z
---

# theory/models_computation/ordered_phase_cover/L11015_finite_band_exclusion

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11015_finite_band_exclusion/_proof|_proof]]: Complete author argument with original-unit integrality and exact limits.

***

Let q_n be the denominator of the nth regular continued-fraction
convergent of log_2(3), indexed with a_0=1 and q_-2=1,q_-1=0.
There is no primitive nonterminal positive ordinary 3x+1 cycle with
minimum h, maximum M<=3h+1, and odd-only-map period r<=q_35227.
This is a finite, band-restricted exclusion; the unbounded-period
band case and arbitrary heights are not concluded.

**Standing:** proved, tier 0 (author-recorded). The proof and any finite
computational reduction have not had independent examination or a kernel check.

**Significance:** Certified period languages and exact common-integer cylinders exclude the band through q_35227 without an irrationality-measure premise.

**Dependency roles.** [[theory/models_computation/ordered_phase_cover/L11014_native_prefix_language_bounds/_index|L11014]] supplies the separating language bound, the height interval, and exclusion of nonconvergent periods above 2^37. The proof discharges every remaining finite cell by exact computation.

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
