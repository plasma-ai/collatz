---
name: theory/g1_tower/L10582_proportional_gap_terminal_flat_tail
desc: "A tail confined to the last 3h possible scalar degrees forces both outputs to vanish at subquadratic input degree."
tags: []
sources: []
id: L10582
statement: "For a in {3,5}, eta=+/-1 and any nonnegative integer degree d=d(h)=o(h^2), use the direct proportional-gap sources with p_h=2h floor(18h/5)-h^2. For all sufficiently large h, a rational source tuple satisfying the five formal descent equations and F0=C+u^(p_h+d-3h+1)T with deg T<=3h-1 must have F0=G0=0. In particular its constant C is zero, independently of input height. A globally constant nonzero F0 also requires d>=(127/72)h^2+O(h). General finite-gap outputs are not excluded."
status: proved
tier: 0
depends_on: ["L10563", "L10577"]
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T23:27:46Z
---

# theory/g1_tower/L10582_proportional_gap_terminal_flat_tail

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10582_proportional_gap_terminal_flat_tail/_proof|_proof]]: A tail confined to the last 3h possible scalar degrees forces both outputs to vanish at subquadratic input degree.

***

**Standing.** Author-recorded auxiliary result, tier 0. No independent review, fixed-tape exclusion, or strict-keystone classification is asserted.

**Dependency roles.** [[theory/g1_tower/L10563_proportional_gap_scalar_deformation/_index|L10563 supplies the direct source expansion and formal contact]], and [[theory/g1_tower/L10577_proportional_gap_flat_denominator/_index|L10577 supplies the nonzero triangular support of the scalar theta series]].

[[theory/g1_tower/L10582_proportional_gap_terminal_flat_tail/_proof|The proof]] gives the precise argument, controls and limits.

## How to verify

Read the proof and its named premises. Run the complete finite suite from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --flat-lattice-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence contract]] describes the exact inputs and arithmetic. Finite checks do not certify an asymptotic supplier.

## Roadmap

The stated auxiliary result is complete at author standing. [[research/spine_potential/g1_tower_kill_l527/proportional_gap/integral_selection|The integral-selection sketch]] retains the cofinal nonzero-constant height requirement.
