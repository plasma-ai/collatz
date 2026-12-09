---
name: theory/models_computation/weak_proper_interpretations/L8285_period_three_covariance_obstruction
desc: "An exact 34-edge covariance certificate excludes quadratic length-plus-state values with F^4=F and an odd translation."
tags: []
sources: []
id: L8285
statement: |
  Let z(1)=s, z(2m)=Fz(m)+c and z(2m+1)=z(m)+v in any
  finite-dimensional real Euclidean space. If F^4=F, the readout
  W(n)=floor(log_2 n)+||z(n)||^2 cannot be weak on every shortcut
  Collatz edge n>=2. In the ten-coordinate period-three feature
  representation in the proof, the retained 34 positive rational edge
  weights have zero first moment and second moment e_t e_t^T;
  therefore weakness forces ||v||^2=0.
status: proved
tier: 0
depends_on: ["L8283"]
created: 2026-10-27T18:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/weak_proper_interpretations/L8285_period_three_covariance_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8285_period_three_covariance_obstruction/_proof|_proof]]: A universal feature map and a positive exact covariance witness force zero odd drift.

[[theory/models_computation/weak_proper_interpretations/L8285_period_three_covariance_obstruction/evidence/_index|evidence/]]: Solver-free exact replay with finite coverage and explicit mathematical limits.

***

The [proof](_proof.md) expands every actual state linearly in ten digit
statistics. The exact witness in `evidence/assets/phase3_certificate.json`
sums native edge inequalities to -||v||^2>=0.
[[theory/models_computation/weak_proper_interpretations/L8283_translation_drift_obstruction/_index|The bounded odd-power obstruction]] then excludes v=0.
The witness was found by numerical linear search and rational reconstruction;
the [checker](evidence/_index.md) uses neither solver nor discovery log.

Author-recorded, tier 0. Every native edge, positive weight, moment entry
and length balance is checked exactly. The all-n feature grouping is proved
separately and tested in a rational quotient ring on a finite window.
No independent whole-claim review is retained. Arbitrary nonquadratic
readouts of the same feature state are not excluded.

## Roadmap

The stated 34-edge covariance obstruction for quadratic length-plus-state values with $F^4 = F$ is closed at author standing (tier 0; no independent review or Lean formalization). Resolving arbitrary nonquadratic readouts of the same feature state remains open.
