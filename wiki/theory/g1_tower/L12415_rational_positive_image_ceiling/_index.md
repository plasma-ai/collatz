---
name: theory/g1_tower/L12415_rational_positive_image_ceiling
desc: Every fixed full-rank image lattice approaches the rational-height ceiling under complete binary value congruences and odd saturation.
tags: []
sources: []
id: L12415
statement: |
  Let p,q be coprime positive integers, q odd, and P a full-rank
  sublattice of Z^2. Put M=max(p,q),
  V_t={(a,b) in Z^2: pa+qb=0 mod2^t},
  Gamma_t=(P intersect V_t)^odd, where L^odd={v in Z^2:
  dv belongs to L for some positive odd integer d}. Let H_t be the
  minimum of a+b over nonzero (a,b) in Gamma_t intersect Z_>=0^2.
  For any integer s>=0 with 2^s Z^2 contained in P^odd,
  for all sufficiently large positive integers t,
  2^t/M <= H_t <= 2^t/M+2^s M. Consequently
  t-log2 H_t tends to log2 M. This is a fixed-lattice rational-source
  statement and supplies no actual-H1 cofinal height estimate.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T12:30:18Z
---

# theory/g1_tower/L12415_rational_positive_image_ceiling

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12415_rational_positive_image_ceiling/_proof|_proof]]: Positive representatives of one binary congruence and a fixed lattice inclusion give the exact rational-height limit.

***

Author-recorded proof, tier 0, in [_proof.md](_proof.md). No independent review or formal verification is asserted.

**Area frame.** [[theory/g1_tower/_index|The tower chapter frames original-source height estimates]]. The [[theory/g1_tower/L12409_evaluated_residual_contact_certificate/_index|complete evaluated residual becomes a full image-value congruence]] when its head length is at least t. The present theorem then explains its fixed-grade rational-source limit, provided the original image has full rank. This application does not prove or refute a source-conditioned H1 estimate.

## How to verify

Read the elementary proof. The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/positive_optimization/evidence/_index|rational-controls evidence]] checks complete finite images for two explicit literal rational sources; the general limit is established by the proof, not by extrapolating those samples.

## Roadmap

The rational fixed-lattice result is complete at author scope. The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/positive_optimization/ordinary_coordinates|ordinary-coordinate account]] retains the separate open actual-H1 supplier.
