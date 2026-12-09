---
name: theory/g0_cycles/nonlinear_supported_generation/L9116_divisor_return_carry_limits
desc: "Source-divisor return carries are integral but may fail word decoding; two consecutive ordinary windows admit only the identity common affine repair."
tags: []
sources: []
id: L9116
statement: |
  For an ordinary positive odd source block u from x to x', with
  both endpoints divisible by an odd d>1, d divides its carry C_u.
  A word v of the same length l and exponent sum A satisfies
  T_v(t/d)=T_u(t)/d as a functional identity exactly when C_v=C_u/d.
  If such v exists, all its intermediate target states are positive odd
  integers with exact exponents. This carry membership need not hold:
  for d=3+2^a, any source multiple of d whose first exponent is a returns
  to a multiple of d after two steps and has quotient carry1, below the
  least two-letter carry5. Finally, on source blocks(5,1) and(1,5), the
  only common rational affine functional boundary with nonzero slope,
  same-clock word partners and an integral image of their endpoint5 is
  the identity. These statements concern local blocks, not a universal
  ordinary cyclic-source supplier or support theorem.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T19:10:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9116_divisor_return_carry_limits

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9116_divisor_return_carry_limits/_proof|_proof]]: Source-divisor return carries are integral but may fail word decoding; two consecutive ordinary windows admit only the identity common affine repair.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
stated argument and its exact scope. No independent or Lean review is claimed.

The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/_index|source-conditioned carry sketch]] explains which
construction this result constrains and keeps ordinary source selection
and frozen-support payment open.

## Evidence

Run the [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/evidence/_index|exact witnesses and complete finite graph checks]]:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/evidence/main.py

## Roadmap

The stated divisor-return carry and common-repair obstruction is closed at author standing (tier 0; no independent review or Lean formalization). Ordinary source selection and frozen-support payment remain open in [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/_index|the source-conditioned carry sketch]]. This result does not prove L526 or supply a smaller ordinary cycle.
