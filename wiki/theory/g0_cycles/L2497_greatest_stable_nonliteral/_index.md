---
name: theory/g0_cycles/L2497_greatest_stable_nonliteral
desc: >-
  L2497: the greatest stable balanced representative cannot have literal power-of-two forcing when the balanced labels are one or two.
tags: []
sources: []
id: L2497
statement: >-
  For the matrix M of L2494 with every epsilon_i in {1,2},
  no greatest stable quotient in a coset of Z^K has all its forcing
  entries positive powers of two. Consequently the eventual stabilized
  doubling states of a positive source never recover literal unit
  forcing in this balanced domain.
status: proved
tier: 0
depends_on: [L2494]
created: 2026-10-27T15:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2497_greatest_stable_nonliteral

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2497_greatest_stable_nonliteral/_proof|_proof]]: Argument and scope for L2497.

***

The [proof](_proof.md) gives the argument.

**Dependency role.** [[theory/g0_cycles/L2494_balanced_closure_stabilization/_index|L2494]] identifies eventual
states with greatest stable representatives. This result rules out
literal recovery from that eventual output. It does not rule out
coupled returns before stabilization finishes, nor a norm gcd taken
from the stable states.

**Standing.** Author-recorded, tier 0; no independent review is claimed.

The [[research/g0_cycles/shared_integer_values/balanced_returns/evidence/_index|exact evidence contract]] describes the
retained witnesses and finite checks. Computation does not prove
an unstated uniform supplier.

## Roadmap

The stated non-literal obstruction on greatest stable representatives is closed at author standing (tier 0; no independent review or Lean formalization). Obtaining pre-stabilization coupled returns or a strict stabilized-norm bound in [[research/g0_cycles/shared_integer_values/balanced_returns/_index|the balanced-returns sketch]] remains open.
