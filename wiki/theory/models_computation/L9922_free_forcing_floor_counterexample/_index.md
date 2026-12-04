---
name: theory/models_computation/L9922_free_forcing_floor_counterexample
title: "A bounded integer forcing need not preserve the native floor"
desc: "An actual GE root and seven native edges extend to integer carries satisfying the absolute forcing bound but violating the floor after binary reconstruction fails."
tags: []
sources: []
id: "L9922"
statement: "At the actual GE root (42784196460019712,0), the artificial continuation A_0=k, A_next=floor(115A/128), c_B=128A_next-115A has integer nonnegative carries, |c_B|<=2^B, and agrees with the actual seven-edge homogeneous native prefix. Its first impossible reconstructed binary label is e_8=-76. It reaches A_341=0 and, at B=2048, k^5(7/8)^2048<1 even with formal switch count r=B. Thus the free-integer-forcing relaxation cannot prove the max floor. No native floor is refuted."
status: "proved"
tier: 0
depends_on: ["L9918", "L9919"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T00:42:45Z
---

# A bounded integer forcing need not preserve the native floor

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9922_free_forcing_floor_counterexample/_proof|_proof]]: An actual GE root and seven native edges extend to integer carries satisfying the absolute forcing bound but violating the floor after binary reconstruction fails.

***

**Statement.** At the actual GE root (42784196460019712,0), the artificial continuation A_0=k, A_next=floor(115A/128), c_B=128A_next-115A has integer nonnegative carries, |c_B|<=2^B, and agrees with the actual seven-edge homogeneous native prefix. Its first impossible reconstructed binary label is e_8=-76. It reaches A_341=0 and, at B=2048, k^5(7/8)^2048<1 even with formal switch count r=B. Thus the free-integer-forcing relaxation cannot prove the max floor. No native floor is refuted.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and its
finite checks have not received independent examination or Lean verification.
No all-input Collatz rank is asserted.

**Dependency roles.** [[theory/models_computation/L9918_native_arc_dictionary/_index|L9918 supplies the actual root and native prefix domain]]. [[theory/models_computation/L9919_max_newton_reserve/_index|L9919 supplies the exact floor being relaxed]].

**How to verify.** Read the proof and run, from the repository root,
`uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/evidence/main.py`.
The [[research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/evidence/_index|evidence contract states its exact finite scope]].

## Roadmap

The stated result is closed at author standing. The
[[research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/_index|research sketch identifies the unpaid all-input link]].
