---
name: theory/models_computation/L9924_paired_reserve_counterexample
title: "A native failure of the signed paired reserve"
desc: "The 149-term finite-fit reserve fails at core 541 to 203 with deficit 11; the finite test stated in L9917 holds."
tags: []
sources: []
id: "L9924"
statement: "For the exact 149-term formula F of L9917, the least odd positive ternary-unit source failing F(m)>=F(U(m))+w(m) is m=541: U(m)=203, w(m)=3, F(m)=768 and F(203)=776. Its normalized unit lift increases from 769 to 779 on the literal edge 1082 to 541. This refutes global payment of that coefficient list, not the finite claim L9917."
status: "proved"
tier: 0
depends_on: ["L9917"]
created: "2026-10-29T00:00:00Z"
updated: 2026-12-04T02:00:45Z
---

# A native failure of the signed paired reserve

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9924_paired_reserve_counterexample/_proof|_proof]]: The 149-term finite-fit reserve fails at core 541 to 203 with deficit 11; the finite test stated in L9917 holds.

***

**Statement.** For the exact 149-term formula F of L9917, the least odd positive ternary-unit source failing F(m)>=F(U(m))+w(m) is m=541: U(m)=203, w(m)=3, F(m)=768 and F(203)=776. Its normalized unit lift increases from 769 to 779 on the literal edge 1082 to 541. This refutes global payment of that coefficient list, not the finite claim L9917.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and exact
finite checks have not received independent examination or Lean verification.
The stated scopes do not assert a solution of the Collatz conjecture.

**Dependency roles.** [[theory/models_computation/L9917_paired_odd_core_finite_reserve/_index|L9917 fixes the exact coefficient list, evaluator and finite assertion being distinguished from global payment]].

**How to verify.** Read the proof and run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/joint_energies/odd_core/evidence/main.py
```

The evidence uses exact integers and rational arithmetic and retains its
checks under `python -O`. Finite first tests are not an all-input certificate.

## Roadmap

The stated result is closed at author standing. The
[[research/models_computation/nonlinear_divisibility_reserves/joint_energies/odd_core/_index|research sketch preserves the distinct all-input construction gap]].
