---
name: theory/g0_cycles/L2175_population_integer_closure
desc: >-
  L2175: Corrected moment representations, forced integrality at multiplier-power mass, and a fixed-clock denominator alternative.
tags: []
sources: []
id: L2175
statement: >-
  Let m>=3 and c be odd integers and let Y be a positive odd-integer cycle m y_i+c=2^(e_i)y_(i+1). A positive periodic affine trajectory Z admits nonnegative mass-one corrected weights with zero-mass, zero-value corrections exactly when each (z_t,2^(f_t)) lies in conv{(y_i,2^(e_i))}. If the weights are signed integer populations divided by a fixed mass r=m^h and both moments and every shared successor row hold, every path mean after h edges is an odd integer; in particular every recurrent mean is an odd integer. Alternatively, for fixed target length K and exponent total E, weights on integer Y with denominators coprime to D=2^E-m^K force every periodic target mean to be an odd integer. Neither construction asserts a new cycle.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T22:12:40Z
---

# theory/g0_cycles/L2175_population_integer_closure

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2175_population_integer_closure/_proof|_proof]]: Complete author-recorded proof, with exact hypotheses, controls and limitations.

***

The [proof](_proof.md) gives the exact argument and its scope. This is an
author-recorded result, tier 0; it has no independent review or Lean warrant.
It supplies no whole-target solution of L526.

The [[research/g0_cycles/shared_integer_values/moment_closure/_index|moment-closure sketch]] states how this result changes
the attempted integer cycle replacement and what remains unproved.

**Evidence.** The proof is self-contained. The linked research page supplies
exact calibration controls and their rerunnable checks, without treating a
finite calibration as the proof of the quantified statement.

## Roadmap

The stated result is complete at author standing. The linked research sketch
retains the separate unit-specific recurrence or closed-return obligation.
