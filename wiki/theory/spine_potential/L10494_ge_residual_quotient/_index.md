---
name: theory/spine_potential/L10494_ge_residual_quotient
title: "The rank-two image of a saturated residual kernel"
desc: "An exact image theorem under integral onto-ness, separating the useful quotient from zero-form directions."
tags: []
sources: []
id: L10494
statement: |
  Let p=243,q=128,R=115, d>=1,s>=1. Let bits epsilon_0,...,epsilon_(d+s-1)
  be realized by ordinary integer states q y_(j+1)=p y_j+R epsilon_j.
  Set A[j,i]=epsilon_(j+i) for 0<=j<s,0<=i<=d and L=ker_Z A.
  Set B_i=sum_(j<i) epsilon_j p^(i-1-j) q^j, a(c)=sum_i c_i p^i q^(d-i),
  b(c)=sum_i c_i B_i q^(d-i). If H[j,i]=epsilon_(j+i), 0<=j<=s,0<=i<d,
  maps Z^d onto Z^(s+1), the image of L under (a,b) is exactly
  {(a,b) in Z^2: a y_0+R b=0 mod q^(d+s)}. Its index is q^(d+s),
  rank(L)=d+1-s, and the kernel of (a,b) on L has rank d-s-1.
status: proved
tier: 0
depends_on: ["L10493"]
created: 2026-10-28T16:55:00Z
updated: 2026-10-28T17:02:14Z
---

# The rank-two image of a saturated residual kernel

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10494_ge_residual_quotient/_proof|_proof]]: An exact image theorem under integral onto-ness, separating the useful quotient from zero-form directions.

***

**Standing.** Author-recorded, tier 0. The complete [proof](_proof.md) has no independent verification or Lean warrant.

The [[research/spine_potential/ge_bin_source_forms/_index|source-form argument]] explains the role of this statement.

## Roadmap

The exact quotient is available when H is onto over Z. Control of the coefficient height of a chosen nonzero quotient representative remains open.

## How to verify

Read the proof and its exact hypotheses. The [[research/spine_potential/ge_bin_source_forms/evidence/_index|shared evidence]] checks finite identities, controls and retained witnesses; it does not prove a universal form supplier. From the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/ge_bin_source_forms/evidence/main.py
~~~
