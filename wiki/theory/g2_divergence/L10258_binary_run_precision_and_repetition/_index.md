---
name: theory/g2_divergence/L10258_binary_run_precision_and_repetition
title: Binary run precision, complete content and repeated directions
desc: |
  Binary run precision, complete content and repeated directions.
tags: []
sources: []
id: L10258
statement: |
  Under the one-source binary hypothesis and notation of L10257, every
  constant-symbol run is finite. If h_i is its remaining length including
  position i, then v2(D_i)=2+7(h_i-1), so nu_i=7(i+h_i)+3.
  After a symbol switch v3(D)=2, and at age a within that new run it is
  2+5a. For any admissible r, write D_i=2^v*3^w*u, gcd(u,6)=1,
  q=5i-r>0. The complete synchronized content is
  g_i,r=3^min(r,w)*gcd(u,230*3^q+c_i).
  While c_(i+1)=c_i, if r and r+5 are respectively admissible, the
  unreduced original triples (A,B,E) at (i+1,r+5) equal243 times those
  at (i,r). Their complete contents multiply by243; the fully primitive
  original pair, nonzero precision and quality are identical. At fixed i,
  varying r changes (A,B) only in the exact source-zero direction (1,-n).
  These identities do not exclude signed combinations or other constructions.
status: proved
tier: 0
depends_on: [L10257]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T18:06:11Z
---

# Binary run precision, complete content and repeated directions

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10258_binary_run_precision_and_repetition/_proof|_proof]]: Binary run precision, complete content and repeated directions with all hypotheses and limitations.

***

**Standing.** Author-recorded complete argument, tier 0. No independent
examination or Lean verification is asserted. The finite checks do not prove
an infinite height estimate or exclude a divergent orbit.

Read [[theory/g2_divergence/L10258_binary_run_precision_and_repetition/_proof|the complete argument]] and run
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/evidence/_index|the exact ordinary-source checks, including native controls]].

**Dependency roles.** [[theory/g2_divergence/L10257_synchronized_binary_paid_sections/_index|L10257 supplies the synchronized original coefficient formula and its complete primitive content]].

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/_index|The source-clock selection sketch]] retains the
remaining cofinal primitive-height obligation separately from this result.

## Roadmap

The stated result is complete at author standing. The linked sketch describes
the missing source-conditioned content and original-height estimate.
