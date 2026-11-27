---
name: stephan_2026_steering_word_complexity/theorem_4_1
title: "Theorem 4.1: the Corvaja–Zannier Main Theorem, with Remark 4.2"
desc: |
  For a finitely generated Γ ⊂ Q̄^×, fixed δ ∈ Q̄^× and ϵ > 0, only finitely
  many (q, u) ∈ Z × Γ with d = [Q(u):Q] have |δqu| > 1, δqu not pseudo-Pisot
  and 0 < ‖δqu‖ < H(u)^{−ϵ}|q|^{−d−ϵ}; page 6, used only for Γ = ⟨2, 3⟩,
  d = 1, q ≥ 1 (Remark 4.2, page 7), where it is derived from the subspace
  theorem in the formalization.
tags: []
sources: []
created: 2026-09-09T18:05:16Z
updated: 2026-11-25T05:22:30Z
---

# Theorem 4.1: the Corvaja–Zannier Main Theorem, with Remark 4.2

[[stephan_2026_steering_word_complexity/_index|Source digest]]

***

## Statement

Setting (pages 3 and 6). ‖x‖ is the distance from x to the nearest
integer, H(u) the absolute Weil height (for u = p/q ∈ Q in lowest terms,
max(|p|, |q|), so H((3/2)^a) = 3^a). The pseudo-Pisot property is
recalled from [CZ04, §2] in these words: "a real algebraic number α is
pseudo-Pisot if |α| > 1, all its conjugates have absolute value strictly
below 1, and its trace Tr_{Q(α)/Q}(α) is a rational integer" (page 6).

**Theorem 4.1 (Corvaja–Zannier Main Theorem [CZ04])** (page 6). Fix a
finitely generated subgroup Γ of Q̄^×, the multiplicative group of
nonzero algebraic numbers, a nonzero algebraic number δ ∈ Q̄^×, and a
real ϵ > 0. For a pair (q, u) ∈ Z × Γ let d = [Q(u) : Q] be the degree
of u. Only finitely many such pairs meet all three conditions: the
product δqu exceeds 1 in absolute value; δqu is not pseudo-Pisot; and
the distance from δqu to the nearest integer is positive but smaller
than the threshold set by the height of u and the size of q,

    0 < ‖δqu‖ < H(u)^{−ϵ} |q|^{−d−ϵ}.

Page 7: "This is the Main Theorem of [CZ04, p. 2], a consequence of the
Schmidt subspace theorem (their Lemma 3, over Q a single two-variable
application). It does not enter the formal development as an axiom: the
specialization of Remark 4.2 is proved there from the Evertse–Schlickewei
subspace theorem (see Remark 5.9)."

**Remark 4.2 (The specialization used)** (page 7). The paper applies
Theorem 4.1 in one setting only: the group is Γ = ⟨2, 3⟩, whose elements
u = 2^x 3^y are rational (so d = 1) and are handled through the exponent
pair (x, y), and the multiplier q is a positive integer, q ≥ 1. Over Q a
pseudo-Pisot number is an integer of absolute value greater than 1, so
once |δqu| > 1 holds the pseudo-Pisot exclusion says no more than
δqu ∉ Z, and that already follows from ‖δqu‖ > 0. The remark records
that each of these choices restricts the source statement, so the form
used is an instance of the source theorem and, in its word, harmless.

Version 4 has neither statement. Its Theorem 4.1 (pages 8–9) is the p-adic
subspace theorem in Schlickewei's form, and it cites the Corvaja–Zannier Main
Theorem without stating it: the comment after its Lemma 4.2 (pages 9–10)
calls that lemma, finiteness of 0 < ‖ξ(3/2)^a‖ ≤ θ^a for a fixed rational
ξ > 0, the simplest instance of the Main Theorem (group ⟨2, 3⟩, d = 1,
q = 1), and Remark 4.8 says that the formalization derives it from the
subspace theorem. This page records Theorem 4.1 and Remark 4.2 of v2, which
v3 keeps.

## Proof and use

**Read status: claims checked; the source theorem not verified.** The
theorem was read on the page image of page 6 and the remark on the page
image of page 7. This card states the theorem as Stephan prints it; the
Acta Math. paper itself (P. Corvaja and U. Zannier, Acta Math. 193
(2004), 175–191) is not covered here but is carded at
[[corvaja_zannier_2004_powers_algebraic_number/main_theorem|the Corvaja–Zannier Main Theorem card]],
and a consumer citing [CZ04] directly must read the statement in that
paper. The
paper's own applications are Theorem 4.3 (δ = (3/2)^{s_0} − 1, q = 1,
u = (3/2)^a, ϵ = log θ^{-1}/(2 log 3), strict positivity from Lemma 2.8)
and Theorem 4.5 (δ = 1, q = 3^a, u = (3/2)^s, using the uniformity in the
integer multiplier); Appendix A names the Lean derivation
`CZ.pseudoPisot_approx_of_subspace` from the single cited theorem.

In the corpus,
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/band_return_seed_floors/_index|L527's band_return_seed_floors route]]
imports the theorem in the Remark 4.2 specialization, with q = M_i an
integer bank, u = 3^{b_i} 2^{−a_i} ∈ Γ and 0 < ‖qu‖ certified by an odd
carry, and prices the mantissa at |q|^{−1−ϵ} "with no height
degradation": the |q| exponent is the printed −d−ϵ at d = 1, but the
printed threshold also carries the factor H(u)^{−ϵ}, here
H(u) = max(3^{b_i}, 2^{a_i}), which the route's gloss omits (its
composed inequality keeps a height term ϵ·a_i). Cautions: both
hypotheses |δqu| > 1 and ‖δqu‖ > 0 are needed; the conclusion is
finiteness with no bound on the exceptional set (ineffective, Remark
5.9); and δ must be fixed, so a δ varying with the pair is outside the
statement.
