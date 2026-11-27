---
name: theory/g2_divergence/L4327_formal_no_h2_zero_liminf
title: Formal pd depths can escape with zero lower one-frequency
desc: |
  Formal pd depths can escape with zero lower one-frequency.
tags: []
sources: []
id: L4327
statement: |
  For a formal binary tape define d_t as the length of the one-run beginning
  at t and call t pd if 3d_t-2t is at least every future score.
  The tape concatenating 1^(j^2)0^(floor(3(j+1)^2/2)-j), j>=1, has all
  pd depths tending to infinity and one-frequency tending to 2/5.
  The tape with k_j=2^(2^j) and blocks 1^k_j 0^(3k_(j+1)/2-k_j) has
  all pd depths tending to infinity, lower one-frequency zero and upper
  one-frequency 2/5. Thus the absence of a cofinal bounded-depth pd
  subsequence alone does not force lower one-frequency at least 2/5.
  These are formal tapes, not divergent positive integer orbit examples.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T02:10:56Z
---

# Formal pd depths can escape with zero lower one-frequency

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4327_formal_no_h2_zero_liminf/_proof|_proof]]: Formal pd depths can escape with zero lower one-frequency.

***

**Standing.** Author-recorded complete argument, tier 0. No independent
review, grading or Lean verification is asserted. The exact hypotheses and
conclusions are those in the statement and [the proof](_proof.md).



**How to verify.** Read the proof and run the command documented by
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/evidence/_index|the shared exact evidence]]. Its checks are finite;
the asymptotic conclusions use the displayed mathematical arguments.

## Roadmap

This statement is closed at author standing. It does not prove L528.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/_index|The joint-bank sketch identifies the remaining fixed-source
occurrence and height obligation]].
