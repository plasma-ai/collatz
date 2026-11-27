---
name: theory/g2_divergence/L4321_joint_zero_completion
title: Joint odd completion with all raw zero-row costs
desc: |
  Joint odd completion with all raw zero-row costs.
tags: []
sources: []
id: L4321
statement: |
  Fix an integer z>=2, integer rows F1,F2 and nonzero integers kappa1,kappa2.
  Put Ki=kappai*(1,-z). For fixed u,v with e=uF1(z)+vF2(z)!=0, let
  A=uF1_A+vF2_A, q=odd(e), nu=v2(e), sigma=sign(e), k=gcd(kappa1,kappa2).
  A mixture J=uF1+vF2+t1K1+t2K2 has content gcd(A+t1*kappa1+t2*kappa2,e)
  and raw cost |u|+|v|+|t1|+|t2|. Pure-power primitive evaluation is possible
  exactly when d=gcd(q,k) divides A. Its leading coefficient divided by q
  ranges over a'=a0+(k/d)j with q*a0=A mod k, and its exact ratio is
  2^nu/(|a'|+|sigma*2^nu-z*a'|). Every raw lift is given by the Bezout
  formula in the proof. At a prime ell|q, writing n=vell(q), b=vell(k),
  a=vell(A), the mandatory residual exponent is n-a if a<min(n,b),
  and otherwise it can be zero, simultaneously at all such primes.
  The genuine source-704 banks in the proof have all four return-word
  contents one but a cost-22 mixture with primitive value 2^49.
  These assertions supply no cofinal height estimate on a divergent orbit.
status: proved
tier: 0
depends_on: [L4316]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T02:10:56Z
---

# Joint odd completion with all raw zero-row costs

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4321_joint_zero_completion/_proof|_proof]]: Joint odd completion with all raw zero-row costs.

***

**Standing.** Author-recorded complete argument, tier 0. No independent
review, grading or Lean verification is asserted. The exact hypotheses and
conclusions are those in the statement and [the proof](_proof.md).

**Dependency roles.**
[[theory/g2_divergence/L4316_two_failure_fork_precision/_index|L4316
identifies the genuine first-failure rows used in the finite examples]].
The general congruence argument is elementary integer arithmetic.

**How to verify.** Read the proof and run the command documented by
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/evidence/_index|the shared exact evidence]]. Its checks are finite;
the asymptotic conclusions use the displayed mathematical arguments.

## Roadmap

This statement is closed at author standing. It does not prove L528.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/_index|The joint-bank sketch identifies the remaining fixed-source
occurrence and height obligation]].
