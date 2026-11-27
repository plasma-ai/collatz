---
name: theory/g0_cycles/nonlinear_supported_generation/L12424_sharp_polynomial_conductor
desc: "The degree-dependent denominator bound for a centered free polynomial is sharp, and literal-cycle reach permits exactly the source denominator primes."
tags: []
sources: []
id: "L12424"
statement: "Let q=Y/d be reduced with gcd(d,6)=1, let e be a positive integer, and let r be rational with reduced denominator coprime to 6. Put g=product_{p|d} p^{v_p(e)}. There is a nonzero rational a such that a(x-q)^e+r lies in Z[1/6][x] if and only if den(r) divides d*g; in that case it can lie in Z[x] with a>0. Consequently two positive literal rational cycles of equal exponent-sum/length ratio admit a nonconstant Z[1/6]-polynomial intertwiner between suitable positive repetitions if and only if every target denominator prime divides the source denominator."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T13:26:56Z"
updated: 2026-10-29T13:44:39Z
---

# theory/g0_cycles/nonlinear_supported_generation/L12424_sharp_polynomial_conductor

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L12424_sharp_polynomial_conductor/_proof|_proof]]: Complete author proof and exact scope of L12424.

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
