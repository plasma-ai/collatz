---
name: theory/g2_divergence/L4317_fork_content_multiplicities
title: Complete near-cycle content multiplicities of a fork
desc: |
  The prime-to-2p content lies between an explicit near-cycle divisor and that divisor times the exit-difference gcd; a positive ternary example needs the surplus.
tags: []
sources: []
id: L4317
statement: |
  Let p be 3 or 5, z_(t+1)=p*z_t/2 for even z_t and (z_t+1)/2 for odd z_t,
  and 2^t H_t(Z)=p^O_t Z+E_t the affine prefix from one positive integer z_0.
  Let a<b<c and d>=0 have depth-one exits e_i=z_(i+d), with
  r=v2(e_a-e_b)=v2(e_a-e_c) and s=v2(e_b-e_c)>=r+2.
  Set M=c+1+d, delta_E=e_a-e_b, delta_O=p(e_b-e_c)/2,
  g=gcd(delta_E,delta_O), alpha=delta_O/g, beta=delta_E/g,
  U=2^M(H_(a+d)-H_(b+d)), V=2^M(H_(b+d+1)-H_(c+d+1)),
  and F=p*alpha*U-beta*V. For the two intervening words w_1,w_2,
  put g_w=gcd(2^|w|-p^ones(w),E_w). Write n* for the positive part
  of a nonzero integer coprime to 2p. If J=(gcd(beta,g_w1)*gcd(alpha,g_w2))*
  and G=content(F)*, then J divides G and G/J divides g*.
  For every prime ell not dividing 2p that divides beta,
  min(v_ell(content(F)),v_ell(beta))=min(v_ell(g_w1),v_ell(beta));
  the analogous statement holds for alpha and w_2. Removing the truncation
  and treating its right side as an upper bound is false, including for
  the globally pd bank z_0=5120,d=1,(a,b,c)=(8,18,48).
status: proved
tier: 0
depends_on: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-27T00:10:49Z
---

# Complete near-cycle content multiplicities of a fork

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4317_fork_content_multiplicities/_proof|_proof]]: The prime-to-2p content lies between an explicit near-cycle divisor and that divisor times the exit-difference gcd; a positive ternary example needs the surplus.

***

**Standing.** Author-recorded proof, tier 0. The complete argument is
in [the proof](_proof.md); no independent verification is asserted.

The bound retains surplus prime powers above the coefficient truncation.
The source-5120 example shows why those multiplicities cannot be omitted.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/_index|The costed-completion research sketch]] explains its
role and the remaining same-history height gap toward L528.

## Roadmap

The stated proposition is closed at author standing. It does not establish
the divergent-history selector; that obligation remains in the research sketch.
