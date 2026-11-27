---
name: theory/g0_cycles/L2527_two_state_pencil_five_valuation
desc: >-
  L2527: Coupling the actual two states reduces the uniform five-power shadow to exactly one false five.
tags: []
sources: []
id: L2527
statement: >-
  For every t>=1 in the literal two-mark family of L2520, the
  actual two-state coefficient content Pcal_2 of L2522 has
  v_5(Pcal_2)=1, whereas v_5(g)=0 and 5^(t+1)*g divides both
  separate-state D-part certificates C_pm0 and C_2. On both
  retained 941 examples of L2521, 941 does not divide Pcal_2.
status: proved
tier: 0
depends_on: [L2519, L2520, L2521, L2522]
created: 2026-10-27T21:40:00Z
updated: 2026-10-27T21:41:37Z
---

# theory/g0_cycles/L2527_two_state_pencil_five_valuation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2527_two_state_pencil_five_valuation/_proof|_proof]]: Full argument location and exact author scope for L2527.

***

The fixed correction C modulo five has factors of degrees one,
one, five and nine. Exact modular powers cover all exponent classes
of t in the nonlinear factors. The only false joint root is -3;
its simple anchor lift gives residual valuations at least t+1
and exactly one. Multiplicativity of the polynomial Gauss valuation
gives the coefficient-content valuation. The common exact factor
contributes no five. The two 941 statements are separate compact
polynomial-gcd checks, not a general claim about all primes.

L2519 fixes the actual carry, L2520 supplies the mark equations,
L2521 specifies the 941 witnesses, and L2522 gives the coupled
content definition and common-root criterion.

The [proof](_proof.md) identifies the complete argument and its scope.

**Dependency roles.** [[theory/g0_cycles/L2519_uniform_binary_lane_carries/_index|L2519]] fixes the actual carry correction; [[theory/g0_cycles/L2520_uniform_two_state_five_power_shadows/_index|L2520]] supplies the infinite mark equations; [[theory/g0_cycles/L2521_fixed_correction_period_divisor/_index|L2521]] specifies the two retained 941 counterexamples; [[theory/g0_cycles/L2522_coupled_pencil_consumer/_index|L2522]] defines the coupled content and root criterion.

**Standing.** Author-recorded, tier 0. No independent review or whole-target solution is claimed.

## How to verify

The [[research/g0_cycles/shared_integer_values/coupled_pencils/evidence/_index|evidence contract]] specifies exact inputs, commands and scope. Its finite checks do not establish an unstated uniform supplier.

## Roadmap

No gap is asserted in this stated result. The [[research/g0_cycles/shared_integer_values/coupled_pencils/_index|whole-target sketch]] retains the general strict supplier and its exact missing input.
