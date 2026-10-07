---
name: research/g2_divergence/b2/forced_phase_procedure_l436/doors/mixed_offset_classification
desc: |
  Open door [GAP-J2a']: classify which mixed-offset Level-M systems
  (j >= 2) admit an Ax4 phase at all. Conjecturally none, by the
  deviation-dynamics mechanism; three named missing pieces -- the
  infinite-tree escape argument, non-anchor cycles, and cycle-free
  components.
tags: []
sources: []
status: open
created: 2026-07-23T22:14:27Z
updated: 2026-10-07T21:02:35Z
---

# research/g2_divergence/b2/forced_phase_procedure_l436/doors/mixed_offset_classification

[[research/g2_divergence/b2/forced_phase_procedure_l436/doors/_index|..]]

***

**The question ([GAP-J2a']).** The claim decides two j = 2 mixed-offset
menus, (1, 5) and (1, 7), and neither admits an Ax4 phase; only (1, 5)
is a Level-M member, since (1, 7) fails L33's nondegeneracy (Nd) (claim
standing, 2026-10-07). The general classification -- which mixed-offset
Level-M systems (j >= 2, offsets not all equal) admit any Ax4 pair
(theta, beta) -- remains open. Conjecture: none do. The
deviation-dynamics mechanism on the claim page supports this: offset
mixing decouples phase feasibility (a congruence in the forced deviation
d(z)) from arithmetic feasibility (a congruence in z), so the forced
tree only needs to offer one genuine odd edge at a node with 3 not
dividing 2 d(z) + (b - 1) to kill the instance.

**What a theorem needs (exactly three pieces).**

1. **The infinite-tree escape argument.** Turn "some genuine odd edge
   at 3-nondividing deviation eventually appears" from an observation
   into a theorem. The even chain doubles d and cycles z mod 3
   through both nonzero residues when 3 does not divide z, which
   makes candidate edges plentiful; nodes with 3 | z or deep
   3-divisibility of d need cases.
2. **Cycles other than the one through 1.** The same forced-tree
   analysis applies to each cycle separately, and one contradiction
   anywhere refutes; a classification must either sweep all cycles or
   show one contradicting tree always exists.
3. **Cycle-free components.** On grand orbits that never reach a
   cycle, theta has one free value per component and the constraints
   form an inverse system -- possibly satisfiable there. This face is
   irrelevant to any instance whose cycle tree already contradicts,
   but a full classification must address it.

**Why the door matters.** A "no mixed instance complies" theorem
would make Ax4 a clean dichotomy across the Level-M family (j = 1
with unit offset: theorem; everything else: impossible), sharpening
the compliance table's boundary and making the Ax4 -> Ax4^M
separation a family-wide fact rather than one resting on the single
Level-M member (1, 5).
