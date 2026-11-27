---
name: theory/g0_cycles/nonlinear_supported_generation/L9109_anchored_cross_ratio_rows
desc: "Signed cross-ratio gaps, a whole-run obstruction and exact ordinary half-row generation from the two fixed anchors."
tags: []
sources: []
id: L9109
statement: |
  For four distinct nonzero integer inputs a<b<c<e let A=(b-a)(e-c),
  B=(c-b)(e-a), g=gcd(A,B), U=A/g, V=B/g and W=U+V. The six
  cross-ratios of r(n)=(3n+d)/(3n), d nonzero, are W/U,W/V,U/W,V/W,
  -U/V,-V/U. If one equals a primitive integer row ratio r(x), then
  |d| lies in {U,V} for a positive ratio and equals W for a negative
  ratio. Ordinary offset 1 has no negative-ratio case. If x>1 and
  y=(3x+1)/2^a>1 is an actual ordinary odd row with a=1 or 2, the
  quartet {-1,1,x,y} has reduced pair {1,3z}, where z=(x-1)/2 for
  a=1 and z=(x+1)/2 for a=2. The candidate z is odd; eligibility
  requires 3 not dividing z and payment of z and T(z) on the original
  support. On the ordinary path 2639 to first 5 this gives the paid
  row 107->161 outside the quadratic span of the source and anchors,
  with paid continuation through 121 into source state 91. Any four
  selected states within a constant-exponent affine geometric run
  have both 2 and 3 in U and neither in V or W, and cannot generate
  an eligible primitive odd multiplier-3 row in an odd world coprime
  to 3. None of these statements forces a closed ordinary target.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T15:32:45Z
updated: 2026-10-28T15:32:45Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9109_anchored_cross_ratio_rows

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9109_anchored_cross_ratio_rows/_proof|_proof]]: Reduced signed gaps, nonconsecutive constant-run rejection and the supported anchored ordinary character escape.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) includes
the signed gap qualification, source-run limitation, literal anchored
construction and exact ordinary-path witness. No independent review or
solution of L526 is asserted.

The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/_index|anchored-packet sketch]]
uses these rows as candidate inputs; support and a useful cyclic cover
remain separate obligations. L9107's positive-input, positive-top gate
is a compatible restricted statement, not an all-six signed gate.

## How to verify

Read the proof and run the
[[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/evidence/_index|exact witnesses and controls]]
from the repository root:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/evidence/main.py

The general identities are proved algebraically, not by their finite panels.

## Roadmap

The stated formulas and witnesses are closed at author standing.
Ordinary periodicity has not been shown to pay the generated half-rows
or force a smaller nontrivial closed component.
