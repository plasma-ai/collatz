---
name: theory/spine_potential/L10519_binary_repetition_block_supplier
title: "An automatic repetition-or-block-rank supplier"
desc: "An automatic repetition-or-block-rank supplier."
tags: []
sources: []
id: L10519
statement: |
  Put rho=243/128 and B=128^9. Every aperiodic infinite binary word
  has either a matching pair e_(a+j)=e_(a+r+j) for j<s, with a>=0,
  r,s>=1 and 128^s>B rho^(a+r), or infinitely many r for which
  (e_(j+ir))_(0<=j<r,0<=i<8) has rational rank less than 8.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:47:11Z
---

# An automatic repetition-or-block-rank supplier

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10519_binary_repetition_block_supplier/_refutation|_refutation]]: An automatic repetition-or-block-rank supplier.

***

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant.

The [refutation](_refutation.md) gives the stated scope.
The [[research/spine_potential/ge_bin_source_forms/hankel_selection|selection argument]] explains its role in GE_bin, which remains open.

## Roadmap

No open deduction remains in this scoped result. The source-conditioned affordable selection problem remains open.

## How to verify

Read the argument and run the shared finite evidence from the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/ge_bin_source_forms/evidence/main.py
~~~

The [[research/spine_potential/ge_bin_source_forms/evidence/_index|evidence scope]] distinguishes exact witnesses from finite algebra controls.
