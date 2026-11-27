---
name: theory/g2_divergence/L4319_odd_completion_cost
title: Odd completion is charged in the original fork rows
desc: |
  A surviving odd factor of alpha forces a congruence on the full three-row weights, while its zero class has an explicit inherited coefficient norm.
tags: []
sources: []
id: L4319
statement: |
  Let z>=1, alpha!=0 and kappa!=0 be integers. Let K=kappa(1,-z),
  F=K+alpha*H_1, and G=B*K+alpha*H_2 be integer rows, with integer
  rows H_1,H_2 and integer B>=1. Put A=odd(alpha), mu=A/gcd(A,kappa).
  For integers u,v,t let J=u*F+v*G+t*K have nonzero evaluation J(z),
  full content c, and Gamma=u+B*v+t. Then
  mu/gcd(mu,Gamma) divides odd(J(z)/c). If
  Q(J)=2^v2(J(z)/c)/(||J||_1/c), then Q(J)<=z*gcd(mu,Gamma)/mu.
  At raw cost |u|+|v|+|t|<=C with Gamma!=0, this gives
  Q(J)<=z*min(1,C*B/mu); a pure-power primitive evaluation requires
  mu|Gamma and C>=ceil(mu/B). For Gamma=0, the actual inherited cost
  is |u|+|v|+|u+B*v| and J=alpha*(u*H_1+v*H_2).
status: proved
tier: 0
depends_on: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-27T00:10:49Z
---

# Odd completion is charged in the original fork rows

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4319_odd_completion_cost/_proof|_proof]]: A surviving odd factor of alpha forces a congruence on the full three-row weights, while its zero class has an explicit inherited coefficient norm.

***

**Standing.** Author-recorded proof, tier 0. The complete argument is
in [the proof](_proof.md); no independent verification is asserted.

The surviving odd cofactor imposes a necessary congruence on the original
weights. Its zero class retains an explicit three-term coefficient norm.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/_index|The costed-completion research sketch]] explains its
role and the remaining same-history height gap toward L528.

## Roadmap

The stated proposition is closed at author standing. It does not establish
the divergent-history selector; that obligation remains in the research sketch.
