---
name: theory/models_computation/L9926_finite_successor_local_obstruction
title: "Finitely many local successor records cannot rank every core"
desc: "Arbitrary nonlinear functions of finitely many actual core heights, reset-machine states and fixed-centre valuations cannot give natural or finite lexicographic descent."
tags: []
sources: []
id: "L9926"
statement: "Fix d>=0 and a finite set A of integer centres. For odd positive ternary units m let O_d(m) record, for 0<=j<=d, bitlen(U^j(m)), the L9883 state q(2U^j(m)), and v2(U^j(m)+a) for each a in A, with fixed total halt/zero conventions. No function of O_d into a fixed finite lexicographic tuple of naturals strictly decreases on every core edge m to U(m). Unpaid edges have unbounded source height. In particular no arbitrary nonlinear scalar natural function of these records satisfies F(m)>=F(U(m))+w(m) everywhere."
status: "proved"
tier: 0
depends_on: ["L9883"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T02:54:22Z
---

# Finitely many local successor records cannot rank every core

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9926_finite_successor_local_obstruction/_proof|_proof]]: Arbitrary nonlinear functions of finitely many actual core heights, reset-machine states and fixed-centre valuations cannot give natural or finite lexicographic descent.

***

**Statement.** Fix d>=0 and a finite set A of integer centres. For odd positive ternary units m let O_d(m) record, for 0<=j<=d, bitlen(U^j(m)), the L9883 state q(2U^j(m)), and v2(U^j(m)+a) for each a in A, with fixed total halt/zero conventions. No function of O_d into a fixed finite lexicographic tuple of naturals strictly decreases on every core edge m to U(m). Unpaid edges have unbounded source height. In particular no arbitrary nonlinear scalar natural function of these records satisfies F(m)>=F(U(m))+w(m) everywhere.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and exact
finite checks have not received independent examination or Lean verification.
The stated scopes do not assert a solution of the Collatz conjecture.

**Dependency roles.** [[theory/models_computation/L9883_local_feature_circulation/_index|L9883 fixes the actual terminal machine and its reset word used jointly along the orbit]].

**How to verify.** Read the proof and run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/finite_windows/evidence/main.py
```

The evidence uses exact integers and rational arithmetic and retains its
checks under `python -O`. Finite first tests are not an all-input certificate.

## Roadmap

The stated result is closed at author standing. The
[[research/models_computation/nonlinear_divisibility_reserves/finite_windows/_index|research sketch preserves the distinct all-input construction gap]].
