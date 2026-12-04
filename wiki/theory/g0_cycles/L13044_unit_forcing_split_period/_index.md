---
name: theory/g0_cycles/L13044_unit_forcing_split_period
desc: "Repeating an ordinary source word creates no binary split with a new period."
tags: []
sources: []
id: L13044
statement: |
  Let e be a positive exponent word of length K and let positive odd
  integers x_i satisfy 2^e_i x_(i+1)=3x_i+1 cyclically. Extend e and x
  with period K. Suppose integer u_i and H_i in {0,1}, periodic with
  period nK for some n>=1, satisfy 0<=u_i<=x_i and
  2^e_i u_(i+1)=3u_i+H_i. Then u and H are already K-periodic.
  Consequently repeating e cannot supply a new binary split, including
  one satisfying the literal-height legality and minimum-anchor conditions.
  This does not exclude existing one-period splits, larger heights, or
  targets with different exponent counts.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T23:54:08Z
updated: 2026-12-04T02:12:50Z
---

# theory/g0_cycles/L13044_unit_forcing_split_period

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13044_unit_forcing_split_period/_proof|_proof]]: Strict integer order of the partial split map proves period collapse.

***

**Standing.** Complete author argument, tier 0; no independent review.
The [proof](_proof.md) uses integer order and the unit forcing.

The [[research/g0_cycles/source_context_carries/joint_profiles/_index|joint-profile
sketch]] explains why this blocks repeated-word amplification of its binary
selector without proving cycle exclusion.

**Evidence.** The complete finite controls and the forcing-seven example are
replayed by the [shared evidence](../../../research/g0_cycles/source_context_carries/joint_profiles/evidence/_index.md).

## Roadmap

The period claim is complete. The existence of a useful one-period ordinary
split remains open.
