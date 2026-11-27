---
name: theory/g0_cycles/L10340_linear_run_energy_sum
desc: "Only constant fixed weights cancel the ascent lengths in cyclic three-run inequalities; adding exact junctions cannot cancel their explicit source-logarithm budget."
tags: []
sources: []
id: L10340
statement: |
  Let a_i,x_i be formal variables indexed cyclically modulo s>=1,
  lambda>0, and R_i=lambda*(a_(i+1)+a_(i+2)-2*a_i)-2*x_i.
  For fixed w_i>=0, all a coefficients in sum w_i*R_i vanish if and
  only if all w_i are equal. The resulting inequality sum w_i*R_i<=0
  is then implied by x_i>=0. Moreover a nonzero such nonnegative
  combination cannot have all explicit x coefficients cancelled by
  adding arbitrary linear combinations of junction equalities whose
  x parts are x_(i+1)-x_i, and nonnegative combinations of -x_i<=0,
  when their nonlinear correction terms are retained as separate terms.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T20:32:00Z
updated: 2026-10-29T20:40:27Z
---

# theory/g0_cycles/L10340_linear_run_energy_sum

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10340_linear_run_energy_sum/_proof|_proof]]: Only constant fixed weights cancel the ascent lengths in cyclic three-run inequalities; adding exact junctions cannot cancel their explicit source-logarithm budget.

***

**Standing.** Proof recorded at author tier 0. No independent verification
or formal verification is claimed.

[[theory/g0_cycles/L10340_linear_run_energy_sum/_proof|The argument]] supplies the exact hypotheses, derivation
and limitations.

## Roadmap

This obstruction concerns only the displayed formal linear combination
class. A source-dependent nonlinear weighting or an integer endpoint
condition remains outside it. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/repeated_blocks/_index|research account]]
states the remaining whole-cycle link.

## How to verify

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/repeated_blocks/evidence/_index|shared exact evidence]] states the default-full
command, explicit inputs, complete finite domains and compression arguments.
Finite checks do not replace the symbolic proofs or establish the open
ordinary-cycle assertions.
