---
name: theory/g0_cycles/L2548_formal_polynomial_return_counts
desc: "A nonconstant coefficientwise polynomial intertwining of affine odd-map returns multiplies both word counts by its degree."
tags: []
sources: []
id: L2548
statement: |
  Fix an odd integer m>1. Let Rw(z)=m^K*2^(-A)*z+c and
  Rv(z)=m^k*2^(-a)*z+d be affine return maps, where K,A,k,a
  are positive integers and c,d are rational. If a nonconstant
  polynomial P in Q[z] satisfies Rv composed with P equals P
  composed with Rw as polynomials and has degree e, then k=e*K
  and a=e*A. In particular identical displayed counts force e=1.
  Equality only at an evaluated source point is not a hypothesis
  sufficient for this conclusion.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T20:31:59Z
---

# theory/g0_cycles/L2548_formal_polynomial_return_counts

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2548_formal_polynomial_return_counts/_proof|_proof]]: Leading coefficients force the count relation; a pointwise quadratic identity shows why evaluated source relations are outside its scope.

***

**Standing.** Author-recorded proof, tier 0, in [_proof.md](_proof.md).
Constant polynomials are excluded. The counts are those of the displayed
returns, not necessarily primitive periods.

**Verification.** From the repository root run
`uv run --no-sync python wiki/research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/evidence/main.py --only source-algebra`.
This propagates a quadratic around the explicit source words and checks
the distinction between formal incidence and incidence at source phases.
The general statement follows by comparing leading coefficients.

## Roadmap

The formal implication is complete at author standing. The
[[research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/selection_limits|source-evaluated polynomial construction]]
lies outside its hypotheses; this claim does not rule out such constructions.
