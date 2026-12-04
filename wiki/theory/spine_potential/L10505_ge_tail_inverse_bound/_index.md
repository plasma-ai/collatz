---
name: theory/spine_potential/L10505_ge_tail_inverse_bound
title: "A proposed geometric inverse bound for binary Hankel blocks"
desc: "An exact seven-square binary Hankel witness refutes the relaxed 3/2 inverse estimate proposed to force degree twice the fit length."
tags: []
sources: []
id: L10505
statement: |
  For every integer s>=1 and nonsingular binary Hankel matrix
  B=(w_(i+j))_(0<=i,j<s), put beta=3/2 and
  b^(t)_j=0 for j<t, b^(t)_j=beta^(j-s+1) for j>=t, 0<=t<s.
  Then max_(0<=t<s) sum_(j=0)^(s-1) max(0,(B^(-1)b^(t))_j) <= beta^(s+1).
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T20:06:14Z
updated: 2026-10-28T20:26:43Z
---

# A proposed geometric inverse bound for binary Hankel blocks

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10505_ge_tail_inverse_bound/_refutation|_refutation]]: An exact seven-square binary Hankel witness refutes the relaxed 3/2 inverse estimate proposed to force degree twice the fit length.

***

**Standing.** Author-recorded, tier 0. The [refutation](_refutation.md)
has no independent verification or Lean warrant.

The [[research/spine_potential/ge_bin_source_forms/_index|source-form sketch]] explains this statement's role
in the open GE_bin problem.

## Roadmap

The relaxed inverse bound is refuted. A repair must retain the intermediate sliding-window constraints or use a different integer-point construction.

## How to verify

Read the exact statement and its refutation. The
[[research/spine_potential/ge_bin_source_forms/evidence/_index|shared finite evidence]]
replays the retained witnesses. It is not a universal supplier theorem.
From the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/ge_bin_source_forms/evidence/main.py
~~~
