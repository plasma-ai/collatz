---
name: theory/models_computation/unit_return_trace/L8147_reduced_balance_sufficiency
title: "Reduced phase constraints force local balance"
desc: "Reduced phase constraints force local balance."
id: "L8147"
statement: "Let a=(1,1,2,3), q=(2,2,4,8), and y=(73,133,223,179)/47. If x has distinct positive odd integer coordinates above 1025, v_2(3x_i+1)=a_i, the same pairwise 2- and 3-adic difference valuations as y, v_2(x_i-y_i)>=9 and v_3(x_i-y_i)>=6, 4x_0+4x_1-2x_2-5x_3=-11, every common-forward-factor affine difference identity, and length-20 cyclic word walk ranges at most log_2(max(x)/min(x)), then q_i*x_(i+1)-3*x_i=1 at every cyclic site."
status: "refuted"
depends_on: []
tier: 0
created: "2026-10-28T02:56:41Z"
updated: 2026-10-28T02:56:41Z
---

# Reduced phase constraints force local balance

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8147_reduced_balance_sufficiency/_refutation|_refutation]]: Exact argument, hypotheses, and limitations.

***

Let a=(1,1,2,3), q=(2,2,4,8), and y=(73,133,223,179)/47. If x has distinct positive odd integer coordinates above 1025, v_2(3x_i+1)=a_i, the same pairwise 2- and 3-adic difference valuations as y, v_2(x_i-y_i)>=9 and v_3(x_i-y_i)>=6, 4x_0+4x_1-2x_2-5x_3=-11, every common-forward-factor affine difference identity, and length-20 cyclic word walk ranges at most log_2(max(x)/min(x)), then q_i*x_(i+1)-3*x_i=1 at every cyclic site.

This implication is false. The counterexample satisfies every listed
reduced constraint, including the full affine common-prefix identities,
but it does not satisfy the individual balance equations.

## Evidence and standing

Author-recorded tier 0. [_refutation.md](_refutation.md) gives the argument
and its scope; no independent review or Lean warrant is asserted.
[[research/models_computation/unit_return_trace/word_boundaries/evidence/_index|The shared executable evidence reconstructs the exact inputs and states the finite coverage]].

## Roadmap

The stated argument is complete at author level.
[[research/models_computation/unit_return_trace/word_boundaries/_index|The complete cycle-exclusion sketch keeps the remaining lattice and literal-height compatibility gaps explicit]].
