---
name: theory/models_computation/L11240_homogeneous_source_images
title: "Homogeneous contacts retain every rational source polynomial"
desc: "An invertible leading Hankel block gives full source-polynomial image at contact dJ on J+2 endpoint variables, with a sharp contact cap."
tags: []
sources: []
id: "L11240"
statement: "Let J,d>=1, D=J+1, K=dJ, and let e_0,...,e_(D+K-1) be rational numbers with H_J=(e_(i+j))_(0<=i,j<=J) invertible. Let p,q,R be nonzero rational numbers, and define Y_0(X)=X and qY_(i+1)(X)=pY_i(X)+R e_i. For any extensions phi_i(z)=sum_(k>=0)e_(i+k)z^k, the rational homogeneous degree-d forms Q in D+1 variables satisfying ord_z Q(phi_0,...,phi_D)>=K restrict onto every polynomial in Q[X] of degree at most d. The K contact-coefficient rows and the d+1 source-polynomial coefficient rows are jointly independent. The contact cap is sharp uniformly: for the periodic binary word (0^J 1), contact dJ+1 does not have full source-polynomial image when p=243,q=128,R=115."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:31:27Z
---

# Homogeneous contacts retain every rational source polynomial

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11240_homogeneous_source_images/_proof|_proof]]: Transversality gives two independent linear source coordinates; products retain their full image and jet interpolation gives the contact rank.

[[theory/models_computation/L11240_homogeneous_source_images/evidence/_index|evidence/]]: 2326 guarded rank checks, eight complete native source prices and four sharp-cap failures, all recomputed with exact integers.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) uses finite
linear algebra and products of linear contacts. The
[evidence](evidence/_index.md) checks exact ranks, complete finite native
sources, primitive affine prices and the sharpness examples. No independent
examination or Lean proof is held.

The conclusion includes both affine source coordinates, hence nonzero
evaluation at any prescribed rational source. It supplies rational
survival, not an affordable integer vector. Clearing denominators can
increase height; a nonzero affine polynomial can vanish at the actual
source. The word length D+K retains every coefficient and endpoint used
by the finite contact identity.

[[theory/models_computation/L11241_integral_quadratic_source_quotient/_index|L11241 supplies an integral quadratic reduction and pays its source size]].
That reduction keeps the useful integer-height question separate from
the full rational image proved here.

**How to verify.** Run
`uv run --no-sync python wiki/theory/models_computation/L11240_homogeneous_source_images/evidence/main.py`.

## Roadmap

The finite rank statement is proved at author standing. The
[[research/models_computation/source_arithmetic_tools/logarithms/homogeneous_contacts|homogeneous contact sketch]]
acquires cofinal Hankel blocks conditionally on one infinite native path,
but still needs a useful integer-height bound at those blocks. No
termination or whole-conjecture conclusion follows from rational rank.
