---
name: theory/g0_cycles/L2518_persistent_literal_carries
desc: >-
  L2518: Legal stabilization is a least closed carry, and its explicit balanced background retains nineteen distinct persistent carry states.
tags: []
sources: []
id: L2518
statement: >-
  For a nonnegative integral forcing f in a dissipative balanced
  closed system (Mx)_i=2^epsilon_i*x_(i+1)-3*x_i, the odometer
  u of sigma(2f) is the least nonnegative closed solution of
  u_(i+1)=floor((3u_i+2f_i)/2^epsilon_i). For the length-17
  mechanical base of total 27 repeated three times, with
  f_(17b+1)=1+1_(b=2) and f=1 elsewhere, its 51-step carry map
  preserves {0,...,830} and has exactly the nineteen fixed points
  listed on this card, with maximum transient nineteen. For the
  actual 255-state source of L2514 the least carry starts at 161,
  reached in four full-map iterations from zero, whereas the
  background's least fixed carry is 131.
status: proved
tier: 0
depends_on: [L2494, L2514]
created: 2026-10-27T19:34:58Z
updated: 2026-10-27T19:34:58Z
---

# theory/g0_cycles/L2518_persistent_literal_carries

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2518_persistent_literal_carries/_proof|_proof]]: Full argument location, exact scope and author standing for L2518.

***

The nineteen fixed carries are

```text
131,148,161,167,175,182,188,197,205,212,
220,229,236,238,247,248,259,269,280.
```

The [proof](_proof.md) gives the least-action argument, invariant
bound and exact finite table. Multiple fixed carries refute a
uniform background reset, even after arbitrarily many repetitions.

Dependency roles: [[theory/g0_cycles/L2494_balanced_closure_stabilization/_index|L2494]]
supplies legal stabilization and inverse positivity;
[[theory/g0_cycles/L2514_coupled_denominator_shadows/_index|L2514]]
specifies the literal 255-state source used for the closing comparison.

**Standing.** Author-recorded, tier 0. No independent verification or
whole-target solution is claimed.

## How to verify

The [[research/g0_cycles/shared_integer_values/residual_shadows/evidence/_index|exact evidence contract]]
gives the complete command, inputs, arithmetic model and finite scope.

## Roadmap

No gap is claimed in the stated result. The
[[research/g0_cycles/shared_integer_values/residual_shadows/_index|whole-target sketch]]
retains the uniform strict divisor gap and the tested carry construction.
