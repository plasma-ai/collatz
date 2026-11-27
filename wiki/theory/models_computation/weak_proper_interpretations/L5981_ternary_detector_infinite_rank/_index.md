---
name: theory/models_computation/weak_proper_interpretations/L5981_ternary_detector_infinite_rank
desc: "Exact ternary-valuation compression has infinite binary linear rank, including over signed real or algebraic matrices."
tags: []
sources: []
id: L5981
statement: |
  Fix 0<lambda<3 and let F_lambda(n)=(n+1)*(lambda/3)^v_3(n+1)
  on positive integers. The functions n->F_lambda(2^e*n), e>=0,
  are linearly independent over the reals in every finite selection.
  Consequently F_lambda on canonical binary tails is not a finite
  real linear recognizable series. In particular it is not exactly
  realizable by signed algebraic matrices or by a polynomial readout
  of a finite linear state.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:00:00Z
updated: 2026-10-27T09:20:33Z
---

# theory/models_computation/weak_proper_interpretations/L5981_ternary_detector_infinite_rank

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5981_ternary_detector_infinite_rank/_proof|_proof]]: Distinct ternary residue roots isolate every binary zero-suffix function.

[[theory/models_computation/weak_proper_interpretations/L5981_ternary_detector_infinite_rank/evidence/_index|evidence/]]: Exact finite-difference isolators for ternary detector kernel functions in dimensions 2,4,8 and 12.

***

## Meaning

The [proof](_proof.md) isolates each zero-suffix function by finite
differences at distinct ordinary integer 3-adic residue classes. It rules
out exact finite linear encoding of this particular detector, including
polynomial readouts after their finite tensor lift. It says nothing about
a general nonlinear readout storing the integer itself or another signed
series with different values.

For 1<lambda<=2 the detector is proper and has an exact odd-step
contraction. Its parity-closure failures motivate
[[theory/models_computation/weak_proper_interpretations/L5349_dyadic_ternary_envelope_obstruction/_index|the discounted dyadic envelope obstruction]], which uses
a different argument and does not depend on the rank theorem.
The [[research/models_computation/weak_proper_interpretations/arithmetic_compression|arithmetic construction]] retains
the precise gap between these identities and a full weak value.

## Standing and verification

Author-recorded, tier 0. The proof has no independent whole-statement
examination. The finite evidence checks specified identities and interfaces;
it does not certify the universal asymptotic argument or orbit boundedness.
Its checks remain active under `python -O`.

Run `uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5981_ternary_detector_infinite_rank/evidence/main.py`
from the repository root. The checker reconstructs isolating differences
for dimensions 2, 4, 8 and 12 with exact rational arithmetic.

## Roadmap

The rank obstruction has an author proof. General signed readouts remain
outside its scope.
