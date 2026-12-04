---
name: theory/spine_potential/L10518_ge_eight_block_sign
title: "A dominant sign form from eight dependent blocks"
desc: "A dominant sign form from eight dependent blocks."
tags: []
sources: []
id: L10518
statement: |
  Let p=243,q=128,rho=p/q, r>=6, and let one positive integer source
  generate binary digits through 8r steps by q y_(j+1)=p y_j+(p-q)e_j.
  Form D=(e_(j+ir))_(0<=j<r,0<=i<8). If rank_Q D<=7, then D has
  a nonzero integer kernel vector c of sup norm at most 32, orientable so
  Y=sum_(i=0)^7 c_i y_(ir)>0. Moreover q^r divides Y and
  y_0+1>=q^r/(32 sum_(i=0)^7 rho^(ir)).
  Therefore for a fixed positive infinite source D has rank 8 for every
  sufficiently large r.
status: proved
tier: 0
depends_on: [L10513]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:47:11Z
---

# A dominant sign form from eight dependent blocks

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10518_ge_eight_block_sign/_proof|_proof]]: A dominant sign form from eight dependent blocks.

***

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant.

The [proof](_proof.md) gives the stated scope.
The [[research/spine_potential/ge_bin_source_forms/hankel_selection|selection argument]] explains its role in GE_bin, which remains open.

**Dependency roles.** L10513 supplies the cofactor height bound.

[[theory/spine_potential/L10513_ge_span_excess_exclusion/_index|L10513 supplies that construction]].

## Roadmap

No open deduction remains in this scoped result. The source-conditioned affordable selection problem remains open.

## How to verify

Read the argument and run the shared finite evidence from the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/ge_bin_source_forms/evidence/main.py
~~~

The [[research/spine_potential/ge_bin_source_forms/evidence/_index|evidence scope]] distinguishes exact witnesses from finite algebra controls.
