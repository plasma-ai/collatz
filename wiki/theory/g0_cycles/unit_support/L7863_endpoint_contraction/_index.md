---
name: theory/g0_cycles/unit_support/L7863_endpoint_contraction
desc: |
  Endpoint gcd contraction preserves literal unit rows and support, but transitive natural matching gives only the original cycle.
tags: []
sources: []
id: L7863
statement: |
  Fix odd m>=3 and c in {-1,1}. For positive odd states n,t of one
  integer orbit segment or cycle of x->oddpart(m*x+c), let g=gcd(n,t).
  If 2^e*t-m*n=c*g with e>=1,
  then x=n/g,y=t/g form a literal positive odd unit row
  m*x+c=2^e*y using only the original prime support.
  On a primitive unit cycle n_i and a permutation sigma, accepted
  quotient rows with g_i=gcd(n_i,n_sigma(i)) join in the natural
  sigma order exactly when g_i=g_sigma(i). If sigma is transitive,
  all g_i=1 and sigma is the original successor permutation.
status: proved
tier: 0
lean: Collatz.L7863.claim
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-11-25T01:24:40Z
---

# theory/g0_cycles/unit_support/L7863_endpoint_contraction

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7863_endpoint_contraction/_proof|_proof]]: Author proof with exact hypotheses, witnesses and limitations.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not
been independently reviewed. The declaration named in the `lean:` field,
`Collatz.L7863.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded. This is an intermediate result, not a
cycle-exclusion theorem.

The proposition concerns natural permutation matching. It does not exclude arbitrary matching among newly created quotient vertices.



**How to verify.** Read the proof and run the shared
[exact evidence](../L7862_dense_rejected_products/evidence/_index.md) from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7862_dense_rejected_products/evidence/main.py

The evidence checks explicit witnesses and stated finite domains; the
universal assertions rest on the written proof.

## Roadmap

The stated proposition is proved at author standing. Its role and the
remaining cycle-specific forcing gap are recorded in
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/generation_limits|the generation and matching analysis]].
No implication from finite null tests to a universal supplier is asserted.
