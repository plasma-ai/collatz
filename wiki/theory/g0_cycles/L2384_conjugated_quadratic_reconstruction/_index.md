---
name: theory/g0_cycles/L2384_conjugated_quadratic_reconstruction
desc: "A conjugated mixed-tick fold reconstructs a literal shorter rational cycle with all local factors retained."
tags: []
sources: []
id: L2384
statement: |
  For w=(1,1,1,1,1,2,1,1,2,1,2,3,2,1,1,1,5), use the zero-based
  fine-clock half coordinates S_j anchored at its first odd phase. Put
  Gamma=S_1+S_13+S_14 and U=(267+109*sqrt(6))/54. Then
  Gamma=(14256+5814*sqrt(6))/5, J_6(N(Gamma))=43/5>1,
  U is a unit of O=Z[sqrt(6)][1/6], and U*sigma(Gamma)=(74+29*sqrt(6))/5,
  the fine-clock phase-1 half coordinate of the primitive positive rational
  cycle (23,37,29)/5 with word (1,2,2). The original source has primitive
  odd period 17 and the target period 3. The fold retains the actual
  mixed-tick forcing S_14=(sqrt(6)/2)*S_13+1. Here
  J_6(t)=|t|*2^(-v_2(t))*3^(-v_3(t)) for nonzero rational t.
status: proved
tier: 0
depends_on: [L2380]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T22:06:20Z
---

# theory/g0_cycles/L2384_conjugated_quadratic_reconstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2384_conjugated_quadratic_reconstruction/_proof|_proof]]: A conjugated mixed-tick fold reconstructs a literal shorter rational cycle with all local factors retained. Argument and exact scope.

***

The result supplies a literal rational reconstruction, including positivity,
nontriviality, exact valuations and original-period decrease. Both source and
target have denominator five; it supplies no ordinary countercycle and no
uniform descent theorem.

**Dependency role.** [[theory/g0_cycles/L2380_quadratic_half_clock/_index|L2380 supplies the source and target coordinate conventions and integrality transfer]].
The [[theory/g0_cycles/L2383_single_coordinate_unit_obstruction/_index|single-coordinate and nonconjugating obstructions]] explain
why both mixing phases and conjugation matter on this witness.

**Standing.** Author-recorded proof, tier 0. No independent verification or Lean warrant is claimed.

**Verification.** Read [_proof.md](_proof.md). Run `uv run --no-sync python -O wiki/research/g0_cycles/primitive_parity_bridge/evidence/main.py` from the repository root. The [[research/g0_cycles/primitive_parity_bridge/evidence/_index|exact evidence]] states its finite domain and limitations.

## Roadmap

The stated result is complete at author standing. The [[research/g0_cycles/primitive_parity_bridge/_index|parity-bridge sketch]] retains the missing uniform ordinary-source implication.
