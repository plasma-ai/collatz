---
name: theory/g0_cycles/L10347_conditional_first_cost_tail
desc: An explicit exponent-seven-sixths abc hypothesis bounds the first-descent cost beyond a constant-dependent threshold.
tags: []
sources: []
id: L10347
statement: Assume kappa>=1 satisfies C<=kappa*rad(ABC)^(7/6) for every coprime positive A+B=C. Let a,b>=1 and e>=2 be integers
  and r,v positive odd integers with 3^(a+1)r+2^(e-1)-1=2^(b+e)v. Put U=2^(3b)(3^(b+1)v+1)^3/(2^(6a+6)r^10). Then U^175<kappa^720*2^(2634-18a-525e)/r^265,
  and U<1 whenever a>=88+40*log_2(kappa). This is an eventual conditional result, not a proof of the unbounded unconditional
  inequality.
status: proved
tier: 0
depends_on: []
created: '2026-10-29T23:48:52Z'
updated: 2026-10-29T23:55:35Z
---

# theory/g0_cycles/L10347_conditional_first_cost_tail

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10347_conditional_first_cost_tail/_proof|_proof]]: An explicit exponent-seven-sixths abc hypothesis bounds the first-descent cost beyond a constant-dependent threshold.

***

**Standing.** Author-recorded conditional proof, tier 0. The abc inequality is a hypothesis, not an adopted proved premise.

The [_proof](_proof.md) gives the exact powers and constants. [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/first_residue/digit_bounds/_index|The digit formulation]] retains its sufficient-margin direction and finite checks separately.

## Roadmap

A valid numerical kappa and the remaining finite cone check would be needed to use this route for all of [[theory/g0_cycles/L10343_uniform_first_descent_cost/_index|the uniform cost]]. Even that local result would not supply arbitrary-run integer propagation or F/S_min.
