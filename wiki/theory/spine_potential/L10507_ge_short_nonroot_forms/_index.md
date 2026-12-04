---
name: theory/spine_potential/L10507_ge_short_nonroot_forms
title: "Linear-height residual forms with nonzero rational evaluation"
desc: "Pigeonhole supply and licensed root division give short nonroot forms; on a fixed hypothetical survivor their images eventually span exactly one line."
tags: []
sources: []
id: L10507
statement: |
  For every s>=1 and binary word e_0,...,e_(3s-1), there is a nonzero
  integer polynomial P of degree at most 2s, coefficient height at most
  2s+1, satisfying sum_i c_i e_(j+i)=0 for 0<=j<s and P(243/128)!=0.
  Moreover, suppose one fixed positive ordinary source y_0=106 mod115
  has an infinite binary recurrence 128y_(j+1)=243y_j+115e_j.
  For all sufficiently large s, every polynomial in that height ball
  and residual kernel has sum_i c_i y_i=0. Their pencil images (N,S),
  at declared degree 2s, have rational span exactly the line
  Ny_0+115S=0. The source and the sufficiently-large threshold are fixed;
  changing finite realizers does not satisfy this hypothesis.
status: proved
tier: 0
depends_on: [L10500, L10506]
created: 2026-10-28T22:50:00Z
updated: 2026-10-28T23:02:19Z
---

# Linear-height residual forms with nonzero rational evaluation

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10507_ge_short_nonroot_forms/_proof|_proof]]: Pigeonhole supply and licensed root division give short nonroot forms; on a fixed hypothetical survivor their images eventually span exactly one line.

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
