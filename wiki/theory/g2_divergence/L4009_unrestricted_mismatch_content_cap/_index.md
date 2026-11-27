---
name: theory/g2_divergence/L4009_unrestricted_mismatch_content_cap
title: Canonical mismatch alone does not bound prefix content by nine
desc: |
  A terminal-bit mismatch leaves unbounded prefix powers of three outside the depth-two-or-three class.
tags: []
sources: []
id: L4009
statement: |
  For every nonempty binary prefix and period having at least one odd
  bit, if their terminal bits differ, the complete-prefix content is at
  most nine times the local period content.
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:23:42Z
---

# Canonical mismatch alone does not bound prefix content by nine

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4009_unrestricted_mismatch_content_cap/_refutation|_refutation]]: Complete author-recorded refutation of L4009, with its precise scope.

***

**Standing.** Author-recorded refutation by Plasma AI, tier 0. No
independent examination or Lean warrant is claimed. L528 remains open.

The prefix 1^r and period 1 0^(2*3^(r-1)) have local content one and full content 3^r. The P5-only mismatch bound is unaffected.

The [refutation](_refutation.md) states all conventions and deductions. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/evidence/_index|shared evidence checks the exact witnesses and declared finite reductions]].
Its finite trajectory tests are not an asymptotic theorem.

## Roadmap

The stated proposition is closed at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/_index|remaining content-to-occurrence problem]] asks for
coverage of one fixed positive integer history, beyond the specified forms
and formal tape classes.
