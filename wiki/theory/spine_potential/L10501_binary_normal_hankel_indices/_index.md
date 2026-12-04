---
name: theory/spine_potential/L10501_binary_normal_hankel_indices
title: "Unbounded normal indices for a nonperiodic binary word"
desc: "An elementary determinant-jump proof that non-eventual periodicity supplies arbitrarily large nonsingular leading Hankel blocks."
tags: []
sources: []
id: L10501
statement: |
  Let w_0,w_1,... be a binary word which is not eventually periodic, and
  D_r=det(w_(i+j))_(0<=i,j<r). Then D_r is nonzero for arbitrarily large r.
  More precisely, if D_r!=0, solve uniquely for a_0,...,a_(r-1) with
  e_i=w_(i+r)-sum_(j<r) a_j w_(i+j)=0 for 0<=i<r.
  If k>=r is the first index with e_k!=0 and b=k+1-r, then
  D_(k+1)=(-1)^(b(b-1)/2) D_r e_k^b!=0, and D_m=0 for r<m<k+1.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:06:14Z
updated: 2026-10-28T20:15:38Z
---

# Unbounded normal indices for a nonperiodic binary word

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10501_binary_normal_hankel_indices/_proof|_proof]]: An elementary determinant-jump proof that non-eventual periodicity supplies arbitrarily large nonsingular leading Hankel blocks.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
has no independent verification or Lean warrant.

The [[research/spine_potential/ge_bin_source_forms/_index|source-form sketch]] explains this statement's role
in the open GE_bin problem.

## Roadmap

There is no open deduction in this elementary rank statement. A normal index supplies rank, not an inexpensive form.

## How to verify

Read the exact statement and its proof. The
[[research/spine_potential/ge_bin_source_forms/evidence/_index|shared finite evidence]]
replays the retained witnesses. It is not a universal supplier theorem.
From the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/ge_bin_source_forms/evidence/main.py
~~~
