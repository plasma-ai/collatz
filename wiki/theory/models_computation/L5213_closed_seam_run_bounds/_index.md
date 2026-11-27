---
name: theory/models_computation/L5213_closed_seam_run_bounds
title: "L5213: bounds for closed balanced seam schedules"
desc: "Literal integer differences bound matched runs; balanced contraction bounds the gaps on a closed nonterminal unit output."
tags: []
sources: []
id: L5213
statement: "Let a nonterminal positive integer shortcut 3x+1 source cycle have displayed period p, odd count k, maximum M and E=2k-p>0. Suppose a cyclic schedule consumes q source periods, q>=1, and emits a positive integer cycle of maximum below M, using equal-parity matches and zero-weight insertions and deletions for weight 2e-1. Let R be the number of nonempty maximal cyclic matched runs, H=floor(log_2(M-1)), and B=2 log(M/3)/log(6/5). Then R>=1, every matched run has length at most H, qE<=RH, and both qp and the emitted length are at most R(H+B). If the emitted primitive cycle has excess E_t, then R>=ceil(E E_t/(gcd(E,E_t) H)). The H and qE bounds hold for any two distinct positive integer cycles of the same 3x+s map and the same weight, when the source excess is positive; the bound using B is specific to the unit nonterminal setting."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T13:30:00Z
updated: 2026-10-27T13:43:36Z
---

# L5213: bounds for closed balanced seam schedules

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5213_closed_seam_run_bounds/_proof|_proof]]: Literal integer differences bound matched runs; balanced contraction bounds the gaps on a closed nonterminal unit output.

***

**Standing.** Author-recorded tier 0. The [proof](_proof.md) gives
necessary bounds for a specified number of matched runs. It does not bound
R universally or supply a smaller integer cycle.

The bounds apply to both the strict and the global-height variants of
[[theory/models_computation/L5208_balanced_integer_seam_graph/_index|the exact integer seam constructor]].
[[research/models_computation/finite_binary_carry_surgery/global_height_seams|The complete finite tests]]
include a supplied pair requiring six matched runs and a source that permits
no one-run descent to any bounded target. They retain arbitrary windings.

## Verification

The general bounds have the written proof. Exact finite schedules and
counterexamples to stronger bounds are checked by

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/evidence/main.py

## Roadmap

For each R, source winding and balanced lengths are bounded. A
source-dependent argument forcing some successful R remains open.
