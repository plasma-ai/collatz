---
name: theory/models_computation/unit_return_trace/L8152_edited_word_coprimality
title: "One mechanical edit above the height cutoff preserves full denominator"
desc: "One mechanical edit above the height cutoff preserves full denominator."
id: "L8152"
statement: "Let a_j=1+floor((j+1)b/r)-floor(jb/r), where r>=2, 0<b<r and gcd(r,b)=1. Let w be a primitive word obtained by one adjacent exchange of unequal letters. Put A=sum w_j, D=2^A-3^r>0 and C_w=sum_(j=0)^(r-1)3^(r-1-j)*2^(sum_(i<j)w_i). If every phase of the positive rational original-unit profile is above 1025, then gcd(C_w,D)=1."
status: "refuted"
depends_on: []
tier: 0
created: "2026-10-28T02:56:41Z"
updated: 2026-10-28T02:56:41Z
---

# One mechanical edit above the height cutoff preserves full denominator

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8152_edited_word_coprimality/_refutation|_refutation]]: Exact argument, hypotheses, and limitations.

***

Let a_j=1+floor((j+1)b/r)-floor(jb/r), where r>=2, 0<b<r and gcd(r,b)=1. Let w be a primitive word obtained by one adjacent exchange of unequal letters. Put A=sum w_j, D=2^A-3^r>0 and C_w=sum_(j=0)^(r-1)3^(r-1-j)*2^(sum_(i<j)w_i). If every phase of the positive rational original-unit profile is above 1025, then gcd(C_w,D)=1.

The assertion is false even with all individual local balance equations,
exact dyadic valuations, primitive length, and the ordinary-height
condition. The counterexample is rational and does not refute Collatz.

## Evidence and standing

Author-recorded tier 0. [_refutation.md](_refutation.md) gives the argument
and its scope; no independent review or Lean warrant is asserted.
[[research/models_computation/unit_return_trace/word_boundaries/evidence/_index|The shared executable evidence reconstructs the exact inputs and states the finite coverage]].

## Roadmap

The stated argument is complete at author level.
[[research/models_computation/unit_return_trace/word_boundaries/_index|The complete cycle-exclusion sketch keeps the remaining lattice and literal-height compatibility gaps explicit]].
