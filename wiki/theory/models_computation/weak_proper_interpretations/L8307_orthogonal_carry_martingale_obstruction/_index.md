---
name: theory/models_computation/weak_proper_interpretations/L8307_orthogonal_carry_martingale_obstruction
desc: "Balanced native carry martingales and signed multiplication cycles exclude every finite-dimensional orthogonal affine quadratic format."
tags: []
sources: []
id: L8307
statement: |
  For every finite dimension d, real orthogonal d by d matrices R_0,R_1,
  seed s and translations c_0,c_1 in R^d, define z(1)=s and
  z(2m+b)=R_b z(m)+c_b for m>=1 and b in {0,1}. Then
  W(n)=floor(log_2 n)+||z(n)||^2 fails W(T(n))<=W(n) for some n>=3,
  where T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n.
status: proved
tier: 0
depends_on:
  - L8306
created: 2026-10-28T04:00:00Z
updated: 2026-10-28T04:03:29Z
---

# theory/models_computation/weak_proper_interpretations/L8307_orthogonal_carry_martingale_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8307_orthogonal_carry_martingale_obstruction/_proof|_proof]]: Initialized support in a balanced covariance channel makes every carry reward vanish; an odd signed cycle contradicts the required drift.

[[theory/models_computation/weak_proper_interpretations/L8307_orthogonal_carry_martingale_obstruction/evidence/_index|evidence/]]: Exact signed-cycle, carry-martingale and peripheral residue checks for the orthogonal exclusion.

***

The [proof](_proof.md) excludes orthogonal affine states in every finite
dimension, including pairs with a peripheral carry section. Centered native
carry rewards form a martingale. A weak interpretation would bound it above
on every path. A balanced covariance operator then forces every reached
reward to vanish, and signed multiplication-by-three cycles contradict the
nonzero odd drift required by the actual all-ones segments.

The proof consumes
[[theory/models_computation/weak_proper_interpretations/L8306_common_fixed_mean_drift/_index|the nonzero common-fixed-mean exclusion]]
only for that complementary case. Its zero-common-mean argument is derived
here without a carry contraction, a mixing assumption or a finite-group
hypothesis. The preserved-form PSD extension requires an invariant readout
kernel; arbitrary singular quadratic readouts are outside the statement.

Standing is author-recorded, tier 0. The covariance support lemma and the
signed-cycle argument have not received independent examination. The
[evidence](evidence/_index.md) checks the exact finite-numeral expansion,
martingale identities, and peripheral residue examples; finite checks do
not replace the written all-dimensional proof.

## Roadmap

The orthogonal exclusion has an author proof. The
[[research/models_computation/weak_proper_interpretations/signed_affine_construction|whole-target construction]]
still requires maps outside this class and all four actual comparison
invariant sets. No weak proper interpretation or proof of L529 is supplied.
