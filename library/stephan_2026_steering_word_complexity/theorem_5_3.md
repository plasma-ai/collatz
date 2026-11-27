---
name: stephan_2026_steering_word_complexity/theorem_5_3
title: "Theorem 5.3: S-unit pairs near integers, with Remark 5.4"
desc: |
  For α_1, α_2 ∈ Q^×, ϵ_1 > 0 and an infinite family of pairs (u_1, u_2) ∈
  ⟨2, 3⟩² with |u_i| ≥ 1, u_1 ≠ −u_2, pairwise distinct ratios and
  0 < ‖α_1u_1 + α_2u_2‖ < (H(u_1)H(u_2))^{−ϵ_1}, some pair lies in Z² (the
  hypotheses are contradictory); page 8. Remark 5.4: [NKR25, Thm 1.3(i)]
  as quoted there is false, counterexample (3^m/2, 3^{2m}/2).
tags: []
sources: []
created: 2026-09-09T18:05:16Z
updated: 2026-11-25T14:39:13Z
---

# Theorem 5.3: S-unit pairs near integers, with Remark 5.4

[[stephan_2026_steering_word_complexity/_index|Source digest]]

***

## Statement

Setting (page 3). Γ = ⟨2, 3⟩ ≤ Q^×, H the height, ‖·‖ the distance to
the nearest integer. The paper introduces the theorem as "a corrected
form of a recent result of Nair–Kumar–Rout" (page 8), [NKR25] being
P. S. Nair, V. Kumar and S. S. Rout, *Algebraic approximations to linear
combinations of S-units*, arXiv:2506.02898 (v3, 18 Nov 2025), not held.

**Theorem 5.3** (page 8; printed title "S-unit pairs near integers;
corrected from [NKR25, Thm. 1.3(i)]"). Fix nonzero rationals α_1, α_2
and an exponent ϵ_1 > 0. Let N ⊂ Γ² be an infinite set of pairs
(u_1, u_2) in which each entry has absolute value at least 1, no pair has
u_1 = −u_2, and no ratio repeats: two distinct members of N never share
the value of u_1/u_2, nor that of u_2/u_1. Suppose that for every pair in
N the form α_1 u_1 + α_2 u_2 misses the integers but lands within
(H(u_1) H(u_2))^{−ϵ_1} of one, that is,

    0 < ‖α_1 u_1 + α_2 u_2‖ < (H(u_1) H(u_2))^{−ϵ_1}.

Then N contains a pair whose two entries are both integers.

**Remark 5.4** (page 9; printed title "Relation to [NKR25]: a necessary
correction"). The remark explains why the theorem is a correction.
[NKR25, Theorem 1.3(i)] claims the same conclusion in wider generality —
a number field in place of Q, m-tuples in place of pairs, any finitely
generated Γ — but drops the requirement that the form miss the integers,
‖Σ_i α_i u_i‖ > 0, although their Theorem 1.1(iv) imposes it. Without
that requirement the claim, as the remark quotes it, fails, and the remark
refutes it with a two-term family over Q inside Γ = ⟨2, 3⟩: α_1 = α_2 = 1
and, for each m ≥ 1, the pair (u_1, u_2) = (3^m/2, 3^{2m}/2). Both powers
of 3 are odd, so their sum is even and (3^m + 3^{2m})/2 is an integer; the
form's distance to Z is therefore 0, which meets the printed bound
trivially, the ratios u_1/u_2 = 3^{−m} take a different value for each
m, and the remaining hypotheses of [NKR25]'s statement are met as well —
yet neither 3^m/2 nor 3^{2m}/2 is an integer for any m. The paper reports
a machine-checked proof in its formal development that the printed
statement is false. The remark locates the gap in [NKR25, §4.1]: the
exponent that argument produces varies with the tuple, whereas the lemma
it feeds ([NKR25, Lemma 2.2]) needs one exponent for the whole family.
Stephan uses the theorem only in the form above — over Q, for pairs from
Γ = ⟨2, 3⟩, with positivity imposed — and that form is the one the paper
says the formalization proves.

In v3 the theorem keeps its number and wording under the title "repair
of [NKR25, Thm. 1.3(i)]", Remark 5.4 is retitled "a counterexample to
the printed statement", and a new Remark 5.5 reports that the authors of
[NKR25] confirmed the defect and repair it differently, by weakening
conclusion (i) to a uniform bound on denominators at the non-archimedean
places (private communication; their preprint unrevised at that
writing).

Version 4 drops the theorem and Remarks 5.4–5.5: its kernel no longer needs a
pair theorem, and its acknowledgments (page 14) say only that a previous
version closed the kernel by a longer route through arguments of [NKR25].
This page records the statement of v2, which v3 keeps.

## Proof and use

**Read status: claims checked; proof not verified.** Theorem 5.3 was
read on the page image of page 8 and Remark 5.4 with Lemma 5.5 on the
page image of page 9; the v3 texts of Theorem 5.3 and Remarks 5.4–5.5
were compared in v3's text layer. The proof sketch (pages 8–9) argues the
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
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/band_return_seed_floors/_index|L527's band_return_seed_floors route]]
lists the theorem and remark among its sources and cites the correction
as external confirmation that strict positivity, discharged in its own
argument by the oddness of a carry, is load-bearing in this method
family; it imports no statement from the theorem itself. Cautions: the
theorem's conclusion is argued by showing that its hypotheses cannot all
hold, so it is a finiteness statement in the form of an implication; it
is stated over Q for Γ = ⟨2, 3⟩ only; the argument is ineffective; and
the manuscript, like [NKR25], is unrefereed.
