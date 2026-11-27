---
name: theory/g0_cycles/L2576_high_order_height_fibre_rigidity
desc: "For coprime counts, multiplicative order greater than twice the height span forces equal translated height-residue multisets to be rotations."
tags: []
sources: []
id: L2576
statement: |
  Let m>1 be odd, K>=2, A>K and gcd(K,A)=1. Let Q>1 divide |2^A-m^K|, choose integers i0,j0 with A*j0-K*i0=1, and let g=2^i0*m^(-j0) modulo Q have order o. For a positive exponent word w of length K and sum A, define h_j=A*j-K*sum_(i<j) w_i. If o>2*(K-1)*(A-K), then any two such words whose multisets of h_j modulo o agree up to translation are rotations of one another. The theorem concerns height-residue multisets, not equality of their power sums or arbitrary admitted target words.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T11:25:56Z
updated: 2026-10-28T11:25:56Z
---

# theory/g0_cycles/L2576_high_order_height_fibre_rigidity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2576_high_order_height_fibre_rigidity/_proof|_proof]]: For coprime counts, multiplicative order greater than twice the height span forces equal translated height-residue multisets to be rotations.

***

**Standing.** Author-recorded, tier 0. No independent verification or promotion is asserted.

The [proof](_proof.md) gives the argument and its exact scope. The
[[research/g0_cycles/higher_support_literal_descent/source_rules/height_codes|construction and controls]] develop its role in the
[[research/g0_cycles/higher_support_literal_descent/source_rules/_index|whole-target sketch]]. The ordinary-source supplier remains open.

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_rules/evidence/main.py`.
The [[research/g0_cycles/higher_support_literal_descent/source_rules/evidence/_index|evidence index]] specifies exact inputs and coverage.
Finite replay supplements the written proof and confers no independent tier.

## Roadmap

The stated theorem has no open clause. Universal ordinary-source descent is
a separate open condition in the linked sketch.
