---
name: theory/g0_cycles/L1081_integral_sum_half_target_supplier
desc: "An integral changing-height sum coordinate alone does not supply an affine literal half target; an exact positive rational word fails the difference lift."
tags: []
sources: []
id: L1081
statement: |
  For every primitive positive exponent word w of length 2t and total
  2a with D=2^a-3^t>0, suppose all rational cycle values x_i exceed one,
  the absolute half discrepancy changes, and all normalized half sums
  S_i=2^max(-h_i,0)x_i+2^max(h_i,0)x_(i+t) are integers.
  Then there exists a positive exponent word v of length t and total a
  whose starting value rho(v)/D is an affine expression in the S_i
  with coefficients and translation in Z[1/6].
status: refuted
tier: 0
depends_on: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# theory/g0_cycles/L1081_integral_sum_half_target_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1081_integral_sum_half_target_supplier/_refutation|_refutation]]: An integral changing-height sum coordinate alone does not supply an affine literal half target; an exact positive rational word fails the difference lift. Argument and scope.

[[theory/g0_cycles/L1081_integral_sum_half_target_supplier/evidence/_index|evidence/]]: Exact evidence for L1081, with its declared finite domain and limits.

***

The [refutation](_refutation.md) gives the exact scope.
The [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/_index|changing-height reconstruction argument]]
uses this result at its stated link; it does not obtain uniform cycle exclusion.

**Standing.** Author-recorded, tier 0. No independent verification is claimed.

**Evidence.** From the repository root run
`uv run --no-sync python wiki/theory/g0_cycles/L1081_integral_sum_half_target_supplier/evidence/main.py`.
The [evidence specification](evidence/_index.md) distinguishes exact finite
checks from the universal argument.

## Roadmap

There is no open proof obligation in this scoped refutation.
The application to arbitrary fully integral primitive cycle words remains
at the explicit gaps in the linked reconstruction argument.
