---
name: theory/g0_cycles/L13140_complete_triple_profile_tests
desc: "Two complete all-shift triple constructors fail on the large native guards and retain the small controls."
tags: []
sources: []
id: L13140
statement: |
  For a positive native source 2^e_i X_(i+1)=g X_i+c, form the
  rotation potentials Z_i^r=2^(E_r(i)-min E_r) X_(i+r), where
  E_r(i)=sum_(j<r)e_(i+j). Consider either (a) the real span of the
  coordinatewise lower, middle and upper profiles of three distinct
  rotations with arbitrary integer dyadic shifts, or (b) the real span
  of A,min(A,B),min(A,C) for such shifted rotations, with any one
  distinguished as A. An output is Z>0 with M_g Z=c*2^H for integer
  H, legal f_i=e_i+H_(i+1)-H_i>=1, and literal rational states Z_i/2^H_i.
  On each of the seven sources specified in the proof, every real
  coefficient and relative dyadic shift in either family is covered
  by a finite exact enumeration. Neither family has a strict
  rational minimum reduction on 11222, 1^7 2^10, bad40, relation40,
  or the multiplier-five cycle through 13. Both have strict native
  integer reductions 23 to 19 on 122 and 17 to 13 on the
  multiplier-five cycle through 17. No assertion covers other
  sources or constructors.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T12:02:00Z
updated: 2026-10-30T12:12:20Z
---

# theory/g0_cycles/L13140_complete_triple_profile_tests

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13140_complete_triple_profile_tests/_proof|_proof]]: Two complete all-shift triple constructors fail on the large native guards and retain the small controls. Complete argument and exact finite domain.

***

**Standing.** Complete author argument with exact finite evidence, tier 0.
No independent examination or proof of L526 is claimed.

The [proof](_proof.md) establishes the stated scope. The
[[research/g0_cycles/source_context_carries/profile_selection/_index|profile-selection sketch]] gives its role in
ordinary minimum descent; the
[[research/g0_cycles/source_context_carries/profile_selection/evidence/_index|portable evidence]] gives the complete
declared input domains and command.

## Roadmap

The two finite constructor tests are complete. A different signed
operation or a source-specific ordinary selector remains open; no
uniform triple obstruction or ordinary cycle exclusion follows.
