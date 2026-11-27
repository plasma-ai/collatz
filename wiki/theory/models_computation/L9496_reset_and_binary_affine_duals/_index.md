---
name: theory/models_computation/L9496_reset_and_binary_affine_duals
title: "Exact dual exclusions for reset and binary affine readouts"
desc: "Exact edge weights exclude three specified generating cones; broader coupled matrices remain open."
tags: []
sources: []
id: "L9496"
statement: "No member of the union of these three families satisfies h(n)-h(T(n))>=n mod 2 for all n>1 not divisible by 3: (A) finite nonnegative sums of the base-six single-letter reset counters defined in the proof, with arbitrary integer growth g>=1; (B) finite nonnegative sums of the base-six adjacent-digit guarded reset counters defined in the proof, with g in {2,3}; (C) finite nonnegative sums of coordinate outputs of binary odd-part readers with two affine registers initialized at (1,0) and all digit-update coefficients in {0,1}. Each family also permits its read-word length and a constant with nonnegative coefficients. T is the halted shortcut 3n+1 map."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T14:43:32Z
---

# Exact dual exclusions for reset and binary affine readouts

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9496_reset_and_binary_affine_duals/_proof|_proof]]: A positive sum of required odd margins conflicts with every generator column.

[[theory/models_computation/L9496_reset_and_binary_affine_duals/evidence/_index|evidence/]]: Complete integer replays of three duals and two failed finite fits.

***

**Statement.** No member of the union of these three families satisfies h(n)-h(T(n))>=n mod 2 for all n>1 not divisible by 3: (A) finite nonnegative sums of the base-six single-letter reset counters defined in the proof, with arbitrary integer growth g>=1; (B) finite nonnegative sums of the base-six adjacent-digit guarded reset counters defined in the proof, with g in {2,3}; (C) finite nonnegative sums of coordinate outputs of binary odd-part readers with two affine registers initialized at (1,0) and all digit-update coefficients in {0,1}. Each family also permits its read-word length and a constant with nonnegative coefficients. T is the halted shortcut 3n+1 map.

**Standing.** Author-recorded, tier 0. No independent adversarial review or formal verification is claimed.

The [proof](_proof.md) defines every generator and the dual reduction. The [solver-free evidence](evidence/_index.md) reconstructs every column from exact inputs. The certificates arose from linear feasibility searches; discovery logs are not premises. The nonnegative coefficients may be real: the same exact dual excludes this larger cone.

## Roadmap

The stated result is closed at author standing; its explicitly excluded extensions remain open.

[The coupled register construction](../../../research/models_computation/base_six_costs/registers.md) explains which payment and cone obligations remain toward convergence.
