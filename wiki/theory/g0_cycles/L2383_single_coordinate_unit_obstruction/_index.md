---
name: theory/g0_cycles/L2383_single_coordinate_unit_obstruction
desc: "A fixed period-17 source defeats every single-coordinate unit descent and every nonconjugating localized linear reconstruction."
tags: []
sources: []
id: L2383
statement: |
  Let w=(1,1,1,1,1,2,1,1,2,1,2,3,2,1,1,1,5), and let S_j be its
  fine-clock quadratic half coordinates. Put O=Z[sqrt(6)][1/6]. For every
  positive rational unit-forcing 3x+1 target of reduced denominator dividing
  5, minimum at least 3, and primitive odd period below 17, and every
  fine-clock half coordinate T of that target: (i) neither U*S_j nor
  U*sigma(S_j) equals T for any U in O^* and any j; (ii) T is not an
  O-linear combination of the S_j plus an element of O.
status: proved
tier: 0
depends_on: [L2380]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T22:06:20Z
---

# theory/g0_cycles/L2383_single_coordinate_unit_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2383_single_coordinate_unit_obstruction/_proof|_proof]]: A fixed period-17 source defeats every single-coordinate unit descent and every nonconjugating localized linear reconstruction. Argument and exact scope.

***

This obstruction has a nonempty target set: precisely the two period-3
cycles (19,31,49)/5 and (23,37,29)/5, up to rotation. The source has minimum
187/5 and is rational, so this is not an ordinary-source impossibility.

**Dependency role.** [[theory/g0_cycles/L2380_quadratic_half_clock/_index|L2380 defines the exact full-conductor coordinates]].
The [[theory/g0_cycles/L2384_conjugated_quadratic_reconstruction/_index|conjugated multi-phase construction]] escapes both restrictions
on this same source and reconstructs one of these literal targets.

**Standing.** Author-recorded proof, tier 0. No independent verification or Lean warrant is claimed.

**Verification.** Read [_proof.md](_proof.md). Run `uv run --no-sync python -O wiki/research/g0_cycles/primitive_parity_bridge/evidence/main.py` from the repository root. The [[research/g0_cycles/primitive_parity_bridge/evidence/_index|exact evidence]] states its finite domain and limitations.

## Roadmap

The stated result is complete at author standing. The [[research/g0_cycles/primitive_parity_bridge/_index|parity-bridge sketch]] retains the missing uniform ordinary-source implication.
