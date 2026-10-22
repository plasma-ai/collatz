---
name: research/g2_divergence/b2/tao_consumption_map_l434/leads/wegner_offset_transfer
desc: |-
  Open lead (literature): a constant-offset counterpart of the
  [IMPORT-CS] beta != 1 transfer -- Wegner (arXiv:2101.08060,
  carded) relates the mod 3^n Syracuse-iterate distributions of 3x+k
  for all k prime to 6 exactly, P_{k,n}(x) = P_{1,n}(k^{-1}x), so
  Tao's oscillation Osc_{m,n} is k-independent; the relation is
  distribution-level only, and its integer-beta Fourier form follows
  but is not printed. Constant offsets only; for [GAP-J2b]'s
  offset words an unrecorded targeted search reported nothing.
  Tier-0 context.
tags: []
sources: []
research_state: ready
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-19T01:04:30Z
---

# research/g2_divergence/b2/tao_consumption_map_l434/leads/wegner_offset_transfer

[[research/g2_divergence/b2/tao_consumption_map_l434/leads/_index|..]]

***

**Status: open.** A literature lead: the beta != 1 transfer that
the [IMPORT-CS] door keeps open has a printed counterpart for every
constant integer offset at once -- a preprint generalizing Tao's
mechanism to 3x+k relates the 3x+k distributions to the 3x+1 ones by
an exact relabeling, from which the Fourier form at integer beta
follows by a substitution the print does not state. Wegner's preprint is
carded at
[[../library/wegner_2021_collatz_problem_generalized_3x_k/_index|Wegner
(2021)]], its claims checked against the print and its proofs not
verified. Literature is tier-0 context throughout; nothing below
asserts standing, and the transfer remains open until the door itself
records how the class import supplies its beta clause.

**The observation.** The
[[research/g2_divergence/b2/tao_consumption_map_l434/doors/character_sum_import/_index|character_sum_import
door keeps the beta != 1 clause of the class import open: the
beta-scaling identity is exact, but how it supplies the chosen beta
clause must be recorded before the import is claimed; its former
rider, that xi <-> beta xi preserve 3-adic digit-block complexity up
to O(1), is not a hypothesis of the pinned Proposition 1.17]]. The
printed counterpart is Franz Wegner, "The Collatz problem
generalized to 3x+k", arXiv:2101.08060 (2021): for every k prime to
6, of either sign, every n >= 1 and every x mod 3^n, the mod 3^n law
P_{k,n} of the 3x+k Syracuse iterates satisfies
P_{k,n}(x) = P_{1,n}(k^{-1}x), with k^{-1} the inverse of k mod 3^n
(display (37), page 11), and Tao's oscillation Osc_{m,n}, the
quantity of his Proposition 1.14, does not depend on k (displays
(47)-(48), page 13), so that piece of the proof of Tao's
almost-bounded-values theorem -- T. Tao, "Almost all orbits of the
Collatz map attain almost bounded values", Forum of Mathematics, Pi
10 (2022), e12 (arXiv:1909.03562;
[[../library/tao_2019_almost_all_orbits/_index|the library card
records Tao's arXiv:1909.03562v7, not the
publisher edition]]) -- holds for all such 3x+k. Wegner transfers the
oscillation piece of the proof, not the full theorem. The relation is
exact but holds at distribution level only: the print states no
character-sum form, no frequency set and no decay rate of its own,
and its "decay property" (page 2) is Tao's bound on Osc_{m,n}, not
the character decay of Tao's Proposition 1.17, which Tao's Remark
1.18 relates to it. The beta != 1 transfer at integer beta must
therefore be derived: the substitution y = k^{-1}x in (37) gives the
Fourier form, the transform of the 3x+k law at xi equal to the 3x+1
transform at k xi, which is the claim page's exact scaling identity
|E e_{3^m}(xi F_m^beta)| = |E e_{3^m}((beta xi) F_m^1)|
([_proof.md](../../../../../../theory/g2_divergence/b2/L434_tao_consumption_map/_proof.md), the T4 [IMPORT-CS] row) at beta = k,
carrying the coefficients across the offsets. Wegner's
k-independence is a printed statement that the oscillation survives
the crossing; that the character decay survives it -- the survival
the door's beta clause needs -- is the derivation's to record. This
route is independent
of [[research/g2_divergence/b2/tao_consumption_map_l434/leads/headline_decay_pin/_index|the
sibling headline decay pin, which records that Tao's own Proposition
1.17 carries no digit-block hypothesis and keeps a conditional
transfer to every unit beta, pending the class identification]]:
narrower in scope (integer beta only) but stated in print for the
oscillation, and it carries a boundary fact the sibling does not.

**The boundary fact.** Wegner's relation covers constant offsets
only. For
[[research/g2_divergence/b2/tao_axiom_compliance_l435/doors/inhomogeneous_character_decay/_index|the
compliance claim's inhomogeneous character-decay door ([GAP-J2b]):
decay for the offset-word functionals selected by the 2-adic
co-itinerary]], a targeted literature search, of which no record is
retained, reported nothing in print -- no published successor of Tao
2022 that it reached treats inhomogeneous offset words, and the 3x+k
literature it reached is constant-offset throughout. That report is
not yet a filable search verdict on that door, and it is not a proof
of absence; the two 2026 preprints
the door records as prospective sources prove no such decay either.

**What it chains toward.** G2' boundary program: with the beta
clause recorded and [IMPORT-CS] adopted as a class input (source
quantifiers pinned, class law identified with the source object),
only
[[research/g2_divergence/b2/tao_consumption_map_l434/doors/first_passage_restart/_index|the
first-passage/restart implication, the sibling door's open gap]]
([GAP-FP]) separates the class-level Tao mechanism from TaoCC over
Ax1-Ax5 -- the claim's own consumption map names exactly these two
items -- sharpening
[[theory/g2_divergence/b2/L437_tao_grade_boundary/_index|the cluster
capstone L437's map of what statistics-grade inputs can reach on
the divergence face]].

**What it rests on.** The door's beta clause as recorded; the claim
page's proved beta-scaling identity and the T4 inventory row naming
[IMPORT-CS] ([_proof.md](../../../../../../theory/g2_divergence/b2/L434_tao_consumption_map/_proof.md)); Wegner's relation (37) and
oscillation statement as its card records them, tier-0 literature
context consumed by nothing in-tree; the Tao arXiv v7 as the text
whose mechanism Wegner generalizes.

**What would upgrade it.** Wegner's distribution relation is pinned
at quantifier grade on its card against the door's pin mandate: it
holds exactly for every k prime to 6 of either sign, every n >= 1
and every x in Z/3^nZ, uniformly in k, with no frequency set and no
decay rate of its own. Since the relation is distribution-level only,
derive the decay transfer it implies for integer beta and file that
derivation on the door as its beta clause at integer beta. Then
repeat the [GAP-J2b] search with a retained record and file its
no-print verdict on the compliance claim's door, giving that gap its
boundary: constant offsets covered in print, offset words covered
nowhere the search reached.

**Fence.** Navigation and possibility only: literature is tier-0
context, never verification; nothing here moves standing, asserts a
tier, or closes the door -- the beta clause stays open until the
door records it, and the door's pin mandate is answered by pinning,
not by citation.
