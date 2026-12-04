---
name: theory/models_computation/moving_height_blocks/L9772_residual_credit_cover
desc: |
  L9772: An all-height three-edge credit cover reduces a sufficient convergence selector to explicit residue classes.
tags: []
sources: []
id: L9772
statement: |
  Let F be the positive odd integers congruent to 17 modulo 36 or to 185 or 569 modulo 576. Every odd x>1 outside F has an actual prefix p within its first three odd edges and at or before B(x), with Phi(p)<Phi(x). Among x=5 modulo 12 with v3(x+1)=1, failure at all three edges is exactly x=185 or 569 modulo 576, with native word (2,1,2). Fix q(x)=2*v3(x)+4 at the original x. If every x in F has some j<=32 with V_(T_j+q(x))(B^j(x))<Phi(x), then every positive integer reaches 1. The stated selector is an unproved hypothesis, not a conclusion.
status: proved
tier: 0
depends_on: [L9771]
created: 2026-10-28T21:00:00Z
updated: 2026-10-28T21:13:20Z
---

# theory/models_computation/moving_height_blocks/L9772_residual_credit_cover

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9772_residual_credit_cover/_proof|_proof]]: An all-height three-edge credit cover reduces a sufficient convergence selector to explicit residue classes.

***

**Standing.** Author-recorded, tier 0. No independent verification is claimed.

## Roadmap

Use [[theory/models_computation/moving_height_blocks/L9771_ternary_credit_transfer/_index|L9771 for the easy regions, properness and common-tail transport]]. Classify the remaining credit-one cases by their first three native valuations, then use a least-Phi nonconvergent source for the conditional implication.

The [proof](_proof.md) supplies the argument, including its quantifiers
and limitations. The [[theory/models_computation/moving_height_blocks/evidence/_index|shared evidence]]
with `--credit-only` checks the exact finite obligations and parameter
examples. Finite panels do not replace the unbounded arguments.
