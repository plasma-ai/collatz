---
name: theory/models_computation/source_elimination/L10003_negative_grammar_obstructions
desc: "The exact negative companion grammar excludes two rational zero tails for every offset and clock, even after the source floor clears."
tags: []
sources: []
id: "L10003"
statement: "Let G_0={-1} and G_(t+1)=G_t union {3c+2^t:c in G_t}. Then G_t intersect the negative integers is {-2^r:0<=r<=t}, every element of G_t is nonzero modulo 3, and 109 belongs to no G_t. For the native shortcut sources x0=-65/81 and x0=-109/2187-10, write Y=x0+10 and 2^t*T^t(x0)=3^(o_t)*Y+c_t. For every integer d and every t>=0, the t-letter affine map of the native companion 3^d*Y-1 differs from the source map. Nevertheless c_t>=-2^t first occurs at t=10 and t=13 respectively, and in the second example c_t=109>0 from t=15 onward."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T10:00:00Z"
updated: 2026-10-28T11:05:44Z
---

# theory/models_computation/source_elimination/L10003_negative_grammar_obstructions

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10003_negative_grammar_obstructions/_proof|_proof]]: The exact negative companion grammar excludes two rational zero tails for every offset and clock, even after the source floor clears.

[[theory/models_computation/source_elimination/L10003_negative_grammar_obstructions/evidence/_index|evidence/]]: Negative grammar classification, two all-offset rational obstructions and actual first-exit tests.

***

Let G_0={-1} and G_(t+1)=G_t union {3c+2^t:c in G_t}. Then G_t intersect the negative integers is {-2^r:0<=r<=t}, every element of G_t is nonzero modulo 3, and 109 belongs to no G_t. For the native shortcut sources x0=-65/81 and x0=-109/2187-10, write Y=x0+10 and 2^t*T^t(x0)=3^(o_t)*Y+c_t. For every integer d and every t>=0, the t-letter affine map of the native companion 3^d*Y-1 differs from the source map. Nevertheless c_t>=-2^t first occurs at t=10 and t=13 respectively, and in the second example c_t=109>0 from t=15 onward.

These are statements about rational 2-adic sources. They refute an
implication from floor clearance, or even from positive formal constant,
to formal grammar capture. They are not positive-integer counterexamples
to Collatz or to eventual native payment. Their positive original lifts
have the later actual mergers in [[theory/models_computation/source_elimination/L10002_center_exit_mergers/_index|L10002]].

The distinction between formal and numerical meeting is essential.
Equality of values at a special rational Y need not mean equality of the
two affine maps in the indeterminate Y.


Standing is author-recorded, tier 0. The [proof](_proof.md) and
[executable evidence](evidence/_index.md) have not received an independent
adversarial examination.

**Research role.** [[research/models_computation/recursive_source_guards/changing_centers/_index|The changing-center sketch]] states
which conditional implication this supplies and which coverage gaps remain.

## Roadmap

- [x] State and prove the scoped result, with replayable author evidence.
- [ ] Obtain independent scrutiny before using this as a settled premise of a
  candidate solution.
