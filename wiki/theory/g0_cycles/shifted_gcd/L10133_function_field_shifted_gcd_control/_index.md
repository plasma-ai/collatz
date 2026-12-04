---
name: theory/g0_cycles/shifted_gcd/L10133_function_field_shifted_gcd_control
title: "L10133: A Frobenius control for the function-field shifted-gcd bound"
desc: "Explicit primitive polynomial cycles in characteristics two and three violate the proposed shifted-gcd degree bound; separability and integer transfer remain open."
tags: []
sources: []
id: "L10133"
statement: "For every finite field F and coprime nonconstant A,B in F[t] with deg A>deg B, every primitive cycle x_i=n_i/q in common reduced form, with gcd(B,n_i)=gcd(B,q)=1, satisfying B^e_i*x_(i+1)=A*x_i+1 with exact division exponents e_i>=1 and min_i(deg n_i-deg q)>0, has deg gcd_i((A-B)*n_i+q)<=deg B+deg q."
status: "refuted"
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T18:36:03Z
---

# L10133: A Frobenius control for the function-field shifted-gcd bound

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10133_function_field_shifted_gcd_control/_refutation|_refutation]]: Explicit primitive polynomial cycles in characteristics two and three violate the proposed shifted-gcd degree bound; separability and integer transfer remain open.

[[theory/g0_cycles/shifted_gcd/L10133_function_field_shifted_gcd_control/evidence/_index|evidence/]]: Exact SymPy polynomial arithmetic checks two Frobenius countercycles and all 128 and 144 monic coprime pairs in the stated nonzero-derivative repair tests. Expected runtime: about ten seconds.

***

The [refutation](_refutation.md) gives the argument and its exact scope.
The [executable evidence](evidence/_index.md) checks its finite numerical obligations.

**Dependency roles.** The counterexamples and all adjacent and closing rows are computed directly in F_p[t]. They test an analogue, not the original positive-rational bound.

**Standing.** Author-recorded, tier 0. No independent examination or
formal verification is asserted. This result does not settle the rational
shifted-gcd bound or the unbounded ordinary closing problem.

## Roadmap

The statement is refuted by the two retained polynomial countercycles.
The nonzero-derivative repair and its possible transfer to integers remain
open in the [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/zero_exit_returns|closing sketch and analogue repair]].
