---
name: theory/spine_potential/L10496_ge_fixed_norm_separation
title: "Fixed-norm separation at a rational argument"
desc: "A root-free fixed-norm separation theorem and its carefully limited probabilistic consequence."
tags: []
sources: []
id: L10496
statement: |
  Let p=243,q=128,rho=p/q. For each integer H with 1<=H<p+q there is
  delta(H)>0 such that every nonzero P in Z[X] of coefficient norm at most H
  satisfies |P(rho)|>=delta(H)rho^deg(P). For fair independent binary digits,
  almost surely the supremum, over all n>=0, all such P and all s>=1 with
  P(S)epsilon_(n+j)=0 for 0<=j<s, of q^s/(rho^n |P(rho)|) is finite
  (with the supremum of an empty set taken as zero). This does not assert
  the conclusion for the digit word of any hypothetical positive integer survivor.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T16:55:00Z
updated: 2026-10-28T17:02:14Z
---

# Fixed-norm separation at a rational argument

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10496_ge_fixed_norm_separation/_proof|_proof]]: A root-free fixed-norm separation theorem and its carefully limited probabilistic consequence.

***

**Standing.** Author-recorded, tier 0. The complete [proof](_proof.md) has no independent verification or Lean warrant.

The [[research/spine_potential/ge_bin_source_forms/_index|source-form argument]] explains the role of this statement.

## Roadmap

The fixed-norm almost-sure barrier has no conclusion about arithmetic source words. Growing-height, source-sensitive selection remains open.

## How to verify

Read the proof and its exact hypotheses. The [[research/spine_potential/ge_bin_source_forms/evidence/_index|shared evidence]] checks finite identities, controls and retained witnesses; it does not prove a universal form supplier. From the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/ge_bin_source_forms/evidence/main.py
~~~
