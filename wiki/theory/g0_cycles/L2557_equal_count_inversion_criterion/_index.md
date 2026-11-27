---
name: theory/g0_cycles/L2557_equal_count_inversion_criterion
desc: "Equal-count inversions are mixed-sign arc-count fibres and require an interior count ratio."
tags: []
sources: []
id: L2557
statement: |
  Let x_i be a positive primitive mx+b odd cycle with m>=3 odd, b>0,
  period K, exponent word a_i and total A. Write S_i(d)=sum_{t=0}^{d-1}a_{i+t}
  and Delta_i(d)=x_{i+d}-x_i with cyclic indices. There is no equal-count
  order inversion between proper arcs if and only if sign(Delta_i(d)) is
  constant on each nonempty S_i(d) fibre for every 0<d<K. A mixed-sign
  fibre of value s requires 1<2^s/m^d<2^A/m^K. In particular, when no
  such (d,s) exists, every positive word with counts (K,A) has no such inversion.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T02:41:47Z
---

# theory/g0_cycles/L2557_equal_count_inversion_criterion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2557_equal_count_inversion_criterion/_proof|_proof]]: Equal-count inversions are mixed-sign arc-count fibres and require an interior count ratio.

***

**Standing.** Author-recorded proof, tier 0, in [[theory/g0_cycles/L2557_equal_count_inversion_criterion/_proof|the complete scoped argument]]. No independent verification is asserted.

**Verification.** Run `uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_refinement/evidence/main.py` for the exact witnesses and finite controls. Universal implications rest on the written proof.

## Roadmap

The stated claim is complete at author standing. The [[research/g0_cycles/higher_support_literal_descent/source_refinement/_index|source-refinement sketch]] still lacks a changed nontrivial ordinary target of lower original rank; this result does not supply it.
