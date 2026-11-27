---
name: theory/models_computation/source_elimination/L12453_carry_aware_crossing/evidence
title: "Evidence for L12453"
desc: "Checks 190880 actual source/threshold/time cases, the 719 carry counterexample, and complete 3x-1 and 5x+1 control cycles. The unbounded consumer and the capped packet corollary use the written proof."
tags: []
sources: []
created: 2026-10-30T05:40:00Z
updated: 2026-10-30T05:56:15Z
---

# Evidence for L12453

[[theory/models_computation/source_elimination/L12453_carry_aware_crossing/_index|..]]

[[theory/models_computation/source_elimination/L12453_carry_aware_crossing/evidence/main.py|main.py]]: ...

***

The entry point uses exact integer and rational arithmetic and reads no cached output.
All required inputs are literal constants in main.py. Run its documented command from
the repository root; expected runtime is under a minute. No file is written.

Checks 190880 actual source/threshold/time cases, the 719 carry counterexample, and complete 3x-1 and 5x+1 control cycles. The unbounded consumer and the capped packet corollary use the written proof.

The written argument establishes the infinite scope; finite checks do not establish ordinary coverage.
