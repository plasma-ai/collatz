---
name: theory/g0_cycles/L2717_positive_cyclic_carry_normalization
desc: "Positive cyclic integer carries terminate at the greatest bounded-forcing fixed vector in the seed residue class."
tags: []
sources: []
id: L2717
statement: |
  Let t>=1, alpha_i>=1, f be a positive odd integer, and R_i be
  positive integers indexed modulo t, with
  G_i=(2^alpha_i*R_(i+1)-3R_i)/f positive integers. While some
  G_i>2^alpha_i, put z=floor((G_i-1)/2^alpha_i) and replace
  R_(i+1) by R_(i+1)-f*z, G_i by G_i-2^alpha_i*z, and
  G_(i+1) by G_(i+1)+3z (combine the updates if t=1).
  Every such sequence terminates with positive integer R,G and
  1<=G_i<=2^alpha_i. The terminal R is independent of update order:
  it is the greatest fixed vector below the seed of the maps which
  send R_i to the least positive y congruent to the seed R_(i+1)
  modulo f with 2^alpha_i*y>3R_i. Put a=sum(alpha),
  D=2^a-3^t and c_i=3^(t-1-i)*2^(sum_(j<i)alpha_j).
  Then D>0, D*R_0=f*sum_i c_i*G_i throughout, and at termination
  R_0<=floor(f*sum_i c_i*2^alpha_i/D). No power-forcing or literal
  target conclusion is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:55:18Z
updated: 2026-10-28T05:01:45Z
---

# theory/g0_cycles/L2717_positive_cyclic_carry_normalization

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2717_positive_cyclic_carry_normalization/_proof|_proof]]: Positive cyclic integer carries terminate at the greatest bounded-forcing fixed vector in the seed residue class.

***

The operation keeps a positive periodic integer state and its complete
conductor. It provides a canonical bounded-forcing state inside each
seed residue class. Its terminal coefficients may be nonpowers, or may
be powers with an illegal physical exponent. These acceptance conditions
are separate from termination.

**Standing.** Author-recorded proved, tier 0. No independent verification
or solution of the complete ordinary-unit half-target implication is asserted.

The [proof](_proof.md) establishes the stated result. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/cyclic_selection/evidence/_index|shared executable evidence]] states the exact checks,
inputs, full command, and limits. Run its evidence/main.py from the repository
root to reproduce the finite calculations.

## Roadmap

The stated claim has no remaining mathematical obligation at author standing.
The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/cyclic_selection/_index|cyclic selection argument]] retains the open ordinary-source
supplier; the result here does not discharge it.
