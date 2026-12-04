---
name: theory/spine_potential/L10515_periodic_hankel_last_minimum
title: "Exact last minimum of a periodic Hankel kernel"
desc: "Exact last minimum of a periodic Hankel kernel."
tags: []
sources: []
id: L10515
statement: |
  Let r>=2 and let w be a binary length-r word whose cyclic matrix
  C_(j,i)=w_((j+i) mod r), 0<=i,j<r, is invertible over Q.
  Use the periodic prefix of length 3(r-1), s=r-1 and d=2r-2.
  Let K be the integer kernel of (w_((j+i) mod r))_(j<s,i<=d),
  and let g be a primitive integer generator of the kernel of the
  first r-1 rows of C. The first r-1 sup-norm successive minima of K
  equal one, and its last minimum is
  max(1,abs(g_(r-1)),max_(i<r-1) ceil(abs(g_i)/2)).
  The matrix (w_((i+k) mod r))_(i<2s,k<=s) has rank s+1.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:47:11Z
---

# Exact last minimum of a periodic Hankel kernel

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10515_periodic_hankel_last_minimum/_proof|_proof]]: Exact last minimum of a periodic Hankel kernel.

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
