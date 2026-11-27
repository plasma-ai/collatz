---
name: theory/g2_divergence/L4005_stage_resultant_content_bound
title: A resultant bound for residual numerical stage content
desc: |
  A formal factor and an exact resultant divisor bound the remaining numerical content in a fixed-level two-map alphabet.
tags: []
sources: []
id: L4005
statement: |
  For the two equal-length, equal-odd-count stage maps at fixed D>=8
  defined in the proof, put q=3^o>p=2^L and Delta=E1-E0
  =-2^(2D+2)3^(4D+6). For any binary k-stage word with k>=1 let
  S=1+T+...+T^(k-1), P=sum epsilon_i T^(k-1-i),
  G=gcd(S,P) monic, Q=S/G, R=P/G, d=deg(G), n=k-1-d.
  With the homogeneous evaluations and degree padding specified in the
  proof, its local content g satisfies G_h(q,p)|g and
  g/G_h(q,p) divides gcd(q-p,E0 Q(1)+Delta R(1))*abs(Res(Q,R)).
  The resultant is interpreted as one if Q=1, is at most k^n, and
  g/G_h(q,p)<=(q-p)k^n. At the original seed this is exactly the
  content coprime to three. On one slow level k<=2m+1,D=m+8,
  log2(g/G_h)=O(m log m), without a bound on G_h or cross-level words.
status: proved
tier: 0
depends_on: [L4000]
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:23:42Z
---

# A resultant bound for residual numerical stage content

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4005_stage_resultant_content_bound/_proof|_proof]]: Complete author-recorded proof of L4005, with its precise scope.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No
independent examination or Lean warrant is claimed. L528 remains open.

The bound retains partial numerical divisors and their prime-power multiplicities. It is sign-free algebra and gives no positive-integer occurrence statement.

The [proof](_proof.md) states all conventions and deductions. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/evidence/_index|shared evidence checks the exact witnesses and declared finite reductions]].
Its finite trajectory tests are not an asymptotic theorem.

**Dependency roles.**

- [[theory/g2_divergence/L4000_complete_seed_pullback/_index|L4000]] identifies local content as the full original-prefix content coprime to three.

## Roadmap

The stated proposition is closed at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/_index|remaining content-to-occurrence problem]] asks for
coverage of one fixed positive integer history, beyond the specified forms
and formal tape classes.
