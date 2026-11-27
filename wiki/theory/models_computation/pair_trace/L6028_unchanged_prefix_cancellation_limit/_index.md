---
name: theory/models_computation/pair_trace/L6028_unchanged_prefix_cancellation_limit
desc: "The transported gain-two cancellation has a growing ternary denominator at bounded completion and eventually no gaining integral suffix."
tags: []
sources: []
id: L6028
statement: |
  For the shortcut 3x+1 orbit of one positive integer n, suppose
  an actual prefix is w=a 1^k00, k>=1, where a has length h, count Q
  and carry C_a. Let J_h=(T^h(n)+1)/A_h and chi=(C_a+2^h)/3^Q.
  Replacing w by v=a 1^(k-1)01 has formal relative clock two and
  source (n-chi)/2. If chi has reduced denominator 3^e, then e<=Q
  and 3^e J_h is a positive integer multiple of 2^h. If the orbit
  has finite real completion L, then 3^e>=2^h/L. Along such an
  infinite orbit, every integral suffix of this particular candidate
  has relative clock below one for all sufficiently late splice
  positions h. This conclusion permits arbitrary k at those splices
  and excludes neither early gains nor changed candidate prefixes.
status: proved
tier: 0
depends_on: [L6023]
created: 2026-10-27T02:50:00Z
updated: 2026-10-27T03:09:13Z
---

# theory/models_computation/pair_trace/L6028_unchanged_prefix_cancellation_limit

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6028_unchanged_prefix_cancellation_limit/_proof|_proof]]: The original endpoint places the correction on an integer lattice; bounded completion forces late clearing and loses the fixed gain.

[[theory/models_computation/pair_trace/L6028_unchanged_prefix_cancellation_limit/evidence/_index|evidence/]]: Exact transported cancellation, denominator lattice, legal suffixes and multiplier-specific guards.

***

The [proof](_proof.md) separates a small priced score from the
stronger assertion about every integral suffix. The final assertion
uses the actual clocks tending to infinity; the scalar price alone
would not suffice.

**Dependency role.** [[theory/models_computation/pair_trace/L6023_denominator_price/_index|L6023 identifies the first integral cut and the exact prefix-clock cost]].
The finite-completion premise is stated explicitly rather than imported
for a control map.

## Roadmap

The unchanged-prefix construction has the stated limitation. A
construction changing an early source bit or the endpoint remains
outside it; unrestricted donor supply is open.

## Verification

Author-recorded, tier 0. No independent review or Lean proof is asserted.
The [executable evidence](evidence/_index.md) states its finite scope;
universal conclusions use the written argument.
