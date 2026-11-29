---
name: theory/spine_potential/L8958_source_grouped_green_finiteness
desc: "Finiteness of every full source Green future, or of every labelled late head, is equivalent to no divergence; global summability is additional."
tags: []
sources: []
id: L8958
statement: |
  For positive shortcut Collatz let s=1/4, lambda_t(n)=3^o_t(n)/2^t,
  F(n)=sum_(t>=0)lambda_t(n)^s, sigma(n)=inf{t>=1:T^t(n)<=n/2}
  with infinity allowed, h(n)=floor(log_2 n), and
  L(n)=sum_(h(n)<=t<sigma(n))lambda_t(n)^s for n>=2.
  The following are equivalent: L529; F(n)<infinity for every positive n;
  L(n)<infinity for every n>=2; and b(n)L(n)<infinity for every n>=2,
  where b is the complete incoming measure of L8953. This does not assert
  summability over sources or its necessity for L529.
status: proved
tier: 0
lean: Collatz.L8958.claim
depends_on: [L8953]
created: 2026-10-28T00:00:00Z
updated: 2026-11-25T01:24:40Z
---

# theory/spine_potential/L8958_source_grouped_green_finiteness

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8958_source_grouped_green_finiteness/_proof|_proof]]: Positive carry and distinct integer states prove the source-grouped finiteness equivalence without classifying cycles.

***

**Dependency roles.**
[[theory/spine_potential/L8953_half_descent_green_identity/_index|L8953 supplies the completed descent chains and the finite positive incoming measure]].
The map and divergence notion are those of
[[theory/spine_potential/L529_no_divergent_orbit/_index|the no-divergence target]],
whose truth is not assumed.

The [complete proof](_proof.md) uses the exact positive carry and distinct
positive integers. Cyclic tails are summed rather than discarded.
Individual terms indexed by source and finite time are always finite;
the theorem concerns the whole future grouped by source or head.

**Standing.** Author-recorded, tier 0. This is an equivalence of
statements, not a proof of any equivalent assertion. The declaration
named in the `lean:` field, `Collatz.L8958.claim`, exists in the Lean
corpus and passes the axiom audit (propext, Classical.choice, Quot.sound;
no sorry, no native_decide); its Lean proof uses L8953 for the positivity
of the incoming measure and for the completed half descents. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, so the tier stays as recorded. The
[[research/spine_potential/late_source_green/labelled_windows/_index|labelled-window route]]
retains the additional global norm obligation.

**Verification.** The analytic proof carries the universal statement.
The shared
[[research/spine_potential/late_source_green/labelled_windows/evidence/_index|finite evidence]]
checks the boundary identities and actual controls, not the equivalence
by an exhaustive sample.

## Roadmap

The equivalence is proved. Global late-head summability
and L529 remain open.
