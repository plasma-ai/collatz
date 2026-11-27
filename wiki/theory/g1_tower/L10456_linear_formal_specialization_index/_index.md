---
name: theory/g1_tower/L10456_linear_formal_specialization_index
title: The entire linear formal image and its exact specialization index
desc: A primitive cofactor generator gives the complete polynomial kernel; its value at two can lose odd prime factors five and thirteen.
id: L10456
statement: |
  At a normal order n of L10455 for polynomial coefficients c_l(u), let D(u) have rows n<=l<2n-2 and columns 0<=a<=n-2, entry c_(l-a)(u). Divide its signed cofactor vector by its entire gcd in Z[u], including integer content, to obtain v. Then ker_(Z[u]) D=Z[u]v. The least formal cap admitting a ternary-unit head is max_a deg v_a. The entire specialization image at u=2 is Z v(2), while the full scalar integer kernel is Z(v(2)/g), with g=gcd_a v_a(2) positive and coprime to 3. Hence its exact index is g. For c_(S_i)(u)=u^i, S_0=0 and S_i-S_(i-1)=4+i+binary_digit_parity(i), the normal orders n=32,48,64,80 have (least cap,index)=(6,1),(18,2),(24,5),(40,13).
status: proved
tier: 0
depends_on: ["L10455"]
created: 2026-10-29T01:55:00Z
updated: 2026-10-29T02:05:24Z
---

# The entire linear formal image and its exact specialization index

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10456_linear_formal_specialization_index/_proof|_proof]]: A primitive cofactor generator gives the complete polynomial kernel; its value at two can lose odd prime factors five and thirteen.

***

The [_proof.md](_proof.md) gives the argument at author standing.
No independent review or Lean construction is claimed.

**Application and limits.** [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/normal_contact_forms|The complete source-price sketch]]
states the paid selection and actual-H1 coverage still required for L527.

**Dependency roles.** [[theory/g1_tower/L10455_normal_contact_graded_heads/_index|L10455]] supplies the normal-order algebra used in the proof.

**How to verify.** Read the written proof for the universal statement.
The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/normal/_index|exact evidence and its finite scopes]]
are replayed from the repository root with
`uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/normal/main.py`.
The tests do not prove a cofinal height bound or an infinite integer realizer.

## Roadmap

The stated result is proved at tier 0. Its limitations in the application
remain explicit in the linked research sketch; it does not settle L527.
