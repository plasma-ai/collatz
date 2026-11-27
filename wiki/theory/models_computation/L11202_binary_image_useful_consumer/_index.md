---
name: theory/models_computation/L11202_binary_image_useful_consumer
title: "A fully refunded binary-lattice consumer"
desc: "Gauss reduction gives a guarded primitive source pair in terms of the first minimum; unbounded first minimum is exactly irrationality."
tags: []
sources: []
id: L11202
statement: |
  Let xi be in Z_2 and L_kappa={(a,b) in Z^2: a*xi+b=0 mod 2^kappa},
  for integers kappa>=1. Put ell=lambda_1(L_kappa) in Euclidean norm.
  There is a primitive pair (a,b) with 3 dividing a and 3 not dividing b,
  and an integer K>=0 with v2(a*xi+b)>=K, such that
  K-log2 max(|a|,|b|)>=log2 ell-log2(4/sqrt(3)).
  If these lattices are odd-saturated corrected images as in L11201,
  the pair has an explicit complete integral kernel lift after its full
  individual pair-content refund. For any fixed positive integer M,
  unbounded ell along cofinal kappa eventually pays log2(M+1), and
  therefore excludes xi=M through a nonzero ordinary integer value.
  Moreover ell tends to infinity if and only if xi is irrational over Q.
  The source-specific unboundedness premise is not asserted.
status: proved
tier: 0
depends_on: [L11201]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T20:07:08Z
---

# A fully refunded binary-lattice consumer

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11202_binary_image_useful_consumer/_proof|_proof]]: Gauss reduction gives a guarded primitive source pair in terms of the first minimum; unbounded first minimum is exactly irrationality.

***

**Standing.** Author-recorded, tier 0; no independent whole-statement review.

The [proof](_proof.md) uses a two-dimensional reduced basis and a ternary
nonvanishing guard. [[theory/models_computation/L11201_left_image_odd_saturation/_index|The explicit odd-saturation lift]]
connects this generic lattice calculation to the complete corrected
source image, with its full original-pair refund.

For a general image centered at rho, replace kappa by its actual contact
sigma=min(kappa,v2(xi+rho)) in the value bound; the displayed margin
then loses kappa-sigma. This is essential for right-pivot images.

## Roadmap

The conditional consumer is proved. Irrationality of the actual complete
Thue value is open; no strict comparison with a broader uniform theorem
is asserted. The [[research/models_computation/source_arithmetic_tools/mahler/refunded_images|boundary recursion and controls]]
state what additional arithmetic is missing.
