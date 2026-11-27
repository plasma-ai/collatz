---
name: theory/g2_divergence/L4324_moving_exit_square_content
title: Odd suffixes and content of moving exit squares
desc: |
  Odd suffixes and content of moving exit squares.
tags: []
sources: []
id: L4324
statement: |
  Let z>=2 be one ordinary positive ternary source, with shifted branches
  3z/2 on even values and (z+1)/2 on odd values. At a time T immediately
  after a nonempty one-run, put a=3^O_T, b=E_T-2^T, n=az+b,
  q=odd(z_T-1). Then gcd(a,b)=gcd(a,q)=1 and n=2^T*(z_T-1).
  For any integer delta, let T_delta=(a^2*z+2ab-delta,b^2+delta*z)
  and g be the gcd of its two coefficients. This row evaluates to n^2!=0,
  odd(g) divides gcd(q,a^2*z+delta)^2, and
  Q(T_delta)<=z*(gcd(q,a^2*z+delta)/q)^2, using the full primitive height.
  If the orbit diverges, q tends to infinity along such exit times;
  consequently Q(a,b)<=z/q tends to zero and Q(T_0) tends to zero.
  No corresponding decay is asserted for arbitrary delta depending on T.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T02:10:56Z
---

# Odd suffixes and content of moving exit squares

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4324_moving_exit_square_content/_proof|_proof]]: Odd suffixes and content of moving exit squares.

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
