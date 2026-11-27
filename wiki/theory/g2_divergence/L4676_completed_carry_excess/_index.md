---
name: theory/g2_divergence/L4676_completed_carry_excess
title: Completed carry coordinates on divergent integer orbits
desc: Reciprocal summability completes the positive carry coordinate and separates a source comparison from the signed tail rate.
tags: []
sources: []
id: L4676
statement: |
  For the positive shortcut map T, put P_n(t)=3^O_n(t)/2^t and
  L_n(t)=(T^t(n)+1)/P_n(t). The extended limit Lambda(n)=lim L_n(t)
  is finite exactly when the positive integer orbit of n diverges to
  infinity. In that case P_n(t) tends to infinity. For two divergent
  originals n,m, any a0>0, a_t=a0*P_m(t)/P_n(t), and
  b_t=T^t(m)+1-a_t*(T^t(n)+1), put C=Lambda(m)-a0*Lambda(n).
  Then b_t tends to minus infinity if C<0, and to plus infinity if C>0.
  If C=0, b_t=P_m(t)*(a0*R_n(t)-R_m(t)), where R=Lambda-L.
  Thus bounded carry on a cofinal sequence forces C=0, but this
  identity supplies neither a bounded carry rate nor a return-gap bound.
  The finite excess H(x)=Lambda(x)-(x+1) satisfies H(Tx)=3H(x)/2
  for odd x and H(Tx)=(H(x)-1)/2 for even x, and
  b_t=C*P_m(t)+a_t*H(T^t(n))-H(T^t(m)).
status: proved
tier: 0
lean: Collatz.L4676.claim
depends_on: [L6000]
created: 2026-10-27T21:20:00Z
updated: 2026-11-23T16:45:28Z
---

# Completed carry coordinates on divergent integer orbits

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4676_completed_carry_excess/_proof|_proof]]: Positive deposits, distinct-integer reciprocal summability, and the exact two-source tail split.

***

This is an author-recorded consequence of a distinct-integer reciprocal
bound, not a construction of a second divergent source. No independent
verification or proof of L528 is asserted. The declaration named in the
`lean:` field, `Collatz.L4676.claim`, exists in the Lean corpus and passes the
axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide); its Lean proof uses the Lean proof of L6000 for the reciprocal
bound. No `Fidelity.lean` pins and no independent whole-statement fidelity
audit of that declaration are retained, so the tier stays as recorded.

**Dependency roles.**
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds reciprocal sums uniformly on distinct finite positive prefixes]],
which permits monotone passage to the infinite sum on a divergent orbit.
Its author standing is inherited here; a focused assessment is not a tier
promotion.

**Area frame.**
[[theory/g2_divergence/_index|The divergence chapter studies ordinary positive sources and their continuation]].

## How to verify

Read the [proof](_proof.md), including its source-selection limitation.
The algebraic finite-pair checks are part of
[[theory/g2_divergence/L4678_fixed_formula_shadow_bursts/evidence/_index|the exact carry evidence]],
which does not evaluate an infinite Lambda on a conjectural divergent source.

## Roadmap

The stated identities and implications are complete at author standing.
[[research/g2_original_source_carry/signed_tails|A comparison of Lambda on two originally paid integers and the signed tail rate remain separate open inputs]].
