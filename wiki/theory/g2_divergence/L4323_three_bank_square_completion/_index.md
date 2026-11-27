---
name: theory/g2_divergence/L4323_three_bank_square_completion
title: Three-bank square completion with full coefficient costs
desc: |
  Three-bank square completion with full coefficient costs.
tags: []
sources: []
id: L4323
statement: |
  For the positive source z=704, take the genuine canonical banks
  (d;a,b,c)=(1;13,22,46),(2;12,37,41),(2;21,37,41). All six return-word
  contents are one. On their common 53-bit source cylinder, their
  denormalized first-failure rows barF_i(X)=g_i(X)F_i(X) have quadratic
  evaluations spanning Q[X] of degree at most two. Together with a genuine
  zero row they span all affine-polynomial row pairs over Q. Explicit integer
  weights, with all factors g_i charged, realize a row with evaluation
  c*(aX+b)^2 and formal component gcd one, where
  (a,b)=(450283905890997363,305745598753522624). Genuine zero-row additions
  give exactly c_raw*T_delta for every delta=0 mod 236196, where
  T_delta=(a^2X+2ab-delta,b^2+delta X). At source 704 an explicit full
  odd completion has primitive row (460963854628447055089710263067,-4622912),
  value 2^108 and the raw coefficient cost displayed in the proof.
  On the convergent positive lift family of L4320 all three banks remain
  globally pd; the displayed T_0 realization has a uniform finite raw cost
  and Q(T_0)/z tends to one. The source varies in that limit.
status: proved
tier: 0
depends_on: [L4316, L4320, L4321]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T02:10:56Z
---

# Three-bank square completion with full coefficient costs

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4323_three_bank_square_completion/_proof|_proof]]: Three-bank square completion with full coefficient costs.

***

**Standing.** Author-recorded complete argument, tier 0. No independent
review, grading or Lean verification is asserted. The exact hypotheses and
conclusions are those in the statement and [the proof](_proof.md).

**Dependency roles.**
[[theory/g2_divergence/L4316_two_failure_fork_precision/_index|L4316 defines
the genuine first-failure and zero rows]];
[[theory/g2_divergence/L4320_positive_lift_cost_threshold/_index|L4320 supplies
the compact integral lift family]]; [[theory/g2_divergence/L4321_joint_zero_completion/_index|L4321 supplies the charged zero-row completion equation]].

**How to verify.** Read the proof and run the command documented by
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/evidence/_index|the shared exact evidence]]. Its checks are finite;
the asymptotic conclusions use the displayed mathematical arguments.

## Roadmap

This statement is closed at author standing. It does not prove L528.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/_index|The joint-bank sketch identifies the remaining fixed-source
occurrence and height obligation]].
