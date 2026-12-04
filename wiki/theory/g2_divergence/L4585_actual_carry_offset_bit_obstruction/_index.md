---
name: theory/g2_divergence/L4585_actual_carry_offset_bit_obstruction
title: "Local carry integration and a high-offset-bit obstruction"
desc: "An exact event sweep avoids the full period, while two actual offsets show that low offset bits alone do not determine short-window mass."
tags: []
sources: []
id: L4585
statement: |
  On an actual ternary clock sector let alpha_s=3^a_s/2^s,
  a_s=ceil(s log_3(2)-theta), for a nonempty finite support S of
  nonnegative integer indices and 0<theta<1. The six-code zero average
  on [K,K+U], with K an integer and U a positive integer, can be
  computed by an exact simultaneous-event sweep with O(|S|) live state
  and at most 2187|S|U+2|S| row events, independent of the full period.
  For S={0,1054}, alpha=(1,3^665/2^1054), U=1, the means at K=0
  and K=2^1053 are respectively greater than 49/50 and less than 1/50.
  Thus no function of only their lowest b offset bits, b<=1053,
  approximates both means with absolute error below 12/25.
  This is a width-one obstruction, not a counterexample at every paid width.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T16:40:00Z
updated: 2026-10-28T16:48:20Z
---

# Local carry integration and a high-offset-bit obstruction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4585_actual_carry_offset_bit_obstruction/_proof|_proof]]: An exact event sweep avoids the full period, while two actual offsets show that low offset bits alone do not determine short-window mass.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean warrant is asserted. The [proof](_proof.md) has the exact stated scope.

The exact high-offset witness concerns the legal two-prime clock itself.
It prevents discarding the initial carry state at width one. It leaves the
paid, all-offset comparison in [[theory/g2_divergence/L4583_paid_two_cluster_clock_bound/_index|L4583]] available.
The event bound counts row events and live state, not bit-operation cost on
the large integers in the exact grid.

**How to verify.** Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/actual_carriers/evidence/main.py
```

The finite checks and their arithmetic model are described in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/actual_carriers/_index|the evidence and scope account]].
They do not establish any missing all-support or fixed-source hypothesis.

## Roadmap

The displayed statement is proved at author standing; nothing in it is open. The universal initial-carry maximum at a paid width remains open in the linked account.
