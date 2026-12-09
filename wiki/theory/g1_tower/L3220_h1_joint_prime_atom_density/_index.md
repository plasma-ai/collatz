---
name: theory/g1_tower/L3220_h1_joint_prime_atom_density
desc: "Fixed-term concentration upgrades pd exit mass to a positive all-times diagonal atom bound in both prime places, without excluding that atom."
tags: []
sources: []
id: L3220
statement: |
  For a hypothetical divergent positive integer shortcut-T orbit
  satisfying H1, every empirical weak limit in Z_2 times Z_3 has mass
  at least eta=1-(3/5)log_2(3)>1/25 at (-1,-1). Limits along selected
  pd exits have mass at least 2/5 there. Each limit is invariant for
  the map that uses parity from Z_2 and applies the same shortcut
  affine branch in both coordinates. The conclusion uses the fixed
  one-term arithmetic estimate of L1452 as well as L1453; exit
  geometry alone does not give the all-times lower bound. Invariance,
  this atom bound and positive mean homogeneous growth do not by
  themselves exclude an empirical configuration.
status: proved
tier: 0
depends_on: [L1452, L1453]
created: 2026-10-27T18:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3220_h1_joint_prime_atom_density

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3220_h1_joint_prime_atom_density/_proof|_proof]]: Fixed-term concentration upgrades pd exit mass to a positive all-times diagonal atom bound in both prime places, without excluding that atom. Proof.

***

**Standing.** Author-recorded theorem, tier 0. No independent verification or proof of L527 is claimed.

[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452 supplies fixed-term concentration at one original integer]], and [[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 supplies complete pd exit geometry and its all-times counterword]].

The [proof](_proof.md) gives the full argument. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/dual_lattice/_index|source-sensitive research sketch]] states the remaining arithmetic gap.

**How to verify.** Read the proof and the dependency scopes. Run the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/dual_lattice/evidence/_index|exact evidence]] for the finite controls; those computations do not prove an asymptotic H1 estimate.

## Roadmap

The stated positive two-prime diagonal atom density bound is closed at author standing (tier 0; no independent review or Lean formalization). Excluding the diagonal atom on an actual H1 integer orbit in [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/dual_lattice/_index|the dual-lattice research sketch]] remains open.
