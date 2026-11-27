---
name: theory/g2_divergence/L4318_three_row_all_scalar_cost
title: Exact raw cost over every scalar of a primitive direction
desc: |
  A rank-two preimage lattice gives an exact three-row representation cost, including arbitrarily large output scalars, by Gauss reduction and a finite convex search.
tags: []
sources: []
id: L4318
statement: |
  Let z be an integer, let F=(A_1,B_1), G=(A_2,B_2) be independent integer
  rows and K=kappa(1,-z) with kappa!=0. Put e_i=A_i*z+B_i,
  E=gcd(e_1,e_2)>0, a=e_1/E, b=e_2/E, choose u*a+v*b=1,
  lambda=det(F,G)/E, A_0=u*A_1+v*A_2, and d=gcd(lambda,kappa).
  For a primitive integer f=(a_f,b_f) with e=a_f*z+b_f!=0,
  the least positive s with s*f in the row image is
  s=E*d/gcd(d*e,E*a_f-A_0*e). Choose x*lambda+y*kappa=d,
  k=s*e/E, h=(s*a_f-A_0*k)/d, and
  P=(x*h*b+k*u,-x*h*a+k*v,y*h), Q=(-kappa*b/d,kappa*a/d,lambda/d).
  All raw coefficient vectors producing a nonzero multiple of f are exactly
  m*P+n*Q with m,n integers and m!=0. Their least l1 cost is obtained
  by Gauss-reducing this two-dimensional lattice in R^3, checking at most
  five values of the second reduced coordinate, and checking the integer
  neighbors of the l1 breakpoints in the first coordinate with m=0 excluded.
  No bound on the output scalar is needed. Restricting to the least scalar
  can give a strictly larger cost.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-27T00:10:49Z
---

# Exact raw cost over every scalar of a primitive direction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4318_three_row_all_scalar_cost/_proof|_proof]]: A rank-two preimage lattice gives an exact three-row representation cost, including arbitrarily large output scalars, by Gauss reduction and a finite convex search.

***

**Standing.** Author-recorded proof, tier 0. The complete argument is
in [the proof](_proof.md); no independent verification is asserted.

The minimization includes every output scalar. Restricting to the least
image scalar can miss the cheapest representation by a large factor.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/_index|The costed-completion research sketch]] explains its
role and the remaining same-history height gap toward L528.

## Roadmap

The stated proposition is closed at author standing. It does not establish
the divergent-history selector; that obligation remains in the research sketch.
