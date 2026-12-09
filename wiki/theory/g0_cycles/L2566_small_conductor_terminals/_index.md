---
name: theory/g0_cycles/L2566_small_conductor_terminals
desc: "Exact bounded-period censuses give terminal rank controls for conductors 31 and 59."
tags: []
sources: []
id: L2566
statement: |
  For the ordinary accelerated 3x+31 map, the only positive odd cycles of primitive period at most twelve are the fixed point 31 and the twelve-cycle (13,35,17,41,77,131,53,95,79,67,29,59). For 3x+59, the cycles of primitive period at most six are the fixed point 59 and six primitive six-cycles, with maxima 559,571,751,775,967,1399. Thus the displayed conductor-31 rational unit cycle has no lower nontrivial target with conductor dividing 31, and the ordinary offset-59 six-cycle of maximum 559 has no lower nontrivial rank target for that offset. These are exact finite controls, not obstructions to the ordinary unit-forcing supplier.
status: proved
tier: 0
depends_on: ["L2558"]
created: 2026-10-28T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2566_small_conductor_terminals

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2566_small_conductor_terminals/_proof|_proof]]: Exact bounded-period censuses give terminal rank controls for conductors 31 and 59.

***

**Standing.** Author-recorded, tier 0. The [[theory/g0_cycles/L2566_small_conductor_terminals/_proof|complete scoped argument]] and exact executable evidence support this claim; no independent review or promotion is asserted.

**Verification.** Run `uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_completion/evidence/main.py`. The universal implications have written proofs; the finite witnesses and stated ranges are recomputed from exact inputs.

**Role and remaining gap.** The [[research/g0_cycles/higher_support_literal_descent/source_completion/_index|source-completion sketch]] still needs a source-conditioned nontrivial ordinary target of lower original primitive rank. This claim does not supply that input.

## Roadmap

The stated bounded-period terminal rank controls for conductors 31 and 59 are closed at author standing (tier 0; no independent review or Lean formalization). Supplying a general source-conditioned nontrivial ordinary target of lower original primitive rank in [[research/g0_cycles/higher_support_literal_descent/source_completion/_index|the source-completion sketch]] remains open.
