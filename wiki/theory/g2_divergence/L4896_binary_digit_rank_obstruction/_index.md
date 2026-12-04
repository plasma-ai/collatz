---
name: theory/g2_divergence/L4896_binary_digit_rank_obstruction
title: "Obstructions to additive binary-block rankings"
desc: "Digit sums fail at every fixed legal lookahead, even with the mod-115 phase; two exact certificates obstruct specified window rankings."
tags: []
sources: []
id: L4896
statement: |
  Let F be (243x+287)/128 on x=91 mod128 and
  (243x+251)/128 on x=39 mod128. For every K>=1 there is
  no real-valued ranking V(x)=h(s)+sum_a w_(s,a) C_a(x),
  where s=x mod115 and C_a counts ordinary base-128 digits,
  which is bounded below and strictly decreases under F on
  every positive integer admitting K consecutive binary blocks.
  This includes phase-independent digit weights. For zero-padded
  binary window counts, a bounded-below phase-independent ranking
  V(x)=sum_a w_a C_a(x) is likewise impossible at width 6 with
  K=3 and at width 8 with K=4.
status: proved
tier: 0
depends_on: [L4895]
created: 2026-10-28T19:15:00Z
updated: 2026-10-28T19:23:11Z
---

# Obstructions to additive binary-block rankings

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4896_binary_digit_rank_obstruction/_proof|_proof]]: Digit sums fail at every fixed legal lookahead, even with the mod-115 phase; two exact certificates obstruct specified window rankings.

***

**Standing.** Author-recorded, tier 0; no independent review or
formal verification is claimed. The [proof](_proof.md) gives the full
argument. Digit sums fail at every fixed legal lookahead, even with the mod-115 phase; two exact certificates obstruct specified window rankings.

**Dependency role.**
[[theory/g2_divergence/L4895_binary_block_source_prices/_index|L4895 supplies the binary block convention and ordinary-source cylinder interface]].
The algebraic arguments are written
out here; no aperiodic exclusion premise is used.

## Roadmap

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/binary_source_invariants/_index|The fixed-source research sketch]]
identifies the missing all-depth integrality step. This claim restricts a
specified proposed mechanism; it proves neither GE_bin nor L528.

## How to verify

Read the proof and run the shared exact evidence:

    uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/binary_source_invariants/evidence/main.py

The evidence replays finite ordinary witnesses and exact rational
identities. The quantified conclusions rely on the written proof, not on
extending the finite tests.
