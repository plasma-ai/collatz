---
name: theory/spine_potential/L10502_ge_all_difference_cone_supplier
title: "A uniform all-order finite-difference supplier"
desc: "A normal binary prefix with distinct windows refutes simultaneous nonnegative selection from every degree-allowed finite-difference order."
tags: []
sources: []
id: L10502
statement: |
  For every integer s>=1 and every binary word w of length 3s with
  det(w_(i+j))_(0<=i,j<s)!=0 and pairwise distinct length-s windows at
  positions 0,...,2s, there is a nonzero polynomial
  P=sum_(k=1)^(2s) (X-1)^k Q_k(X), with all Q_k in R[X]
  coefficientwise nonnegative and deg((X-1)^k Q_k)<=2s whenever Q_k!=0,
  such that P(S)w_j=0 for 0<=j<s, where
  P(S)w_j=sum_i ([X^i]P) w_(j+i).
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T20:06:14Z
updated: 2026-10-28T20:26:43Z
---

# A uniform all-order finite-difference supplier

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10502_ge_all_difference_cone_supplier/_refutation|_refutation]]: A normal binary prefix with distinct windows refutes simultaneous nonnegative selection from every degree-allowed finite-difference order.

***

**Standing.** Author-recorded, tier 0. The [refutation](_refutation.md)
has no independent verification or Lean warrant.

The [[research/spine_potential/ge_bin_source_forms/_index|source-form sketch]] explains this statement's role
in the open GE_bin problem.

## Roadmap

The uniform fixed-scale statement is refuted. The tail cone repairs this witness; useful degree and integral coefficient bounds for that cone remain open.

## How to verify

Read the exact statement and its refutation. The
[[research/spine_potential/ge_bin_source_forms/evidence/_index|shared finite evidence]]
replays the retained witnesses. It is not a universal supplier theorem.
From the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/ge_bin_source_forms/evidence/main.py
~~~
