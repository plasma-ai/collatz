---
name: research/g2_divergence/b2/tao_axiom_compliance_l435/doors/inhomogeneous_character_decay
desc: |
  Open door [GAP-J2b]: character-sum decay for the inhomogeneous
  offset-word functionals that replace F_m^beta under the Ax4^M
  relaxation (all-unit mixed menus). The cited import covers only
  constant offsets; decay for offset words selected by the 2-adic
  co-itinerary is unproved -- the exact missing piece for running
  Tao's mechanism on mixed-offset Level-M systems.
tags: []
sources: []
status: open
created: 2026-07-23T22:55:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/b2/tao_axiom_compliance_l435/doors/inhomogeneous_character_decay

[[research/g2_divergence/b2/tao_axiom_compliance_l435/doors/_index|..]]

***

**The gap ([GAP-J2b]), stated exactly.** Under the Ax4^M relaxation
(claim verdict (d)) with an all-unit menu b(-) on odd residues mod
2^j, the stabilized phase after a word with a >= m ones is
sum_{u=0..m-1} b_u 3^u 2^(i_(a-u) - k) mod 3^m, where b_u is the
menu offset consumed at the (a-u)-th one -- an INHOMOGENEOUS
functional of the gap tuple and the offset word (b_0, ..., b_(m-1))
jointly. Tao's mechanism consumes decay of the Fourier coefficients
of the residue law at 3-adically complex frequencies. The import
[IMPORT-CS] (a door of the consumption-map claim) covers the
constant-offset case only: Tao 2022 proves decay for the genuine
Syracuse variables (offset +1), and exact beta-scaling transports
that to any single unit beta (modulo the pin mandate). No cited
result covers frequencies against the inhomogeneous family -- the
offset word is selected by the orbit's 2-adic co-itinerary, so the
law of the phase is a MIXTURE over offset words of rotated
functionals, and nothing proved or cited controls its character
sums.

**Why the door matters.** [GAP-J2b] is the exact missing piece for
running the Tao mechanism on mixed-offset Level-M systems that
comply via Ax4^M. Closing it would extend the Tao-grade layer's
reach from single-offset systems to the full all-unit Level-M
family; leaving it open costs nothing for the cluster's boundary
results, which consume only single-offset members and the witnesses.

**Shape of an attack.** Two natural routes. (i) Conditioning: fix
the offset word (condition on the co-itinerary residues), apply the
constant-offset import wordwise, and control the mixture -- needs
the import's quantifiers uniform in the rotation, which is part of
the [IMPORT-CS] pin mandate. (ii) Direct: redo Tao's character-sum
estimate with the offset as a bounded multiplicative cocycle --
genuinely new work, since the recursion structure of the Syracuse
random variable's Fourier coefficients uses offset constancy in its
self-similarity step.
