---
name: theory/g0_cycles/nonlinear_supported_generation/L9114_rational_cover_hard_instance
desc: "A rational cycle above5 has no smaller same-ratio target in the denominator classes of dyadic affine chains or quadratic identity covers."
tags: []
sources: []
id: L9114
statement: |
  The word w=(1,2,1,2,2) gives the positive rational ordinary cycle
  (319,485,367,557,421)/13, with all states>5 and clock ratio8/5.
  Among positive odd rational cycles with reduced denominator dividing13
  and maximum<557/13, the only cycles are(1/13) and(1), of clock ratios4
  and2. Hence no finite chain of dyadic affine boundary transfers can
  produce a smaller same-ratio periodic target from w. Among such cycles
  with reduced denominator dividing169 there are exactly four cycles,
  with (minimum numerator,maximum numerator,length,total exponent) equal
  to (11,173,9,24), (13,13,1,4), (17,2117,23,44), (169,169,1,2), using
  the common denominator169. None has ratio8/5. Consequently a closed
  quadratic polynomial functional-identity cover with dyadic coefficients
  cannot give strict maximum descent from w, at any target winding.
  These rational counterexamples do not refute an integer-source supplier.
status: proved
tier: 0
depends_on: [L9102]
created: 2026-10-28T19:10:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9114_rational_cover_hard_instance

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9114_rational_cover_hard_instance/_proof|_proof]]: A rational cycle above5 has no smaller same-ratio target in the denominator classes of dyadic affine chains or quadratic identity covers.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
stated argument and its exact scope. No independent or Lean review is claimed.

**Conventions.** Ordinary names the additive constant 1. An odd rational
state has odd numerator and denominator in lowest terms; its row exponent
is v2(3x+1)>0. A dyadic coefficient belongs to Z[1/2]. Rational sources
are not ordinary integer sources.

The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/_index|source-conditioned carry sketch]] explains which
construction this result constrains and keeps ordinary source selection
and frozen-support payment open.

## Evidence

Run the [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/evidence/_index|exact witnesses and complete finite graph checks]]:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/evidence/main.py

## Roadmap

The stated rational-cover obstruction is closed at author standing (tier 0; no independent review or Lean formalization). Ordinary source selection and frozen-support payment remain open in [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/_index|the source-conditioned carry sketch]]. This result does not prove L526 or supply a smaller ordinary cycle.
