---
name: theory/spine_potential/L10513_ge_span_excess_exclusion
title: "Finite span exclusion for binary source forms"
desc: "Finite span exclusion for binary source forms."
tags: []
sources: []
id: L10513
statement: |
  Put p=243, q=128, R=115, rho=p/q. Let d>s>=1, let e_0,...,e_(d+s-1)
  be binary, and let positive integer states satisfy q y_(j+1)=p y_j+R e_j.
  Let H=(e_(j+i))_(0<=j<s,0<=i<=d), K=ker_Q(H) intersect Z^(d+1),
  lambda be its last successive minimum in the coefficient sup norm,
  V_d=sum_(i=0)^d rho^i, and G=(e_(i+k))_(0<=i<d,0<=k<=s).
  If lambda<q^s/((y_0+1)V_d), then rank_Q(G)<=s.
  Consequently rank_Q(G)=s+1 implies y_0+1>=q^s/(lambda V_d).
  If k=rank_Q(H), then lambda<=1 for k=0, and otherwise
  lambda<=(k+1)^((k+1)/2)/2^k.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:47:11Z
---

# Finite span exclusion for binary source forms

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10513_ge_span_excess_exclusion/_proof|_proof]]: Finite span exclusion for binary source forms.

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
