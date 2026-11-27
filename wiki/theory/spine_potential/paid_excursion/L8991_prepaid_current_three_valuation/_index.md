---
name: theory/spine_potential/paid_excursion/L8991_prepaid_current_three_valuation
desc: "Prepaying the current run and all current three-factors exceeds the original core budget."
tags: []
sources: []
id: L8991
statement: |
  For every positive shortcut original m with m+1=2^a0*3^b0*d0,
  gcd(d0,6)=1, let x_u+1=2^a_u*3^b_u*d_u. At every aligned time
  0<=u<sigma(m),
  lambda_u*(3/2)^a_u*(b_u+1)^(2/3)/(u+1)
      <=(3/2)^a0*(b0+1)^(2/3)*(d0+1).
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T02:25:59Z
updated: 2026-10-28T04:56:08Z
---

# theory/spine_potential/paid_excursion/L8991_prepaid_current_three_valuation

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L8991_prepaid_current_three_valuation/_refutation|_refutation]]: Refutation of L8991.

***

This attempted repair omits the new primitive-core factor but charges
three-factors generated along the orbit again. It is stronger than
[[theory/spine_potential/paid_excursion/L8988_original_source_core_price/_index|the refuted original-source estimate]] and is false.


## Verification

Author-recorded refutation; no independent verification tier is asserted. Read [the complete argument](_refutation.md). Finite witnesses are replayed by [[research/spine_potential/paid_excursion/evidence/_index|the shared exact evidence]], whose scope is finite. From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/evidence/main.py`.

## Roadmap

The stated proposition has no open proof obligation at author standing. [[research/spine_potential/paid_excursion/_index|The whole-target sketch]] keeps the missing original-source upper charge separate from these results.
