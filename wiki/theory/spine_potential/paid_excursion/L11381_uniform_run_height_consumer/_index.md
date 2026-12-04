---
name: theory/spine_potential/paid_excursion/L11381_uniform_run_height_consumer
title: "L11381: Uniform height growth from fixed-run budgets"
desc: "The fixed-run arithmetic premise gives source-uniform subexponential log-height growth in the number of runs."
tags: []
sources: []
id: L11381
statement: |
  Assume the fixed-run budget of L5196: for every fixed integer r>=1
  there is C_r>=0 such that the next r complete odd-run lengths k_j
  on every positive ordinary shortcut-three orbit satisfy
  sum k_j<=2 log2(n+1)+C_r at their initial odd state n.
  Then for every eta>0 there is D_eta finite, independent of the
  positive odd original y and the finite prefix, such that every
  prefix from y meeting R odd runs has maximum state M satisfying
  log2(M+1)<=D_eta log2(y+1) exp(eta R).
  The prefix may stop inside a run or after coefficient stopping.
  No uniform growth bound on C_r, effective constants, or stopping
  assertion is concluded.
status: proved
tier: 0
depends_on: [L5196]
created: 2026-10-29T00:00:00Z
updated: 2026-12-04T02:09:24Z
---

# L11381: Uniform height growth from fixed-run budgets

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11381_uniform_run_height_consumer/_proof|_proof]]: The fixed-run arithmetic premise gives source-uniform subexponential log-height growth in the number of runs.

***

This is an author-recorded conditional or elementary result, tier 0. No independent verification or proof of L529 is claimed.

Read [the complete argument](_proof.md).

**Dependency roles.** [[theory/models_computation/sparse_transport/L5196_fixed_burst_arithmetic_budget/_index|L5196 supplies the fixed-r budget, uniformly over actual positive originals, at author standing]].

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/new_lows/evidence/_index|exact evidence]] tests the
native identities, required finite originals, boundary cases and controls.
From the repository root run

    uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/paid_ancestry/asymptotic/new_lows/evidence/main.py

Finite tests do not verify an ineffective estimate or an infinite quantifier.

## Roadmap

The stated implication has no open proof obligation at author standing; its premises retain their qualifications. The
[[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/new_lows/_index|native-interface sketch]] identifies
what this result supplies and the remaining original-source bound.
[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|Clause (i) of L13501 (tier 0) gives the conclusion with explicit constants and without the premise: over `M + 1` consecutive runs the bit height `log2(z + 1)` of a run's first term grows by a factor of at most `exp(530 M / ln(2 + M))`]].
A term of a run that starts at z, or an even term after it, has bit
height at most `(log2 3) log2(z + 1)`, which carries that bound from
the first terms of the runs to the largest state of the prefix.
