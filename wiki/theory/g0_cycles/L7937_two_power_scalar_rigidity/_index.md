---
name: theory/g0_cycles/L7937_two_power_scalar_rigidity
desc: "A nonconstant height set permits a nondyadic two-power dilation only at heights zero and one."
tags: []
sources: []
id: L7937
statement: |
  Let H be a finite nonconstant set of nonnegative integers, and b a
  positive integer. Suppose for every h in H there are nonnegative
  integers q,r such that b(1+2^h)=2^q+2^r. Then either b is a power
  of two, or H={0,1} and b=3*2^s for some integer s>=0. Both cases
  occur. For b=2^s every permitted q,r is at least s, so dividing
  a two-row literal split by 2^s gives an unscaled split.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T16:58:29Z
updated: 2026-10-28T16:59:30Z
---

# theory/g0_cycles/L7937_two_power_scalar_rigidity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7937_two_power_scalar_rigidity/_proof|_proof]]: A nonconstant height set permits a nondyadic two-power dilation only at heights zero and one.

***

This is a complete restriction on the scalar repair, including its
exception. The finite checks exercise the exception and dyadic branch;
the proof gives the unbounded statement.

**How to verify.** Read the [proof](_proof.md) and run the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns/evidence/_index|exact executable evidence]].

**Standing.** Complete author-recorded argument and exact finite checks, tier 0; no independent review. The scoped ordinary unit supplier remains open.

## Roadmap

The stated result has no remaining proof obligation. The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns/_index|joint-return construction]] still needs a source-conditioned ordinary unit target; this result settles only the displayed repair or relaxation.
