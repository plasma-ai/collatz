---
name: theory/spine_potential/paid_excursion/L12970_quadratic_offset_residue_separation
title: "L12970: Quadratic separation of forced-offset source residues"
desc: "Quadratic separation of forced-offset source residues."
tags: []
sources: []
id: L12970
statement: |
  For every positive integer m and every integer N>=1, if a real Gamma
  gives 0<Gamma lambda_u-T^u(m)-1<3/2 for all 0<=u<=N under the
  shortcut map, with lambda_u=3^o_u/2^u, then 16m^2>=2^N.
status: open
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T07:04:49Z
---

# L12970: Quadratic separation of forced-offset source residues

[[theory/spine_potential/paid_excursion/_index|..]]

***

This statement remains open. The finite checks below supply no infinite admission theorem.

The [[research/spine_potential/paid_excursion/offset_admission/source_escape|exact residue recurrence]] is an arithmetic
way to seek this bound. It is equivalent to 16 R_N^2>=2^N for the
least positive source residue of the nonempty length-N offset cylinders.
A violation has m<2^N, so it already occurs at a least residue; larger
representatives cannot violate the inequality.

The default evidence exhausts all positive m<2^46 for every possible
feasible prefix length, by the source-cutoff reduction on the research
page. It finds no violation. This is finite coverage and confers no
tier on the open universal statement.

This bound would imply [[theory/spine_potential/paid_excursion/L12966_forced_offset_integer_escape/_index|escape of each fixed positive original from the forced class]].
It supplies no exclusion of all branching bounded-offset windows or
of unbounded-offset survivors. No necessity from L529 is claimed.

## Verification

[[research/spine_potential/paid_excursion/offset_admission/evidence/_index|The exact original-source evidence]] reconstructs the finite witnesses and controls. It does not establish an open asymptotic bound or confer an independent tier.

## Roadmap

The asserted exclusion or upper bound still needs proof. [[research/spine_potential/paid_excursion/offset_admission/_index|The complete offset-admission sketch]] identifies the remaining original-source estimate and its scope.
