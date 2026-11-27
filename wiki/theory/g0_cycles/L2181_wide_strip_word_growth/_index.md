---
name: theory/g0_cycles/L2181_wide_strip_word_growth
desc: >-
  L2181: An explicit block construction gives more than square-root-three exponential growth at strip width fourteen.
tags: []
sources: []
id: L2181
statement: >-
  Let theta=log_2(3), and let N_w(L) count words of L positive integer exponents whose walk t theta-sum_(i<t)e_i, 0<=t<=L, has range at most w. For every n>=1, N_14(13n)>=1287^n, and 1287^2>3^13. Thus the limsup exponential growth per letter of N_14 is greater than sqrt(3). This is a count of all strip words, not of integer-compatible periodic trajectories.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T22:12:40Z
---

# theory/g0_cycles/L2181_wide_strip_word_growth

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2181_wide_strip_word_growth/_proof|_proof]]: Complete author-recorded proof, with exact hypotheses, controls and limitations.

***

The [proof](_proof.md) gives the exact argument and its scope. This is an
author-recorded result, tier 0; it has no independent review or Lean warrant.
It supplies no whole-target solution of L526.

The [[research/g0_cycles/shared_integer_values/moment_closure/_index|moment-closure sketch]] states how this result changes
the attempted integer cycle replacement and what remains unproved.

**Evidence.** The proof is self-contained. The linked research page supplies
exact calibration controls and their rerunnable checks, without treating a
finite calibration as the proof of the quantified statement.

## Roadmap

The stated result is complete at author standing. The linked research sketch
retains the separate unit-specific recurrence or closed-return obligation.
