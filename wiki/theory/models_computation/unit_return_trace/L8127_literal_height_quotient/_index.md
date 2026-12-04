---
name: theory/models_computation/unit_return_trace/L8127_literal_height_quotient
title: "Literal height quotient and arithmetic refinement"
desc: "For every odd H>=3, the same-successor reduction R(4n+1)=R(n) gives a split integral chain quotient of the height-truncated odd Collatz map, provided its unreduced successor height is retained. It preserves determinants det(I-zF), positive-power traces and cycles exactly."
id: "L8127"
statement: "For every odd H>=3, the same-successor reduction R(4n+1)=R(n) gives a split integral chain quotient of the height-truncated odd Collatz map, provided its unreduced successor height is retained. It preserves determinants det(I-zF), positive-power traces and cycles exactly."
status: "proved"
depends_on: []
tier: 0
created: "2026-10-27T21:42:00Z"
updated: 2026-10-27T21:59:39Z
---

# Literal height quotient and arithmetic refinement

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8127_literal_height_quotient/_proof|_proof]]: Argument, exact scope and controls for the stated proposition.

***

For every odd H>=3, the same-successor reduction R(4n+1)=R(n) gives a split integral chain quotient of the height-truncated odd Collatz map, provided its unreduced successor height is retained. It preserves determinants det(I-zF), positive-power traces and cycles exactly.

The literal carrier repairs the quotient at upper exits. The displayed refinement and scalar return term leave the uniform cycle exclusion open.

**Standing.** Author-recorded tier 0. No independent verification or Lean proof is claimed.

## How to verify

Read the accompanying argument and [[research/models_computation/unit_return_trace/arithmetic_boundary/evidence/_index|Shared evidence gives the exact finite scope and replay command]].

## Roadmap

The stated result is complete at author level. [[theory/models_computation/unit_return_trace/L8133_integer_word_exponential_moment/_index|The remaining exponential-moment assertion stays open]].
