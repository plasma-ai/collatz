---
name: theory/models_computation/weak_proper_interpretations/L8283_translation_drift_obstruction
desc: "A translation odd map cannot yield weak L+norm squared when the zero map is invertible on the drift cyclic space."
tags: []
sources: []
id: L8283
statement: |
  For the actual recursion z(1)=s, z(2m)=Fz(m)+c,
  z(2m+1)=z(m)+v in a finite-dimensional real Euclidean space,
  let K=span{F^j v:j>=0}. If F restricted to K is invertible, then
  W(n)=floor(log_2 n)+||z(n)||^2 is not weak on every shortcut Collatz
  edge n>=2. More generally, a bounded orbit of the actual initial
  state under the odd affine map excludes this readout format.
  The long-tail leading inequalities and even weakness alone are
  insufficient, as witnessed by F(a,b,c)=(a+c,-b+c,0), v=(0,0,1),
  s=0 and zero even translation: they hold but W(3)<W(5).
status: proved
tier: 0
lean: Collatz.L8283.claim
depends_on: []
created: 2026-10-27T18:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/weak_proper_interpretations/L8283_translation_drift_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8283_translation_drift_obstruction/_proof|_proof]]: Actual long-ones tails force a fixed drift, then a positive scalar cycle contradicts weakness.

[[theory/models_computation/weak_proper_interpretations/L8283_translation_drift_obstruction/evidence/_index|evidence/]]: Solver-free exact replay with finite coverage and explicit mathematical limits.

***

The [proof](_proof.md) uses actual long-ones tails and popcount identities.
Backward recurrences force Fv=v under the stated invertibility hypothesis.
A finite positive cycle of scalar inequalities then gives a contradiction.
The bounded-odd case is a separate finite-segment argument.

The singular boundary example satisfies the leading-tail inequalities,
an even invariant cone and properness, but fails the lower-order odd slack.
The declaration named in the `lean:` field, `Collatz.L8283.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained,
so the tier stays as recorded: author-recorded, tier 0. The
[evidence](evidence/_index.md) checks exact tail identities, the positive
cycle and this counterexample. No independent review or probabilistic counter
premise is used.

[[theory/models_computation/weak_proper_interpretations/L8284_finite_zero_period_transfer/_index|Finite-period transfer]] and
[[theory/models_computation/weak_proper_interpretations/L8285_period_three_covariance_obstruction/_index|the covariance certificate]] cover other specified singular
classes. Arbitrary singular zero maps remain outside these theorems.

## Roadmap

The stated translation odd-map obstruction and singular boundary example are closed at author standing (tier 0), with `Collatz.L8283.claim` landed in the Lean corpus.

- [ ] Independent adversarial verification (tier 1) or whole-statement fidelity audit with a non-author clean Lean gate (tier 2).
- [ ] Extend the obstruction beyond the singular classes of [[theory/models_computation/weak_proper_interpretations/L8284_finite_zero_period_transfer/_index|L8284]] and [[theory/models_computation/weak_proper_interpretations/L8285_period_three_covariance_obstruction/_index|L8285]] to arbitrary singular zero maps.
