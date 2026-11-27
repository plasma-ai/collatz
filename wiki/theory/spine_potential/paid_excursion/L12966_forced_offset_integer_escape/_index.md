---
name: theory/spine_potential/paid_excursion/L12966_forced_offset_integer_escape
title: "L12966: No positive integer in the forced offset class"
desc: "No positive integer in the forced offset class."
tags: []
sources: []
id: L12966
statement: |
  For every positive integer m under the shortcut map T(x)=(3x+1)/2
  for odd x and T(x)=x/2 for even x, there is no real Gamma such that,
  with x_u=T^u(m), o_u the number of preceding odd states and
  lambda_u=3^o_u/2^u, one has 0<Gamma lambda_u-x_u-1<3/2 for every u>=0.
status: open
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T07:04:49Z
---

# L12966: No positive integer in the forced offset class

[[theory/spine_potential/paid_excursion/_index|..]]

***

This statement remains open. The finite checks below supply no infinite admission theorem.

[[theory/spine_potential/paid_excursion/L12964_forced_offset_coding/_index|The forced coding]] makes
this an explicit ordinary-integer admission question for one real
parameter. [[theory/spine_potential/paid_excursion/L12965_bounded_offset_expansion/_index|The complete
expansion identity]] shows that any such admitted orbit would diverge;
therefore L529 implies this exclusion. No logical strictness relative
to L529 has been proved and no keystone classification is asserted.

[[theory/spine_potential/paid_excursion/L12970_quadratic_offset_residue_separation/_index|Quadratic
residue separation]] would suffice, but is stronger than the qualitative
escape needed here. No implication from L529 to that quantitative
supplier is claimed. The exact arithmetic state and its remaining
zero-bit continuation cost are in the research sketch.

## Verification

[[research/spine_potential/paid_excursion/offset_admission/evidence/_index|The exact original-source evidence]] reconstructs the finite witnesses and controls. It does not establish an open asymptotic bound or confer an independent tier.

## Roadmap

The asserted exclusion or upper bound still needs proof. [[research/spine_potential/paid_excursion/offset_admission/_index|The complete offset-admission sketch]] identifies the remaining original-source estimate and its scope.
