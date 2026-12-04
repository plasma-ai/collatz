---
name: theory/g0_cycles/L2715_exact_literal_branch_cylinder
desc: "A fixed positive height branch is one exact dyadic entrance cylinder, including every intermediate literal valuation."
tags: []
sources: []
id: L2715
statement: |
  Let f be positive odd, alpha_0,...,alpha_(r-1) positive integers,
  and q_0,...,q_r nonnegative integers, with r>=1 and
  v_i=alpha_i+q_(i+1)-q_i>=1. Put c=sum(alpha_i), E=sum(v_i),
  and rho(v)=sum_i 3^(r-1-i)*2^(sum_(j<i)v_j). The positive integer
  entrances R_0 whose recurrence
  2^alpha_i R_(i+1)=3R_i+f*2^q_i has v2(R_i)=q_i at all r+1
  phases are exactly the positive members of the residue class
  R_0=2^q_0*((2^E-f*rho(v))*3^(-r) mod 2^(E+1))
  modulo 2^(c+q_r+1). Every division and physical exponent is literal.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:55:18Z
updated: 2026-10-28T05:01:45Z
---

# theory/g0_cycles/L2715_exact_literal_branch_cylinder

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2715_exact_literal_branch_cylinder/_proof|_proof]]: A fixed positive height branch is one exact dyadic entrance cylinder, including every intermediate literal valuation.

***

The congruence decides an entire fixed branch, not only integrality of its
endpoint. Intersecting it with the source entrance interval gives an exact
local operation. Composition still requires a compatible periodic return;
no ordinary-source nonemptiness conclusion is part of this claim.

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
