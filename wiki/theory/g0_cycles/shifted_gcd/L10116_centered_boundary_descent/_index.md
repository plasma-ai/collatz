---
name: theory/g0_cycles/shifted_gcd/L10116_centered_boundary_descent
title: "L10116: Centered descent for boundary excursions with positive signed levels"
desc: "Centered descent for boundary excursions with positive signed levels."
tags: []
sources: []
id: "L10116"
statement: "In cell (delta,d)=(3,5), write S(l,a)=(u,8^l*u-a) in slope order, with positive ordinary integer coordinates, physical numerator n=14U-5 and exact permitted exponents e=1 modulo three. Let B and H be the two boundary states and fourteen-state set defined in L10115. Every positive-length permitted equal-clock excursion from B to H whose signed level after every row is at least one strictly decreases R(l,a,u)=2^l*u. No first-return or length bound is assumed. Consequently a primitive ordinary cycle with two distinct phases meeting H must have a boundary excursion reaching signed level zero or reversing slope order."
status: "proved"
tier: 0
depends_on: ["L10115"]
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T12:14:26Z
---

# L10116: Centered descent for boundary excursions with positive signed levels

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10116_centered_boundary_descent/_proof|_proof]]: Constant forcing, the finite endpoint table and the ordinary periodic consequence.

[[theory/g0_cycles/shifted_gcd/L10116_centered_boundary_descent/evidence/_index|evidence/]]: Exact endpoint comparisons and ordinary boundary controls.

***

The [proof](_proof.md) centers U at 5/21, making every forcing term
equal to 5/42. A finite table of 28 endpoint comparisons then handles
arbitrary lengths while the signed levels stay positive.

**Dependency roles.**
[[theory/g0_cycles/shifted_gcd/L10115_zero_exit_return_reduction/_index|L10115 defines B,H and supplies the complete internal rank reduction]]
for the periodic consequence. The excursion identity and table are
derived here from the exact physical recurrence.

**Standing.** Author-recorded, tier 0. The table and ordinary small-input
checks are executable author evidence, not independent review.

The signed-level hypothesis is essential. The
[[theory/g0_cycles/shifted_gcd/L10117_universal_boundary_rank/_index|refutation of universal boundary-return descent]]
exhibits an increasing return that crosses that boundary. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/zero_exit_returns|return argument]]
retains the full closing gap.

**How to verify.** Follow the full command and declared coverage in the
[local evidence instructions](evidence/_index.md).

## Roadmap

The stated signed-level theorem is complete. The crossing and cyclic
closing obligations remain in the return argument. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/zero_exit_returns|boundary-return sketch]]
records the surviving implications and precise remaining gap.
