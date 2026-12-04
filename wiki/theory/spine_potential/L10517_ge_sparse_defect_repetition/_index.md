---
name: theory/spine_potential/L10517_ge_sparse_defect_repetition
title: "A source bound for five-defect triple prefixes"
desc: "A source bound for five-defect triple prefixes."
tags: []
sources: []
id: L10517
statement: |
  Let q=128,p=243,rho=p/q. Suppose one positive integer source y_0 and
  binary digits satisfy q y_(j+1)=p y_j+(p-q)e_j through 3r steps, r>=1.
  If the first 3r digits differ in at most five places from three copies
  of a length-r word, then
  log_q(y_0+1)>= (162431/84211455)r-1.
  Consequently a fixed positive infinite source cannot have such prefixes
  at unbounded r. Its sign-reversed constant-one control is not excluded.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:47:11Z
---

# A source bound for five-defect triple prefixes

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10517_ge_sparse_defect_repetition/_proof|_proof]]: A source bound for five-defect triple prefixes.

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
