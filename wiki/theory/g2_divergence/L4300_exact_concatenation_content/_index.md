---
name: theory/g2_divergence/L4300_exact_concatenation_content
title: Exact all-prime content under concatenation
desc: |
  A unimodular coordinate gives exact concatenation content at every prime, separating inherited factors from new determinant divisors.
tags: []
sources: []
id: L4300
statement: |
  For nonempty binary words u,v each containing a one, use the shifted
  3x+1 data a_w=3^O_w, b_w=2^L_w, e_w=E(w), A_w=a_w-b_w,
  g_w=gcd(A_w,e_w), (k_w,n_w)=(A_w,e_w)/g_w. Set
  d=gcd(g_u,g_v), U=g_u/d, V=g_v/d, D=k_u n_v-n_u k_v.
  Choose alpha k_u+beta n_u=1, put r=alpha k_v+beta n_v and
  X=a_v U+b_u V r. Then g_uv=d gcd(X,D), and g_uv/d is coprime
  to UV. If D is nonzero then g_uv/d divides abs(D). For u^i v^j,
  i,j>=1, the primitive determinant D is unchanged; the inherited
  content is gcd(g_u S_i(a_u,b_u),g_v S_j(a_v,b_v)), where
  S_i(a,b)=(a^i-b^i)/(a-b). No bound on that inherited content is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T11:47:25Z
updated: 2026-10-26T11:47:25Z
---

# Exact all-prime content under concatenation

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4300_exact_concatenation_content/_proof|_proof]]: Author-recorded proof of L4300, including its hypotheses and scope.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is claimed. L528 remains open.

This calculation removes the exception for common-multiplier primes.
It separates inherited content from new determinant divisors, with prime-power
multiplicities retained. It is not a uniform small-content estimate and has no
integer occurrence hypothesis.

The [[theory/g2_divergence/L4005_stage_resultant_content_bound/_index|fixed-level resultant estimate]]
is contextual: its specialized stage ring differs from the unrestricted word
algebra here. [[theory/g2_divergence/L4301_bivariate_word_content/_index|The bivariate formal gcd]]
separates formal factors from the numerical content computed by this claim.

The [proof](_proof.md) gives the complete argument. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/evidence/_index|shared exact evidence]] tests the specified finite cases and controls; it does not certify an infinite conclusion by sampling.

## Roadmap

The stated proposition is closed at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/_index|The remaining occurrence problem]] concerns one fixed positive integer history.
