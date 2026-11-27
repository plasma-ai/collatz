---
name: theory/g0_cycles/L1076_odd_last_height_change_obstruction
desc: "A return block whose last signed height change is odd cannot have a literal Collatz numerator at its unchanged averaged boundary."
tags: []
sources: []
id: L1076
statement: |
  Let e,f be positive exponent words of the same length n>=2 and
  the same total. Fix an integer h, and set h_j=h+sum_(i<j)(f_i-e_i),
  so h_0=h_n=h. If h_n-h_(n-1) is odd, then
  c=(rho(e)+2^h rho(f))/(1+2^h) is not the numerator rho(v)
  of any nonempty positive exponent word. For odd h, c is not
  3-integral; for even h it is divisible by 3 in Z_(3).
status: proved
tier: 0
depends_on: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# theory/g0_cycles/L1076_odd_last_height_change_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1076_odd_last_height_change_obstruction/_proof|_proof]]: A return block whose last signed height change is odd cannot have a literal Collatz numerator at its unchanged averaged boundary. Argument and scope.

[[theory/g0_cycles/L1076_odd_last_height_change_obstruction/evidence/_index|evidence/]]: Exact evidence for L1076, with its declared finite domain and limits.

***

The [proof](_proof.md) gives the exact scope.
The [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/_index|changing-height reconstruction argument]]
uses this result at its stated link; it does not obtain uniform cycle exclusion.

**Standing.** Author-recorded, tier 0. No independent verification is claimed.

**Evidence.** From the repository root run
`uv run --no-sync python wiki/theory/g0_cycles/L1076_odd_last_height_change_obstruction/evidence/main.py`.
The [evidence specification](evidence/_index.md) distinguishes exact finite
checks from the universal argument.

## Roadmap

There is no open proof obligation in this scoped claim.
The application to arbitrary fully integral primitive cycle words remains
at the explicit gaps in the linked reconstruction argument.
