---
name: theory/models_computation/ordered_phase_cover/L11019_positive_native_label_counts
desc: "Positive native letters remove one of four choices on every disjoint eligible exponent-one edge."
tags: []
sources: []
id: L11019
statement: |
  Let b_0,...,b_(n-1) be a binary mechanical word of slope
  1+t/r with 1/2<t/r<1. At each of its n+1 vertices a level is either
  forced to zero or may be zero or one. Let E count eligible vertices,
  and B count b_i=1 edges whose two endpoints are eligible. The number
  of level paths satisfying b_i+k_i-k_(i+1)>=1 is at most
  2^(E-2B)3^B. The number of distinct native words is no larger.
  Independent labels on repeated ranks only give a relaxation of one
  common cyclic level vector.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T08:05:00Z
updated: 2026-10-29T08:14:32Z
---

# theory/models_computation/ordered_phase_cover/L11019_positive_native_label_counts

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11019_positive_native_label_counts/_proof|_proof]]: Complete author argument with original-unit integrality and exact limits.

***

Let b_0,...,b_(n-1) be a binary mechanical word of slope
1+t/r with 1/2<t/r<1. At each of its n+1 vertices a level is either
forced to zero or may be zero or one. Let E count eligible vertices,
and B count b_i=1 edges whose two endpoints are eligible. The number
of level paths satisfying b_i+k_i-k_(i+1)>=1 is at most
2^(E-2B)3^B. The number of distinct native words is no larger.
Independent labels on repeated ranks only give a relaxation of one
common cyclic level vector.

**Standing:** proved, tier 0 (author-recorded). The proof and any finite
computational reduction have not had independent examination or a kernel check.

**Significance:** Positive native letters remove one of four choices on every disjoint eligible exponent-one edge.

**Dependency roles.** This is a direct counting lemma. Its proposed ordinary-cycle consumer is developed in the linked language argument; no ordinary-source conclusion is a premise.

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
