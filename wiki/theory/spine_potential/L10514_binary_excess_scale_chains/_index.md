---
name: theory/spine_potential/L10514_binary_excess_scale_chains
title: "Chains of Hankel excess scales force periodicity"
desc: "Chains of Hankel excess scales force periodicity."
tags: []
sources: []
id: L10514
statement: |
  Let e be an infinite binary word. Call s>=1 excess if the matrix
  (e_(i+k))_(0<=i<2s,0<=k<=s) has rational rank at most s.
  If there is an unbounded increasing chain of excess scales s_j with
  s_(j+1)<=2s_j, then e is eventually periodic. Consequently every
  aperiodic binary word has arbitrarily large S for which (S,2S]
  contains no excess scale.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:47:11Z
---

# Chains of Hankel excess scales force periodicity

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10514_binary_excess_scale_chains/_proof|_proof]]: Chains of Hankel excess scales force periodicity.

***

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant.

The [proof](_proof.md) gives the stated scope.
The [[research/spine_potential/ge_bin_source_forms/hankel_selection|selection argument]] explains its role in GE_bin, which remains open.

## Roadmap

No open deduction remains in this scoped result. The source-conditioned affordable selection problem remains open.

## How to verify

Read the argument and run the shared finite evidence from the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/ge_bin_source_forms/evidence/main.py
~~~

The [[research/spine_potential/ge_bin_source_forms/evidence/_index|evidence scope]] distinguishes exact witnesses from finite algebra controls.
