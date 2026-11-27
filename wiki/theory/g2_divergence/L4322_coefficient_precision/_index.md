---
name: theory/g2_divergence/L4322_coefficient_precision
title: Coefficient precision at a fixed integer bank
desc: |
  Coefficient precision at a fixed integer bank.
tags: []
sources: []
id: L4322
statement: |
  Let F,G be integer rows evaluated at one integer z>=2. Suppose
  E=gcd(F(z),G(z))>0 and lambda=det(F,G)/E is odd. Put
  a=F(z)/E, b=G(z)/E, choose u0*a+v0*b=1, and set A0=u0*F_A+v0*G_A.
  For each j>=1, the weights u_j=2^j*u0+b and v_j=2^j*v0-a give
  J_j(z)=2^j*E and (J_j)_A=2^j*A0+lambda, so the full content is odd
  and the primitive dyadic precision is exactly v2(E)+j. Its odd content
  divides odd(E), and its full primitive ratio Q is bounded as j varies.
  The genuine source-704 bank d=1, starts(13,22,46), has
  E=21522702619203600384 and lambda=-13051712542780163277.
  This precision increase requires no new return or change of source.
status: proved
tier: 0
depends_on: [L4316]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T02:10:56Z
---

# Coefficient precision at a fixed integer bank

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4322_coefficient_precision/_proof|_proof]]: Coefficient precision at a fixed integer bank.

***

**Standing.** Author-recorded complete argument, tier 0. No independent
review, grading or Lean verification is asserted. The exact hypotheses and
conclusions are those in the statement and [the proof](_proof.md).

**Dependency roles.** The finite example uses
[[theory/g2_divergence/L4316_two_failure_fork_precision/_index|L4316's
two genuine failure rows]]. The quantified row identity is proved directly.

**How to verify.** Read the proof and run the command documented by
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/evidence/_index|the shared exact evidence]]. Its checks are finite;
the asymptotic conclusions use the displayed mathematical arguments.

## Roadmap

This statement is closed at author standing. It does not prove L528.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/_index|The joint-bank sketch identifies the remaining fixed-source
occurrence and height obligation]].
