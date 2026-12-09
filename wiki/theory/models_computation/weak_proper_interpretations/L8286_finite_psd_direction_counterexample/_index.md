---
name: theory/models_computation/weak_proper_interpretations/L8286_finite_psd_direction_counterexample
desc: "Finite quadratic directions and finite numeral tests admit an indefinite constant-value escape."
tags: []
sources: []
id: L8286
statement: |
  Suppose phi(n)=(1,psi(n)) and L(n)=a dot psi(n) with a!=0.
  For every finite set of numeral tests and every finite collection of
  directions r in the feature space, some symmetric indefinite matrix H
  has nonnegative diagonal entries, phi(n)^T H phi(n)>=0 on all tested
  numerals, r^T H r>=0 on all tested directions, and
  L(n)+phi(n)^T H phi(n) constant for every n. Thus these finite
  conditions and weak edge comparisons do not imply positive
  semidefiniteness or certify uniform properness.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T18:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/weak_proper_interpretations/L8286_finite_psd_direction_counterexample

[[theory/models_computation/weak_proper_interpretations/_index|..]]

***

Write phi=(1,psi) and L=a dot psi. Then

    H_C = [[C,-a^T/2],[-a/2,0]]

gives W(n)=C identically. Its quadratic value C-L is nonnegative on any
fixed finite numeral set when C is large. For every tested direction
r=(r0,r'), its quadratic value is C r0^2-r0(a dot r'). If r0=0 this
is zero; otherwise a sufficiently large common C makes it nonnegative
for all finitely many tested directions. Yet H_C is indefinite when a!=0.
This is an exact counterexample to finite-direction completion, not a
numerical solver failure.

A nonzero entry of a gives a negative principal two-by-two determinant,
so H_C is indefinite. Choose C>=0 and C>=L(n) for all tested n, and
C>=(a dot r')/r0 for each tested direction with r0!=0. Directions with
r0=0 give zero. These finitely many lower bounds prove the assertions.

This exposed exact counterexample needs no numerical computation.
Author-recorded, tier 0. [[theory/models_computation/weak_proper_interpretations/L8285_period_three_covariance_obstruction/_index|The covariance obstruction]] uses
the full positive semidefinite condition to force vanishing odd drift;
more finite directional samples would not supply that condition.

## Roadmap

The stated counterexample to finite-direction positive-semidefinite completion is closed at author standing (tier 0; no independent review or Lean formalization). Extending [[theory/models_computation/weak_proper_interpretations/L8285_period_three_covariance_obstruction/_index|the covariance obstruction]] to nonquadratic readouts remains open.
