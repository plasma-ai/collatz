---
name: theory/spine_potential/paid_excursion/L8986_positive_restart_price_barrier
desc: "Positive convex combinations of restarted power prices need not pay the original source."
tags: []
sources: []
id: L8986
statement: |
  Fix real alpha,theta>=0. For all sufficiently large H, let
  m=2^(H+1)-1. Every cut q=1,...,H lies in a fully relative-live
  all-odd prefix, but the upper price obtained by restarting
  lambda_t<=(source+1)^alpha*(t+1)^theta at x_q, including its
  incoming multiplier, is strictly greater than the same proposed original
  price at H. Its ratio is
  L(q,H)=(3/2)^((1+alpha)q)*((H-q+1)/(H+1))^theta>1.
  No arithmetic or geometric convex combination of these restarted prices
  is at most the original price. This statement concerns the algebra of
  those prices and does not assume their universal validity.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:25:59Z
updated: 2026-10-28T02:25:59Z
---

# theory/spine_potential/paid_excursion/L8986_positive_restart_price_barrier

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L8986_positive_restart_price_barrier/_proof|_proof]]: Proof of L8986.

***

The same cost defect occurs on short actual positive sources; it is not
solely a moving-source phenomenon. The source-linear closure has minimum
loss 6/5 over every admitted nonzero integer cut of m=27,u=44.
It leaves [[theory/spine_potential/paid_excursion/L8989_linear_original_source_price/_index|the original bound]] open and excludes no signed
overlap argument using additional information.


## Verification

Author-recorded proof; no independent verification tier is asserted. Read [the complete argument](_proof.md). Finite witnesses are replayed by [[research/spine_potential/paid_excursion/evidence/_index|the shared exact evidence]], whose scope is finite. From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/evidence/main.py`.

## Roadmap

The stated proposition has no open proof obligation at author standing. [[research/spine_potential/paid_excursion/_index|The whole-target sketch]] keeps the missing original-source upper charge separate from these results.
