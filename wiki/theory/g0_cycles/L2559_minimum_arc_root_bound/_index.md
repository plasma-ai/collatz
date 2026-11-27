---
name: theory/g0_cycles/L2559_minimum_arc_root_bound
desc: "Deleting the minimum outgoing edge gives a positive complementary root below b(K-1), with conductor cancellation when that exponent is one."
tags: []
sources: []
id: L2559
statement: |
  Let b>0 and let x_i be a positive primitive 3x+b odd cycle with K>1
  phases, minimum n=x_0, exponent word a_i and total A. The complementary
  K-1 arc from x_1 to n has a fixed root z satisfying 0<z<n and z<b*(K-1).
  If a_0=1, its determinant is coprime to 2^A-3^K. For odd integer b and
  source reduced denominator q, native projection using their common
  conductor therefore has denominator one in this case. When also b=1, these
  integer projected seeds are at most K. A nontrivial ordinary source
  has a_0=1. No nontrivial return of a projected seed is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T02:41:47Z
---

# theory/g0_cycles/L2559_minimum_arc_root_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2559_minimum_arc_root_bound/_proof|_proof]]: Deleting the minimum outgoing edge gives a positive complementary root below b(K-1), with conductor cancellation when that exponent is one.

***

**Standing.** Author-recorded proof, tier 0, in [[theory/g0_cycles/L2559_minimum_arc_root_bound/_proof|the complete scoped argument]]. No independent verification is asserted.

**Verification.** Run `uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_refinement/evidence/main.py` for the exact witnesses and finite controls. Universal implications rest on the written proof.

## Roadmap

The stated claim is complete at author standing. The [[research/g0_cycles/higher_support_literal_descent/source_refinement/_index|source-refinement sketch]] still lacks a changed nontrivial ordinary target of lower original rank; this result does not supply it.
