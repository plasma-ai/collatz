---
name: research/cofactor_approximation/separation_and_comparison/evidence/assets
title: "Finite GE_bin relation witnesses"
desc: "Exact binary words, ordinary integer sources and coefficient vectors for 35 selected certificates and a zero-evaluation control."
tags: []
sources: []
---

# Finite GE_bin relation witnesses

***

The JSON input contains one selected constant-column relation for each
combination of m in {4,6,8,10,12,16,20} and five word types: constant,
alternating, Thue--Morse, a late defect and sampled binary words. Sampled
words are retained literally; verification needs no random generator.
Each word has length 3m and its coefficient vector has length 2m+1.
Its source is the least positive ordinary lift realizing that word.

These vectors were obtained by exact rational kernel computation and
integer lattice reduction. Discovery is not a premise: the checker
replays the literal positive shortcut orbit, verifies every weighted
column, recomputes the complete affine image and checks the quantitative
nonvanishing inequality directly.

The zero-evaluation control is the exact source and coefficient vector in
[[theory/g2_divergence/L4292_short_relation_nonzero_evaluation/_refutation|the positive integer zero-line counterexample]].
The checker rejects that relation under its sufficient nonvanishing test
and verifies a different relation on the same prefix. The finite sources
vary; they do not constitute one positive integer infinite survivor.
