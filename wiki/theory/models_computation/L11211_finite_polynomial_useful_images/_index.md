---
name: theory/models_computation/L11211_finite_polynomial_useful_images
title: "Finite polynomial useful classes and complete image forms"
desc: "Six saturated coefficient modules retain exact local useful thresholds and fully priced source pairs at unchanged polynomial degrees."
tags: []
sources: []
id: L11211
statement: |
  For the complete Thue source and polynomial module M_D of L11207,
  the six cases (n,d,J,D)=(4,8,7,D), D=8,10,11,12,16, and (4,6,9,14)
  have saturated integral coefficient bases in the shared polynomial_manifest
  assets. For X_j(P)=2^(38d)*6561^D*z0^(-j)*P_j(q0), let M_D(s)
  require 2^s to divide every X_j, and require X_n/2^s odd in its useful class.
  The tuples (rank M_D, least useful s, log2[M_D:M_D(s)],
  coefficient-witness K, coefficient-witness bit height,
  image-witness K, image-witness bit height), in that order, are
  (5,156,391,2040,3014,2037,1278),
  (15,153,384,2041,2339,2037,1278),
  (20,153,384,2040,2261,2037,1278),
  (25,152,380,2041,2219,2037,1278),
  (45,152,380,2041,2230,2037,1278), and
  (17,76,114,2198,2426,2194,1485).
  Every retained witness is an integral formal kernel tuple, has actual
  primitive lambda_n odd, and gives a primitive complete source pair with
  |a|>1 and the stated exact K=v2(a*xi+b). The evaluated module ranks are
  five in the first five cases and three in the last. No optimum or uniform
  height bound is asserted.
status: proved
tier: 0
depends_on: [L11178, L11207, L11208, L13280]
created: 2026-10-29T00:00:00Z
updated: 2026-10-31T21:28:12Z
---

# Finite polynomial useful classes and complete image forms

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11211_finite_polynomial_useful_images/_proof|_proof]]: Six saturated coefficient modules retain exact local useful thresholds and fully priced source pairs at unchanged polynomial degrees.

***

**Standing.** Author-recorded, tier 0; no independent whole-statement review.

The [finite replay argument](_proof.md) uses
[[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|the complete source and useful conductor]],
[[theory/models_computation/L13280_quadratic_source_full_spark/_index|the integral local Cramer basis]],
[[theory/models_computation/L11207_polynomial_quadratic_kernel/_index|the polynomial coefficient equations]], and
[[theory/models_computation/L11208_polynomial_specialization/_index|the integral zero-evaluation quotient]].
All twelve forms retain their polynomial preimages and whole original pairs.
The losses for the selected coefficient witnesses are not shortest-vector
lower bounds. The positive image margins do not imply a uniform supplier.

**How to verify.** From the repository root run

```sh
uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part polynomial_images
```

## Roadmap

The finite bases, local thresholds and witnesses are complete. The
[[theory/models_computation/L11210_useful_polynomial_selection/_index|uniform useful coefficient selection]]
and every native transfer remain open.
