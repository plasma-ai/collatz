---
name: theory/models_computation/pair_trace/L7788_height_compatible_matching
desc: "An adjacent-height threshold deficit gives the exact matching rank and weighted source payment for ordered carry eligibility."
tags: []
sources: []
id: L7788
statement: |
  Let n>=1. Let J be a finite multiset of distinct job copies with heights
  0,...,n, real thresholds t(v) and nonnegative weights a(v). Let S be a
  finite set of source slots with heights 0,...,n-1 and real values s(m).
  Fix delta_j>=0. A job of height o can use a slot of height j precisely
  when (o=j and s<=t) or (o=j+1 and s+delta_j<=t).
  For A subset J, let A_o(t) and S_j(t) count jobs of height o and slots
  of height j up to t. Put
  D(A)=max_{t_0,...,t_n}[sum_o A_o(t_o)-
  sum_{j=0}^{n-1} S_j(max(t_j,t_{j+1}-delta_j))], allowing empty thresholds.
  Then the maximum size of an injectively assignable subset of A is
  |A|-D(A). The maximum total assigned weight is
  integral_0^infinity (|A_u|-D(A_u))du, where A_u={v:a(v)>=u}.
status: proved
tier: 0
lean: Collatz.L7788.claim
depends_on: []
created: 2026-10-28T04:29:02Z
updated: 2026-11-25T01:24:40Z
---

# theory/models_computation/pair_trace/L7788_height_compatible_matching

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7788_height_compatible_matching/_proof|_proof]]: Proof of L7788: An adjacent-height threshold deficit gives the exact matching rank and weighted source payment for ordered carry eligibility.

***

The [proof](_proof.md) derives the rank formula by augmenting paths and
initial-segment neighborhoods. It is author-recorded, tier 0.

The [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/ordered_matching|arithmetic application]]
uses $\delta_j=2^{n-1}/3^{j+1}$ and preceding prefixes of the same ordinary
integer sources. The rank identity alone gives no uniform Collatz budget.

**Standing.** The declaration named in the `lean:` field,
`Collatz.L7788.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). The Lean
proof obtains the rank formula from Hall's theorem with dummy slots rather
than augmenting paths. No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the card
stays author-recorded (tier 0).

## Verification

The [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/evidence/_index|shared exact evidence entry point]] checks every child
window at depths 8, 10 and 12. Independent unweighted matching and vertex
covers verify every benefit level at depth 8, and threshold-cut integration
agrees with weighted greedy at depths 8 and 10. The all-depth finite
combinatorial theorem is proved in the argument, not inferred from tests.

## Roadmap

The exact rank and payment identities are closed. Their arithmetic
head estimate remains open.
