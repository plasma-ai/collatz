---
name: theory/g2_divergence/L10257_synchronized_binary_paid_sections
title: Cofinal synchronized paid sections on the binary instance
desc: |
  Cofinal synchronized paid sections on the binary instance.
tags: []
sources: []
id: L10257
statement: |
  Suppose one positive ordinary integer n has an infinite shortcut parity
  concatenation of 1101110 and1110110, with 1 odd. Write
  X_i=T^(7i)(n),128X_(i+1)=243X_i+c_i,c_i in {251,287}, and
  D_i=X_(i+1)-X_i>0. Fix r>=1. For every sufficiently large i,
  q=5i-r>0, 1<=r<=floor((7i-3)/2), and 2*3^q>X_(i+1).
  The literal donor-2 top rows at donor clocks 2r-1 and2r+9 then have
  equal clearing clocks zero and yield, after a sign and binary factor,
  A=230*243^i+c_i*3^r, E=2^(7(i+1)+1)*D_i, B=E-nA.
  Their complete odd content is g=gcd(A,D_i); the shifted primitive
  original pair is (A/g,(E-(n+1)A)/g), nonzero at n+1, with precision
  nu=7(i+1)+1+v2(D_i)>=7(i+1)+3. It admits the explicit L4915
  odd-scalar paid first-failure lift at the actual right anchor 7(i+1).
  Its exact quality is 2^nu*g/(A+abs(E-(n+1)A)). No unbounded quality
  estimate or existence of such an infinite source is asserted.
status: proved
tier: 0
depends_on: [L4915]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T18:06:11Z
---

# Cofinal synchronized paid sections on the binary instance

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10257_synchronized_binary_paid_sections/_proof|_proof]]: Cofinal synchronized paid sections on the binary instance with all hypotheses and limitations.

***

**Standing.** Author-recorded complete argument, tier 0. No independent
examination or Lean verification is asserted. The finite checks do not prove
an infinite height estimate or exclude a divergent orbit.

Read [[theory/g2_divergence/L10257_synchronized_binary_paid_sections/_proof|the complete argument]] and run
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/evidence/_index|the exact ordinary-source checks, including native controls]].

**Dependency roles.** [[theory/g2_divergence/L4915_unweighted_actual_first_return_images/_index|L4915 supplies the actual odd-scalar first-return lift at the proved precision floor]].

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/_index|The source-clock selection sketch]] retains the
remaining cofinal primitive-height obligation separately from this result.

## Roadmap

The stated result is complete at author standing. The linked sketch describes
the missing source-conditioned content and original-height estimate.
