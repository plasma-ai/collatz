---
name: theory/g0_cycles/nonlinear_supported_generation/L12425_block_dip_conductor_charge
desc: "Changing a two-run before a source minimum into ones gives a uniform strict dip, with full acceptance exactly G dividing 6^k+3^k-2*4^k."
tags: []
sources: []
id: "L12425"
statement: "Let U=W 2^k, with 2^k denoting k repeated letters 2, k>=2 and W nonempty with positive integer letters, be a minimum-phase word of a positive rational Collatz cycle, with carry C_U, clock (N,A), D=2^A-3^N>0 and G=gcd(C_U,D). Let V be 1^k followed by W with k added to its last letter. Then V has the same clock and 0<C_V<C_U. Its reduced fixed-point denominator divides D/G if and only if G divides J_k=6^k+3^k-2*4^k. Under that condition an integer-coefficient affine map intertwines U and V and sends the source minimum to a smaller positive target phase. In particular an ordinary source with D dividing J_k gives an ordinary literal target with a strict minimum dip. No universal payment is asserted."
status: "proved"
tier: 0
depends_on: ["L12423"]
created: "2026-10-29T13:26:56Z"
updated: 2026-10-29T13:44:39Z
---

# theory/g0_cycles/nonlinear_supported_generation/L12425_block_dip_conductor_charge

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L12425_block_dip_conductor_charge/_proof|_proof]]: Complete author proof and exact scope of L12425.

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

**Dependency role.** [[theory/g0_cycles/nonlinear_supported_generation/L12423_affine_denominator_reach/_index|L12423 converts denominator divisibility into the closed integer affine identity]].
