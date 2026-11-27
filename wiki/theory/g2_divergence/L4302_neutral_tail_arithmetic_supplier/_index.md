---
name: theory/g2_divergence/L4302_neutral_tail_arithmetic_supplier
title: A coherent arithmetic supplier with neutral zero tails
desc: |
  One coherent formal H2 tape has cofinal nonliteral arithmetic contacts paying the entire prefix, with unbounded primitive surplus.
tags: []
sources: []
id: L4302
statement: |
  In shifted 3x+1 coordinates z=x+1, the recursively specified
  neutral-zero-tail construction in the proof yields nested prefixes of
  one binary tape and its unique two-adic seed nu. All one-runs have length
  at most three, P_j=3^O_j/2^j tends to infinity, and sum_j 1/Y_j is finite,
  where Y_j is its real affine orbit from one. It has cofinal pairs t_i<s_i
  of pd times of depths two and zero, respectively. For the complete
  original-seed return forms of [t_i,s_i), the three-content exponent is
  O_(t_i), the common backward suffix has zero ones, the first forward
  mismatch is immediate, and the primitive nonzero evaluation at nu has
  exact precision M_i=s_i and surplus M_i-log2(h_i)>t_i-12. Consequently
  nu is irrational and no positive integer realizes this tape. Fillers
  can be chosen so its binary factor complexity satisfies p(4k)>=2^k
  for every k>=1. No occurrence on arbitrary integer H2 is asserted.
status: proved
tier: 0
depends_on: [L4000, L1019]
created: 2026-10-26T11:47:25Z
updated: 2026-10-26T11:47:25Z
---

# A coherent arithmetic supplier with neutral zero tails

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4302_neutral_tail_arithmetic_supplier/_proof|_proof]]: Author-recorded proof of L4302, including its hypotheses and scope.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is claimed. L528 remains open.

This is a supplier on one coherent formal history, with a proved full
prefix budget. The selected certificates have neither forward repetition nor
a matched odd suffix. They use arithmetic agreement modulo powers of three.
The free choice of future filler words is a restriction on the resulting
history, not a selection theorem for every integer orbit.

**Dependency roles.**

- [[theory/g2_divergence/L4000_complete_seed_pullback/_index|L4000 supplies complete original-seed content]], including the prefix powers of three.
- [[theory/g2_divergence/L1019_original_seed_periodic_certificates/_index|L1019 supplies parity-cylinder injectivity and exact first-mismatch precision]].

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/occurrence|finite positive fixtures]]
test literal occurrence and two actual shallow-pd pairs without claiming an
infinite positive realization.

The [proof](_proof.md) gives the complete argument. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/evidence/_index|shared exact evidence]] tests the specified finite cases and controls; it does not certify an infinite conclusion by sampling.

## Roadmap

The stated proposition is closed at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/_index|The remaining occurrence problem]] concerns one fixed positive integer history.
