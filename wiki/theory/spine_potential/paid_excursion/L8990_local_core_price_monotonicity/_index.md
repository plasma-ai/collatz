---
name: theory/spine_potential/paid_excursion/L8990_local_core_price_monotonicity
desc: "A local core-price potential is not nonincreasing even on aligned live times."
tags: []
sources: []
id: L8990
statement: |
  For every positive shortcut original m, let x_u=T^u(m), lambda_u=3^o_u/2^u,
  and sigma be the first coefficient dip. Define K(x)=(3/2)^a*(b+1)^(2/3)*(d+1)
  from x+1=2^a*3^b*d, gcd(d,6)=1, and W_u=lambda_u*K(x_u)/(u+1).
  For all multiples of four u with u+4<sigma, W_(u+4)<=W_u.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T02:25:59Z
updated: 2026-10-28T02:25:59Z
---

# theory/spine_potential/paid_excursion/L8990_local_core_price_monotonicity

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L8990_local_core_price_monotonicity/_refutation|_refutation]]: Refutation of L8990.

***

The local potential would be sufficient for [[theory/spine_potential/paid_excursion/L8988_original_source_core_price/_index|the original-source price]],
but it pays newly created primitive cores as though they were new originals.
The failure of this potential is not a counterexample to L8988.


## Verification

Author-recorded refutation; no independent verification tier is asserted. Read [the complete argument](_refutation.md). Finite witnesses are replayed by [[research/spine_potential/paid_excursion/evidence/_index|the shared exact evidence]], whose scope is finite. From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/evidence/main.py`.

## Roadmap

The stated proposition has no open proof obligation at author standing. [[research/spine_potential/paid_excursion/_index|The whole-target sketch]] keeps the missing original-source upper charge separate from these results.
