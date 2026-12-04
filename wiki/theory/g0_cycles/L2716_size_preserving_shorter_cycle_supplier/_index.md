---
name: theory/g0_cycles/L2716_size_preserving_shorter_cycle_supplier
desc: "Full unit U and source values above the forcing do not guarantee any shorter cycle whose minimum remains above that forcing."
tags: []
sources: []
id: L2716
statement: |
  For every positive odd f coprime to three, let x be a primitive
  positive odd integer 3x+f cycle with totals (2t,2a), gcd(x_0,f)=1,
  3^t<2^a<4^t, and minimum greater than f. Define
  h_i=sum_(j<t)e_(i+j)-a, H_i=abs(h_i), ell_i=max(-h_i,0),
  r_i=max(h_i,0), and U_i=(2^ell_i*x_i-2^r_i*x_(i+t))/f.
  If H is nonconstant and all U_i are integers, the same 3x+f map
  has a positive odd integer cycle of primitive period less than 2t
  whose minimum is greater than f. Ordinary unit S and global source
  leastness are not assumed in this proposed supplier.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T04:55:18Z
updated: 2026-10-28T05:01:45Z
---

# theory/g0_cycles/L2716_size_preserving_shorter_cycle_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2716_size_preserving_shorter_cycle_supplier/_refutation|_refutation]]: Full unit U and source values above the forcing do not guarantee any shorter cycle whose minimum remains above that forcing.

***

The forcing-251 source of primitive period 50 and total 80 has minimum
1445 and full unit U. There is no positive cycle of any period below 50
whose minimum exceeds 251. A shorter nonfixed cycle does exist, of period
40 and minimum 91. The failure is therefore the size-preserving output
condition, not the existence of every possible shorter cycle.

The two empty half cells are already established in
[[theory/g0_cycles/L2113_forcing_covariant_half_cell_descent/_index|L2113's forcing-covariant refutation]].
This claim extends the forcing-251 exclusion to all smaller periods and
all exponent totals compatible with the size requirement. No duplicate
half-cell claim is made.

**Standing.** Author-recorded refuted, tier 0. No independent verification
or solution of the complete ordinary-unit half-target implication is asserted.

The [refutation](_refutation.md) establishes the stated result. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/cyclic_selection/evidence/_index|shared executable evidence]] states the exact checks,
inputs, full command, and limits. Run its evidence/main.py from the repository
root to reproduce the finite calculations.

## Roadmap

The stated claim has no remaining mathematical obligation at author standing.
The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/cyclic_selection/_index|cyclic selection argument]] retains the open ordinary-source
supplier; the result here does not discharge it.
