---
name: theory/g1_tower/L10580_proportional_gap_flat_lattice_scale
desc: "Uniform coefficient-row scaling gives mean logarithmic lattice size O(h), without selecting a nonzero scalar constant."
tags: []
sources: []
id: L10580
statement: "For the direct proportional-gap sources with fixed odd multiplier a>=3, h>=6, m=floor(18h/5), D=floor(h/6), and windows -D through D+1, let p=2hm-h^2 and N=2D+2. For integers d>=0 and g>=1, the five formal descent constraints and scalar flat-jet constraints admit individual integer row scalings with entries bounded by B=2^(32h+ceil(13d/10)+10)a^(22h+d). For their full integer kernel L, with n=20N(d+1), constraint rank R and r=n-R>0, log2 det(L)<=R(log2 B+(1/2)log2 n), where R<=5(p+d+1)+g-1. At d=10h,g=h^2 this gives log2 det(L)/r=O_a(h); for every fixed 0<delta<1, all but an O(h^(-delta)) proportion of successive minima are at most 2^(h^(1+delta)). The scalar constant may vanish on all these vectors."
status: proved
tier: 0
depends_on: ["L10563"]
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T23:27:46Z
---

# theory/g1_tower/L10580_proportional_gap_flat_lattice_scale

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10580_proportional_gap_flat_lattice_scale/_proof|_proof]]: Uniform coefficient-row scaling gives mean logarithmic lattice size O(h), without selecting a nonzero scalar constant.

***

**Standing.** Author-recorded auxiliary result, tier 0. No independent review, fixed-tape exclusion, or strict-keystone classification is asserted.

**Dependency roles.** [[theory/g1_tower/L10563_proportional_gap_scalar_deformation/_index|L10563 supplies the direct sources and the five formal scalar equations]].

[[theory/g1_tower/L10580_proportional_gap_flat_lattice_scale/_proof|The proof]] gives the precise argument, controls and limits.

## How to verify

Read the proof and its named premises. Run the complete finite suite from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --flat-lattice-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence contract]] describes the exact inputs and arithmetic. Finite checks do not certify an asymptotic supplier.

## Roadmap

The stated auxiliary result is complete at author standing. [[research/spine_potential/g1_tower_kill_l527/proportional_gap/integral_selection|The integral-selection sketch]] retains the cofinal nonzero-constant height requirement.
