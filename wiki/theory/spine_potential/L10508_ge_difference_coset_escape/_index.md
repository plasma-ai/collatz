---
name: theory/spine_potential/L10508_ge_difference_coset_escape
title: "Difference-normal indices supply qualitative coset escape"
desc: "Finite-field normal Hankel blocks give unbounded cofactor forms with nonzero source residue; their primitive height remains unpaid."
tags: []
sources: []
id: L10508
statement: |
  Let e_0,e_1,... be a binary word which is not eventually periodic,
  and let ell be 5 or 23. There are arbitrarily large s for which
  det(e_(i+j+1)-e_(i+j))_(0<=i,j<s) is nonzero modulo ell.
  At every such s there is a primitive integer polynomial P of degree
  at most s with sum_i c_i e_(j+i)=0 for 0<=j<s and P(1)!=0 modulo ell.
  Consequently, on any ordinary recurrence
  128y_(j+1)=243y_j+115e_j with y_0=106 mod115,
  sum_i c_i y_i is nonzero modulo ell. The construction supplies no
  uniform affordable coefficient height.
status: proved
tier: 0
depends_on: [L10501, L10499]
created: 2026-10-28T22:50:00Z
updated: 2026-10-28T23:02:19Z
---

# Difference-normal indices supply qualitative coset escape

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10508_ge_difference_coset_escape/_proof|_proof]]: Finite-field normal Hankel blocks give unbounded cofactor forms with nonzero source residue; their primitive height remains unpaid.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
has no independent verification or Lean warrant.

The [[research/spine_potential/ge_bin_source_forms/short_forms|source-conditioned selection argument]]
explains the role and limits of this result in GE_bin, which remains open.

## Roadmap

There is no open deduction in the stated result. It does not supply an affordable nonvanishing form on every hypothetical positive source.

## How to verify

Read the statement and its proof. The
[[research/spine_potential/ge_bin_source_forms/evidence/_index|shared exact evidence]]
checks retained finite witnesses and algebra, not the infinite exclusion.
From the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/ge_bin_source_forms/evidence/main.py
~~~
