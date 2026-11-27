---
name: theory/g1_tower/L3924_uniform_completion_comparison
desc: The reciprocal bound compares full inverse coefficients and completion with numerical size uniformly over all path lengths.
tags: []
sources: []
id: L3924
statement: |
  For shortcut T, let x_0=u,...,x_L=v be distinct positive integers,
  x_(i+1)=T(x_i), with every x_i>=M>=1. Let S be the number of
  odd inputs, P=2^L/3^S, K=8/(1-2^(-1/40)) and
  C_M=exp((K/3)*M^(-1/40)). Then u/v<=P<=C_M*u/v.
  For a divergent positive orbit from u staying at least M, its
  completion Phi(u)=lim_(t->infinity)(T^t(u)+1)/(3^s_t/2^t)
  exists and satisfies u+1<=Phi(u)<=C_M*u.
status: proved
tier: 0
lean: Collatz.L3924.claim
depends_on: [L6000]
created: 2026-10-28T00:00:00Z
updated: 2026-11-23T16:45:28Z
---

# theory/g1_tower/L3924_uniform_completion_comparison

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3924_uniform_completion_comparison/_proof|_proof]]: The unshifted odd-input product gives an all-length coefficient bound and the shifted completion comparison.

***

**Standing.** Author-recorded, tier 0, consuming the author-recorded
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 reciprocal bound]]. The
[proof](_proof.md) uses its full finite distinct-segment estimate.
This inherits that premise and asserts no independent verification.
The declaration named in the `lean:` field, `Collatz.L3924.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide); its proof uses the Lean proof of
L6000. No `Fidelity.lean` pins and no independent whole-statement fidelity
audit of that declaration are retained, so the card stays author-recorded
(tier 0).

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/stopped_pressure/_index|source-descent argument]] uses this comparison
to delimit completion-improving donors. It neither identifies the two
orders nor constructs a donor. Repeating signed cycles fail the
distinctness premise; no multiplier-five reciprocal bound is consumed.

## How to verify

Read the product proof and the cited reciprocal premise. The
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/stopped_pressure/evidence/_index|shared exact evidence]] checks the product
identity on 18556 distinct prefixes with starting values at most 512.
These finite checks exercise the identity, not the universal bound.

## Roadmap

The comparison is closed at its stated conditional standing.
Completion-improving admission on an H1 component remains open.
