---
name: theory/g0_cycles/L10331_initial_energy_monomial_obstruction
desc: "No fixed nonnegative cofactor monomial can both contract on all initial first-run extensions and bound every initial three-ascent state by one."
tags: []
sources: []
id: L10331
statement: |
  In the literal unit model of L10328 put c0=max(1,2a-b+1),
  R=(3/2)^(b+c0-2a)/v^2 and let v,v',w be its positive cofactors.
  There are no fixed real exponents s>0 and h,u,t>=0 such that
  E=R^s*v^h*(v')^u*w^t is <=1 for every initial state (a,b,e,f),
  and E is nonincreasing on every extension a to a+1 with b<=2a,
  holding b,e,f fixed and using the new least source residue.
status: proved
tier: 0
depends_on: [L10328]
created: 2026-10-29T18:27:36Z
updated: 2026-10-29T18:27:36Z
---

# theory/g0_cycles/L10331_initial_energy_monomial_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10331_initial_energy_monomial_obstruction/_proof|_proof]]: No fixed nonnegative cofactor monomial can both contract on all initial first-run extensions and bound every initial three-ascent state by one.

***

**Standing.** Author-recorded proof, tier 0. No independent verification is claimed.

[[theory/g0_cycles/L10331_initial_energy_monomial_obstruction/_proof|The argument]] gives the full scope and proof.

The class has fixed powers and no parameter-dependent
normalization. The theorem says nothing about piecewise, valuation-based
or general orbit-conditioned nonlinear functionals.
The proof also retains literal failures of monotonicity for $J=R^5w^3$
and of the initial bound for the heavier contracting energy $R^5w^8$.

## Roadmap

The [[theory/g0_cycles/L10328_three_ascent_residue_energy/_index|large-residue theorem and valuation reduction]]
avoid requiring a globally monotone monomial induction. The remaining
valuation bound is open; this obstruction does not end that approach.

## How to verify

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/residue_energy/evidence/_index|shared exact evidence]] states the command, full finite domains and limitations. It recomputes the retained witnesses without reading cached results.
