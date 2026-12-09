---
name: theory/models_computation/L9564_distinct_valuation_reset
desc: "Distinct positive integer Collatz prefixes permit arbitrarily large two-step replenishment of the valuation v2(x+1)."
tags: []
sources: []
id: L9564
statement: |
  For each odd integer B>=3 let x=(2^(B+2)-5)/3, v=2*(2^B-1),
  and y_j=3^j*2^(B-j)-1 for 0<=j<=B. Then x,v,y_0,...,y_B
  is a pairwise distinct native positive shortcut Collatz path with B+2
  steps and B+1 odd inputs, v2(x+1)=1 and v2(y_0+1)=B.
  Thus distinctness does not impose a bounded two-step reset of v2(x+1).
  This family is not a counterexample to an exponential original-source floor.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T13:15:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/L9564_distinct_valuation_reset

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9564_distinct_valuation_reset/_proof|_proof]]: Distinct positive integer Collatz prefixes permit arbitrarily large two-step replenishment of the valuation v2(x+1).

***

Author-recorded theorem, tier 0. The [[theory/models_computation/L9564_distinct_valuation_reset/_proof|proof]] gives the argument.

The [[research/record_depth_duality/escaping_images/cutoff_windows/_index|cutoff-window sketch]] states the conditional consumer and the exact remaining inputs. Its [[research/record_depth_duality/escaping_images/cutoff_windows/evidence/_index|executable evidence]] checks native witnesses and finite tests; it supplies no asymptotic premise or independent verification.

## Roadmap

The stated unbounded two-step $v_2(x+1)$ replenishment construction is closed at author standing (tier 0; no independent review or Lean formalization). Resolving the remaining cofinal escape inputs in [[research/record_depth_duality/escaping_images/cutoff_windows/_index|the cutoff-window sketch]] remains open.
