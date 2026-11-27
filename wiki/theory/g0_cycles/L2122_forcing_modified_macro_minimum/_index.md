---
name: theory/g0_cycles/L2122_forcing_modified_macro_minimum
desc: "A forcing-modified family has an explicit global minimum among every fixed-count macro rearrangement and no one-run or two-run integral endpoint."
tags: []
sources: []
id: L2122
statement: |
  Put p=3^12,q=2^17,s=3^10,r=2^16,K=111031013. For n=59+6j,
  j>=0, set D=q^4*r^n-p^4*s^n and d=D/7. Use
  A_W(W)=(pW+dK)/q, B_W(W)=sW/r, or the corresponding literal
  maps A_Y(Y)=(pY+607537d)/q, B_Y(Y)=(sY+70025d)/r.
  Among all ordinary closed words with four As and n Bs, the word
  A^2 B A B^2 A B^(n-3), cut before its first A, has the unique least
  minimum up to cyclic rotation. Its closure is ordinary and positive
  in both coordinates. No word at these counts and forcing has an
  ordinary closure with at most two cyclic A-runs. Consequently a
  strict minimum descent to that endpoint cannot be supplied by
  arbitrary fixed-count rearrangements at general forcing.
  At n=59, this word and the word with four B-gaps (12,13,14,20)
  each expand by the physical words in the proof to one primitive
  positive ordinary 3x+d orbit of totals (1276,2024), nonconstant
  absolute half-height, and nonzero ordinary unit differences U^(d)/d.
  Their unit sums S^(d)/d are not all ordinary. The construction does
  not refute a selector requiring a full ordinary unit-forcing source,
  and does not assert that the physical (638,1012) half cell is empty.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T20:13:56Z
updated: 2026-10-26T20:22:06Z
---

# theory/g0_cycles/L2122_forcing_modified_macro_minimum

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2122_forcing_modified_macro_minimum/_proof|_proof]]: Modulo-seven legal positions determine a global macro minimum, with exact primitive same-orbit controls at the first count.

[[theory/g0_cycles/L2122_forcing_modified_macro_minimum/evidence/_index|evidence/]]: A complete four-A permutation census, exact physical lifts, and the comparison-cycle primitive totals.

***

The [proof](_proof.md) first classifies the admissible residue patterns
modulo seven, then compares unreduced offsets to identify the minimum
among every permutation. This tests the global rearrangement repair,
including permutations outside a bounded local transport.

**Standing.** Author-recorded, tier 0. The complete argument for the
infinite macro family is elementary. The primitive physical sources
at n=59 are finite exact constructions checked by the
[evidence](evidence/_index.md). The forcing is d rather than one.
Their full ordinary unit sum coordinate is absent, so the original
[[research/g0_cycles/coupled_height_excursions/half_cell_occupancy|half-cell selector]]
remains open.

The successful three-B repair in
[[theory/g0_cycles/L2121_whole_block_transport_lattice/_index|L2121]]
is compatible with this result: it descends from a different
representative to a minimum that itself admits no further descent.
No assertion about every recursive return grammar or all shorter-count
targets follows from the one-run/two-run obstruction.

## Roadmap

A unit-source supplier must use a hypothesis missing from these
controls. A full-conductor, distributed transport is still open, as is
selection of a literal half-period target. Ordering, same-orbit closure
and ordinary unit U alone do not establish the proposed general-forcing
fixed-count endpoint.
