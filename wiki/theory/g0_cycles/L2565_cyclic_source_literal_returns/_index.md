---
name: theory/g0_cycles/L2565_cyclic_source_literal_returns
desc: "Three consecutive source phases give closed lower-rank rational returns, including full-count cancellation of 186793."
tags: []
sources: []
id: L2565
statement: |
  For the primitive unit-forcing source word (1^12,2,3,7), the harmonic center of its first three actual phases, projected to the upper adjacent native point with denominator 13, gives seed 115/13. Its actual orbit enters a primitive fifteen-cycle of exponent sum 24, conductor 13 and maximum 1853/13, below the original maximum 2188171493/2428309. This cancels the factor 186793 without period collapse. For source 11311213, the arithmetic center of cyclic phases (6,7,0), projected down on its 233-grid, is the actual eight-cycle phase 3209/233; its target maximum is 4201/233<4741/233. Both constructions use source phases only to choose the seed and verify all target edges and closure afterwards. They are rational-source instances, not an ordinary-source supplier.
status: proved
tier: 0
depends_on: ["L2556"]
created: 2026-10-28T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2565_cyclic_source_literal_returns

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2565_cyclic_source_literal_returns/_proof|_proof]]: Three consecutive source phases give closed lower-rank rational returns, including full-count cancellation of 186793.

***

**Standing.** Author-recorded, tier 0. The [[theory/g0_cycles/L2565_cyclic_source_literal_returns/_proof|complete scoped argument]] and exact executable evidence support this claim; no independent review or promotion is asserted.

**Verification.** Run `uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_completion/evidence/main.py`. The universal implications have written proofs; the finite witnesses and stated ranges are recomputed from exact inputs.

**Role and remaining gap.** The [[research/g0_cycles/higher_support_literal_descent/source_completion/_index|source-completion sketch]] still needs a source-conditioned nontrivial ordinary target of lower original primitive rank. This claim does not supply that input.

## Roadmap

The stated finite cyclic-source lower-rank returns are closed at author standing (tier 0; no independent review or Lean formalization). Supplying a uniform source-conditioned nontrivial ordinary target of lower original primitive rank in [[research/g0_cycles/higher_support_literal_descent/source_completion/_index|the source-completion sketch]] remains open.
