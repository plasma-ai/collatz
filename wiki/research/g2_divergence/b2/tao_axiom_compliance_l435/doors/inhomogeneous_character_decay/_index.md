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
updated: 2026-10-07T22:31:12Z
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
constant-offset case only: Tao's Proposition 1.17 (held arXiv v7, an
author claim checked, its proof unverified) states decay for the
genuine Syracuse variables (offset +1), and L434's exact beta-scaling
identity would carry that to any single unit beta once F_m^1(G) is
identified with Tao's Syracuse variable, an identification still open
at that door. No cited result covers frequencies against the
inhomogeneous family -- the offset word is selected by the orbit's
2-adic co-itinerary, so the law of the phase is a MIXTURE over offset
words of rotated functionals, and nothing proved or cited controls its
character sums.

**Why the door matters.** [GAP-J2b] is the exact missing piece for
running the Tao mechanism on mixed-offset Level-M systems that
comply via Ax4^M. Closing it would extend the Tao-grade layer's
reach from single-offset systems to the full all-unit Level-M
family; leaving it open costs nothing for the cluster's boundary
results, which consume only single-offset members and the witnesses.

**Shape of an attack.** Two natural routes. (i) Conditioning: fix
the offset word (condition on the co-itinerary residues), apply the
constant-offset import wordwise, and control the mixture -- needs
the import's quantifiers uniform in the rotation, which waits on the
class identification and beta transfer still open at [IMPORT-CS].
(ii) Direct: redo Tao's character-sum estimate with the offset as a
bounded multiplicative cocycle -- genuinely new work, since the
recursion structure of the Syracuse random variable's Fourier
coefficients uses offset constancy in its self-similarity step.

**2026-10-06.** Two unrefereed 2026 release preprints joined
[[../library/dynamics_rigidity|the rigidity shelf]] as prospective sources
for [GAP-J2b]:
[[../library/openai_2026_entropy_rate_dimension_formula_self_similar_measures/_index|the
entropy-rate dimension formula for self-similar measures on the line]]
(dim_H mu = min{1, h_RW/chi} for every finite real self-similar measure,
exact overlaps allowed) and
[[../library/openai_2026_arithmetic_classification_non_pisot_bernoulli_convolutions/_index|the
arithmetic classification and non-Pisot singularity of Bernoulli
convolutions]] (a criterion characterizing singular against absolutely
continuous for every unbiased Bernoulli convolution, not a decision
procedure; singularity at the reciprocals of quartic Salem numbers in
(1, 2) and of the non-Pisot real root of an explicit degree-31 polynomial).
Both are claims checked at most, proofs not verified. Neither proves a
character-sum or Fourier-decay estimate at 3-adically complex frequencies:
the dimension paper asserts dimension "without an assertion of absolute
continuity" (its page 2) and gives no effective scale bound; the
classification paper's singularity theorems hold at parameters whose
Fourier transforms tend to zero, with no rate. One structural parallel is
worth recording: the dimension paper's Section 4 conditions the coding on
block types and treats the law as a mixture of translates of conditional
laws, an archimedean shape of route (i) above, but the mixture is
controlled through entropy, not character sums, and nothing in it
transfers to Z_3 or to offset-dependent self-similarity. The gap is
unchanged; the hooks are prospective.
