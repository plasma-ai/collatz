---
name: theory/g0_cycles/nonlinear_supported_generation/L12423_affine_denominator_reach
desc: "Free affine transfers between positive rational cycles reach exactly denominator divisors, with the signed unit coset stated explicitly."
tags: []
sources: []
id: "L12423"
statement: "Let U,V be positive-exponent Collatz words with positive fixed points q_U=Y/d and q_V=Z/f in lowest terms and equal exponent-sum/length ratio. A nonconstant affine H in Z[1/6][x] intertwines suitable positive repetitions and maps q_U to q_V if and only if f divides d; when it exists H can have positive integer slope and integer constant. Any such H=lambda*x+mu satisfies v_p(den(H(q_U)))=max(v_p(d)-v_p(lambda),0) for p>=5. With slope restricted to positive 2,3-units, reach is equivalent to f=d and Z/Y lying in <2,3> modulo d; with signed units use <-1,2,3>. The group for d=1 is trivial."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T13:26:56Z"
updated: 2026-10-29T13:44:39Z
---

# theory/g0_cycles/nonlinear_supported_generation/L12423_affine_denominator_reach

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L12423_affine_denominator_reach/_proof|_proof]]: Complete author proof and exact scope of L12423.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the stated scope; no independent whole-statement review or solution of L526 is asserted.

## How to verify

Read the proof. Its exact examples and computational limitations are checked by:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/conductor_selection/evidence/main.py

The [[research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/conductor_selection/evidence/_index|evidence scope]]
separates finite tests from the unbounded written deduction.

## Roadmap

No gap is retained in this conditional algebraic statement. The
[[research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/conductor_selection/_index|ordinary target-selection argument]]
still needs a smaller accepted target forced by one ordinary source.
