---
name: theory/g0_cycles/L10343_uniform_first_descent_cost
desc: Open uniform first-descent cost inequality sufficient for the three-ascent terminal valuation bound.
tags: []
sources: []
id: L10343
statement: For every integers a,b>=1 and e>=2 and every positive odd integers r,v satisfying the literal equation 3^(a+1)r+2^(e-1)-1=2^(b+e)v, one has 2^(3b)(3^(b+1)v+1)^3<=2^(6a+6)r^10.
status: open
depends_on: []
created: '2026-10-29T22:30:00Z'
updated: 2026-10-29T23:55:35Z
---

# theory/g0_cycles/L10343_uniform_first_descent_cost

[[theory/g0_cycles/_index|..]]

***

**Standing.** Open, with no tier. This stronger source-only estimate has not been inferred from its finite tests.

[[theory/g0_cycles/L10342_first_descent_cost_slices/_index|The first-descent reduction]] proves the estimate for a<=256 or normalized cofactor r/3^nu_3(r)<=4095, and proves that its uniform version would imply the three-ascent terminal valuation bound. The estimate need not be necessary for that valuation bound.

## Roadmap

The remaining source is the least positive residue of
(1-2^(e-1))*3^(-a-1) modulo 2^(b+e), with odd positive quotient,
a>=257 and normalized r>4095, inside the explicit first-descent cone.
Increasing a finite cutoff does not give its uniform lower-source cost.
The cost decreases along positive source lifts, but a zero first-run
lift multiplies it by 3^10/64>1. Thus source-lift decrease does not
justify induction in a. The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/first_residue/_index|research account]] keeps
the terminal odd-part repair and the separate whole-cycle gaps visible.

[[theory/g0_cycles/L10347_conditional_first_cost_tail/_index|The exponent-seven-sixths abc hypothesis supplies an eventual tail]], not the full statement. [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/first_residue/digit_bounds/_index|The digit formulation]] keeps the finite exceptional range and the one-way margin implication explicit. The uniform inequality remains open.
