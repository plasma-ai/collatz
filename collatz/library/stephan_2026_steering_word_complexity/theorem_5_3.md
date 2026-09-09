---
name: library/stephan_2026_steering_word_complexity/theorem_5_3
title: "Theorem 5.3: S-unit pairs near integers, with Remark 5.4"
desc: |
  For α_1, α_2 ∈ Q^×, ϵ_1 > 0 and an infinite family of pairs (u_1, u_2) ∈
  ⟨2, 3⟩² with |u_i| ≥ 1, u_1 ≠ −u_2, pairwise distinct ratios and
  0 < ‖α_1u_1 + α_2u_2‖ < (H(u_1)H(u_2))^{−ϵ_1}, some pair lies in Z² (the
  hypotheses are contradictory); page 8. Remark 5.4: [NKR25, Thm 1.3(i)]
  is false as printed, counterexample (3^m/2, 3^{2m}/2).
tags: []
sources: []
created: 2026-09-09T18:05:16Z
updated: 2026-09-09T18:05:16Z
---

# Theorem 5.3: S-unit pairs near integers, with Remark 5.4

[[library/stephan_2026_steering_word_complexity/_index|Source digest]]

## Statement

Setting (page 3). Γ = ⟨2, 3⟩ ≤ Q^×, H the height, ‖·‖ the distance to
the nearest integer. The paper introduces the theorem as "a corrected
form of a recent result of Nair–Kumar–Rout" (page 8), [NKR25] being
P. S. Nair, V. Kumar and S. S. Rout, *Algebraic approximations to linear
combinations of S-units*, arXiv:2506.02898 (v3, 18 Nov 2025), not held.

**Theorem 5.3 (S-unit pairs near integers; corrected from [NKR25, Thm.
1.3(i)])** (page 8). Let α_1, α_2 ∈ Q^× and ϵ_1 > 0. Let N be an
infinite family of pairs (u_1, u_2) ∈ Γ² with |u_i| ≥ 1 and u_1 ≠ −u_2,
whose ratios are pairwise distinct across the family (in both orders:
distinct members have u_1/u_2 ≠ u_1′/u_2′ and u_2/u_1 ≠ u_2′/u_1′), and
suppose every member satisfies

    0 < ‖α_1 u_1 + α_2 u_2‖ < (H(u_1) H(u_2))^{−ϵ_1}.

Then some pair in N has both entries in Z.

**Remark 5.4 (Relation to [NKR25]: a necessary correction)** (page 9).
Theorem 1.3(i) of [NKR25] asserts the conclusion above for general number
fields, m-tuples and finitely generated Γ, but without the
strict-positivity hypothesis ‖Σ_i α_i u_i‖ > 0 (the positivity does appear
in their Theorem 1.1(iv)). In that form the statement is false: for
(α_1, α_2) = (1, 1) and the family (u_1, u_2) = (3^m/2, 3^{2m}/2), m ≥ 1,
the sum (3^m + 3^{2m})/2 is an integer by parity, so its distance to Z is
0 and every hypothesis of the printed statement holds (the ratios 3^{−m}
are pairwise distinct), yet no entry 3^m/2, 3^{2m}/2 is ever an integer.
The refutation of the printed statement is machine-checked in the formal
development. The gap in the proof of [NKR25, §4.1] is that the exponent
produced there depends on the tuple, while their Lemma 2.2 requires a
fixed one. Theorem 5.3 as stated — with the positivity hypothesis, over
Q, for pairs in Γ = ⟨2, 3⟩ — is the only form used here.

In v3 the theorem keeps its number and wording under the title "repair
of [NKR25, Thm. 1.3(i)]", Remark 5.4 is retitled "a counterexample to
the printed statement", and a new Remark 5.5 reports that the authors of
[NKR25] confirmed the defect and repair it differently, by weakening
conclusion (i) to a uniform bound on denominators at the non-archimedean
places (private communication; their preprint unrevised at that
writing).

## Proof and use

**Read status: claims checked; proof not verified.** Theorem 5.3 was
read on the page image of page 8 and Remark 5.4 with Lemma 5.5 on the
page image of page 9; the v3 texts of Theorem 5.3 and Remarks 5.4–5.5
were compared in v3's text layer. The proof sketch (pages 8–9) shows the
hypotheses contradictory — such a family is necessarily finite — by the
Evertse–Schlickewei subspace theorem in three variables with
S = {∞, 2, 3} on the point (p_0, u_1, u_2), p_0 the nearest integer,
then excludes every sign pattern of the resulting fixed linear relation,
the opposite-sign case through Theorem 4.1; Appendix A names the Lean
derivation `NKR.sUnit_pair_integrality_of_subspace` (via the finiteness
statement `NKR.pair_finite`) and the machine-checked refutation
`NKR.thm13i_unrepaired_false` of the uncorrected statement. Not checked
here. Lemma 5.5 (page 9) applies the theorem to (u_1, u_2) =
((3/2)^c, (3/2)^a) with α = (1, −1) and ϵ_1 = log θ^{-1}/(2 log 3), the
strict positivity coming from the odd integer 3^c − 2^{c−a}3^a.

In the corpus,
[[research/spine_potential/g1_tower_kill_l527/routes/band_return_seed_floors/_index|L527's band_return_seed_floors route]]
lists the theorem and remark among its sources and cites the correction
as external confirmation that strict positivity, discharged in its own
argument by the oddness of a carry, is load-bearing in this method
family; it imports no statement from the theorem itself. Cautions: the
theorem's conclusion is proved by showing that its hypotheses cannot all
hold, so it is a finiteness statement in the form of an implication; it
is stated over Q for Γ = ⟨2, 3⟩ only; the argument is ineffective; and
the manuscript, like [NKR25], is unrefereed.
