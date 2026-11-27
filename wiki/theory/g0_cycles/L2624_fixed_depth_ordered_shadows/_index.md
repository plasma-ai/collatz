---
name: theory/g0_cycles/L2624_fixed_depth_ordered_shadows
desc: Every fixed cylinder depth admits arbitrarily long nonintegral simple unit cycles whose transported cylinders have a common rank-ordered integer assignment.
tags: []
sources: []
id: L2624
statement: |
  For every fixed pair f,h>=1, there are arbitrarily long primitive
  binary exponent words 1^a2^b with simple positive noninteger
  literal unit cycles of minimum greater than 7, whose transported
  cylinders at their minimum homogeneous record phase admit an
  ordered integer assignment in the sense of L2623. Consequently
  the same holds for simultaneous satisfaction of every window of
  any fixed integer total depth budget B0>=2. For 1^6475 2^9126, the depth-(5,5)
  assignment exists but exactly 11121 literal rows of its selected
  integers fail. This source satisfies a>=rho_(12d)(a) at every
  dyadic d<=256 and has L2610's cyclic-interval area I_d>0 at
  every dyadic d<=512, so it is not a first-loss example on those scales.
status: proved
tier: 0
depends_on: [L2623]
created: 2026-10-28T04:46:39Z
updated: 2026-10-28T04:46:39Z
---

# theory/g0_cycles/L2624_fixed_depth_ordered_shadows

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2624_fixed_depth_ordered_shadows/_proof|_proof]]: Every fixed pair of cylinder depths admits arbitrarily long nonintegral simple unit cycles with feasible ordered transported assignments.

***

**Standing.** Author-recorded proof, tier 0. No independent review or formal verification is claimed.

The [proof](_proof.md) gives the conventions, argument and scope.

**Dependency roles.** [[theory/g0_cycles/L2623_ordered_transport_capacity/_index|L2623 supplies the transported cylinders, least ordered assignment and intersection identity]].

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/_index|ordered-capacity sketch]]
states the full route, controls and exact remaining gap. Its
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/evidence/_index|evidence entry point]]
reconstructs the finite instances with exact arithmetic.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/evidence/main.py
```

Read the proof as well: the finite checks do not replace its universal deductions.

## Roadmap

The fixed-depth obstruction is proved. The growing-height budget in L2625 is outside its scope, and the displayed finite shadow fails that budget.
