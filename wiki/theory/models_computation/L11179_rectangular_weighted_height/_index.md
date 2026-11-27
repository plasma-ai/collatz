---
name: theory/models_computation/L11179_rectangular_weighted_height
title: "Uniform height of rectangular annihilators"
desc: "Saturated determinant volume supplies a short annihilator, including a short exact zero direction at the same leading price."
tags: []
sources: []
id: L11179
statement: |
  In L11178's source and kernel, write h=8log_2(3), w=h-10,
  A_n=n(n-1)(n-2)/6 and k=d+1-n. Uniformly over binary tapes,
  log_2 det(W Gamma) <= h[d*binom(n,2)-2A_n]
  +w*sum_(j=n..d)(binom(j,2)+Jj)
  +O(n(J+n+d)+n log(n+1)). For fixed c>1 and beta>=0, with
  d=c*n+O(1), J=beta*n+O(1), there is a nonzero lambda in Gamma
  with log_2 max_j|W_j lambda_j| <= H(c,beta)*n^2+O(n+log(n+1)),
  where H=h*(c/2-1/3)/(c-1)+w*((c^2+c+1)/6+beta*(c+1)/2).
  The constants are uniform over tapes for bounded rounding errors.
  For sufficiently large n there is also a nonzero lambda satisfying
  U=V=0 with the same leading height bound. Neither existence assertion
  requires lambda_n odd or a nonzero original-source form.
status: proved
tier: 0
depends_on: [L11178]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T06:25:38Z
---

# Uniform height of rectangular annihilators

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11179_rectangular_weighted_height/_proof|_proof]]: Integral minors, full determinantal content and weighted kernel covolume yield the uniform quadratic bound.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) consumes
[[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|L11178's source valuations and full-rank kernel]].
The determinant is Euclidean covolume in the kernel's own span.
The O-constants may depend on c,beta and fixed rounding bounds, not on
the binary tape or n.

**Significance.** Extra kernel directions remove the cubic height cost
of a square construction. The same leading bound supplies exact zero
forms. However,
[[theory/models_computation/L11183_common_root_height_contraction/_index|common-root contraction]]
shows that a shortest vector has a nonzero coefficient pair. The
bound still does not certify a nonzero value or the direction required by
[[theory/models_computation/L11182_quadratic_odd_coset_height/_index|the odd-coset height problem]].

**How to verify.** Read the determinant argument. The shared
[[research/models_computation/source_arithmetic_tools/mahler/evidence/_index|finite evidence]]
checks nonzero original forms and exact zero directions; it does not
establish the asymptotic estimate by sampling.

## Roadmap

The stated bound is closed at author standing. The
[[research/models_computation/source_arithmetic_tools/mahler/construction|source-specific inhomogeneous height problem]]
is separate and open.
