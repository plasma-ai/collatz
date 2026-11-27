---
name: theory/g0_cycles/L10594_polynomial_source_reach
desc: "Polynomial degree controls denominator powers; affine reach and fixed source clocks are strictly smaller certificate classes."
id: L10594
statement: |
  Let x_0,...,x_(K-1) be the phases of an odd rational 3x+1 cycle,
  with common reduced conductor q, and put R=Z[1/6]. For every integer
  d>=0, the evaluations at x of polynomials over R of total degree at
  most d form exactly q^(-d) R. Consequently R[x_0,...,x_(K-1)] is
  Z[1/(6q)]. For a rational 3x+1 target phase of conductor q', polynomial
  representability is equivalent to rad(q') dividing q. These assertions
  do not equate bounded-degree, bounded-support, or fixed-clock classes
  and do not supply a literal target or a descent selector.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T21:01:12Z
updated: 2026-10-28T21:01:12Z
---

# theory/g0_cycles/L10594_polynomial_source_reach

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10594_polynomial_source_reach/_proof|_proof]]: Polynomial degree controls denominator powers; affine reach and fixed source clocks are strictly smaller certificate classes.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has
not received independent whole-statement review. Its scope is the statement
above; no ordinary unit-source supplier or solution of L526 is asserted.

The bounded-degree equality explains why polynomial membership
cannot replace either literal closure or a source-conditioned choice. For
multiplier five the corresponding coefficient ring is Z[1/10]; the
multiplier-three coefficient ring must not be reused as an integrality test.

The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/_index|height-selection sketch]] explains the role
of this result in the proposed ordinary-source descent and states the missing
input. Its [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/evidence/_index|evidence contract]] gives
the exact finite inputs and replay limits. From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/evidence/main.py`. The checker uses exact arithmetic and remains active under
Python optimization; a finite check does not certify an infinite theorem.

## Roadmap

The stated result has no open clause. The positive ordinary unit-source
existence step remains open in the linked sketch.
