---
name: theory/g1_tower/L12575_prescribed_value_cap_repair
title: The complete prescribed-value cap fiber
desc: |
  The literal m3 control requires multiplier nine and has exact original-value fiber minimum 350, while a different selected class costs 8/3.
tags: []
sources: []
id: L12575
statement: |
  For the complete literal source prefix (c0,c1,c2,c3)=(1,0,6,8), native order m=3 and actual positive source C=231, the source-image ideal is 192 Z. For S=X-1-6z^2-8z^3 the least positive k such that k S(rho,-C) is a native source value is nine. The minimum full weighted norm among all native forms with I_3(A)=-19200 is 350. For the actual same-prefix family C=2^r-25, r>=10, the image ideal and multiplier remain 192 and nine, and every form preserving that multiplied value has the lower bound (C8). In contrast z(X-1)^2 always has contact at least five, norm 8/3, and nonzero source value. The head (1,0) has no integral native lift at this prefix.
status: proved
tier: 0
depends_on: [L12573]
created: 2026-10-30T03:48:27Z
updated: 2026-10-30T03:48:27Z
---

# The complete prescribed-value cap fiber

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12575_prescribed_value_cap_repair/_proof|_proof]]: The literal m3 control requires multiplier nine and has exact original-value fiber minimum 350, while a different selected class costs 8/3.

***

The [proof](_proof.md) includes the entire fiber parameterization, not merely a lattice-search upper bound. The source-value multiplier includes the ternary denominator and the full image ideal.

**Dependency role.** [[theory/g1_tower/L12573_complete_integral_quadratic_lifts/_index|The complete-lift result]] supplies the captured correction description and its weighted division price; the minimum-350 fiber is then parameterized explicitly.

**Standing.** Author-recorded, tier 0. The argument and exact finite checks have no independent review or formal-verification warrant.

**Area frame.** [[theory/g1_tower/_index|The tower chapter frames the present-dominated depth problem]].

**Research role.** [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/_index|The integral-block sketch uses this result at its stated scope]].

**Evidence.** [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|the complete integral-block evidence]] gives the shared replay command, retained inputs and limitations.

## Roadmap

The stated result is proved at author standing. It supplies no cofinal actual-H1 selected-price bound.
