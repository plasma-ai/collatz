---
name: theory/models_computation/L11215_polynomial_degree_metric_certificates
title: "Finite integral-degree and actual-character certificates"
desc: "Exact odd-constant thresholds, complete polynomial images and actual half-character distance brackets retain every source price."
tags: []
sources: []
id: L11215
statement: |
  For the complete Thue polynomial modules of L11207, the least D
  admitting P_n(0) odd at (n,d,J)=(4,6,9),(5,8,16),(6,9,15),
  (7,11,18),(8,12,29) is respectively 12,20,34,44,58.
  At the degree immediately below each threshold the constant-term ideal
  has binary valuation one. At (8,13,17,61) it also has valuation one.
  For the six graded coefficient lattices M_D(s) from L11211, with actual
  character eta=X_n/2^s and epsilon=dist(eta/2,M_D(s)^*) in coefficient
  Euclidean norm, with the dual lattice in its real span and eta
  represented by its projected Riesz vector, the pairs (L,U)
  satisfying 2^(-L)<=epsilon<=2^(-U)
  are (1149,1148),(445,442),(356,354),(301,298),(258,257),(416,413),
  in L11211's case order. Every specialization-zero direction is retained.
  For (n,d,J,D)=(4,6,9,14),(5,8,13,21),(5,8,16,21),
  (6,9,14,31),(6,9,15,31), the complete normalized polynomial pair
  images have odd saturation L_kappa(xi) with kappa respectively
  2274,3961,4889,4796,5129. Each has two explicitly liftable primitive
  pairs with (K,bit height) respectively
  ((2276,1136),(2274,1138)), ((3960,1980),(3962,1981)),
  ((4889,2444),(4890,2446)), ((4797,2398),(4796,2399)),
  ((5129,2564),(5127,2563)). Every displayed pair has |a|>1;
  K=v2(a*xi+b) is exact after its entire denominator and pair gcd.
  The degree-34 lift seed gives an odd-constant relation with 32018
  coefficient bits and primitive (K,height)=(4954,36647).
  No uniform height, asymptotic balance or exact dual CVP optimum is asserted.
status: proved
tier: 0
depends_on: [L11207, L11208, L11211, L11212]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T01:15:37Z
---

# Finite integral-degree and actual-character certificates

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11215_polynomial_degree_metric_certificates/_proof|_proof]]: Exact odd-constant thresholds, complete polynomial images and actual half-character distance brackets retain every source price.

***

**Standing.** Author-recorded, tier 0; these are exact finite
certificates, not an independent review or an asymptotic theorem.

The [certificate argument](_proof.md) uses
[[theory/models_computation/L11207_polynomial_quadratic_kernel/_index|the coefficient equations and universal degree sum]],
[[theory/models_computation/L11208_polynomial_specialization/_index|the integral specialization-zero factor]],
[[theory/models_computation/L11211_finite_polynomial_useful_images/_index|the six original complete modules and useful grades]], and
[[theory/models_computation/L11212_quadratic_newton_pivots/_index|the broader exact useful-value predicate]].

**How to verify.** From the repository root run the three finite legs:

```sh
uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part polynomial_local
uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part polynomial_metrics
uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part polynomial_modules
```

The [[research/models_computation/source_arithmetic_tools/mahler/evidence/_index|evidence description]]
names the exact retained bases, half-character witnesses and lift seed.
Every metric and complete pair is reconstructed; no cached inverse or
success log supplies a premise.

## Roadmap

The finite certificates are complete. The
[[research/models_computation/source_arithmetic_tools/mahler/polynomial_pivots|uniform useful coefficient metric and source-line escape]]
remain open. The negative price of one direct lift does not bound the
minimum norm or the cheapest fully refunded image pair.
