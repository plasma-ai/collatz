---
name: theory/models_computation/non_well_founded_loop_exclusion/L5381_irreducible_binary_union_obstruction
desc: "An irreducible binary aggregate cannot support a strict positive-state nonnegative mixed-base certificate."
tags: []
sources: []
id: L5381
statement: |
  Let F,T,A,B,C be finite square nonnegative real matrices, a>0,
  r>=0 nonzero, and F,T have positive row sums. Suppose
  AF>=FA, BF>=TA, CF>=FB, AT>=TB, BT>=FC, CT>=TC;
  Aa>=Ta, Ba>=F^2a, Ca>=TFa; and e=rF-r>=0, o=rT-rC>=0.
  If F+T is irreducible, then e=o=0. Zero columns and singular
  letters are allowed; no positive binary product is assumed.
status: proved
tier: 0
depends_on:
  - L5379
  - L5380
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T10:50:33Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5381_irreducible_binary_union_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5381_irreducible_binary_union_obstruction/_proof|_proof]]: Perron pairing, mixed-cylinder rigidity, a finite reset, and prescribed finite integer segments eliminate both strict rows.

***

The [proof](_proof.md) first makes every carry exact by Perron pairing.
It then derives a global growth bound and a lower bound after one
fixed suffix. Actual integer segments pin the growth rate and
contradict a nonzero strict row.

**Dependency roles.**
[[theory/models_computation/non_well_founded_loop_exclusion/L5379_exact_carry_measure_rigidity/_index|L5379 supplies normalized bounded products through the published measure-rigidity theorem]].
[[theory/models_computation/non_well_founded_loop_exclusion/L5380_bounded_martingale_reset/_index|L5380 supplies a finite suffix with uniformly positive states]].

## Standing and scope

Author-recorded, tier 0, inheriting the focused-review requirements
of both inputs. This argument does not depend on L5363's separate
projective/Fourier proof. No independent verdict or Lean verification
is asserted. The proof is analytic and has no computational premise.

This excludes a certificate class; it does not prove or refute the
positive-integer cycle target. In particular, it says nothing by
itself about general reducible binary coupling.

## Roadmap

The stated obstruction has a complete author argument. The
[[research/models_computation/non_well_founded_loop_exclusion/reducible_couplings|remaining construction]]
uses reducible carry slack and must retain contextual strictness.
