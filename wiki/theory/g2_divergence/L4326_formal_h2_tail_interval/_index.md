---
name: theory/g2_divergence/L4326_formal_h2_tail_interval
title: An interval of real tails at bounded-depth formal pd times
desc: |
  An interval of real tails at bounded-depth formal pd times.
tags: []
sources: []
id: L4326
statement: |
  For formal branch tapes formed by arbitrary infinite concatenation of
  A=110 and B=1110, every block start is globally pd with depth two or three,
  and the homogeneous multiplier has uniform positive exponential growth.
  The convergent real tail S_t=sum over u>=t with b_u=1 of
  2^(u-t)/3^(O_(u+1)-O_t) takes every value in I=[19/11,5] at a block start.
  There is one such tape whose block-start tail sums visit every nonempty
  relative open subset of I cofinally. Consequently no fixed proper closed
  subset of the fractional-part circle contains all sufficiently late such
  tails for every tape in this formal class. No positive-integer realization
  of these tapes is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T02:10:56Z
---

# An interval of real tails at bounded-depth formal pd times

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4326_formal_h2_tail_interval/_proof|_proof]]: An interval of real tails at bounded-depth formal pd times.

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
