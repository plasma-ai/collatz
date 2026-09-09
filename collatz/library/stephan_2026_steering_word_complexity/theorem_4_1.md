---
name: library/stephan_2026_steering_word_complexity/theorem_4_1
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
updated: 2026-09-09T18:05:16Z
---

# Theorem 4.1: the Corvaja–Zannier Main Theorem, with Remark 4.2

[[library/stephan_2026_steering_word_complexity/_index|Source digest]]

## Statement

Setting (pages 3 and 6). ‖x‖ is the distance from x to the nearest
integer, H(u) the absolute Weil height (for u = p/q ∈ Q in lowest terms,
max(|p|, |q|), so H((3/2)^a) = 3^a). A real algebraic number α is
pseudo-Pisot if |α| > 1, all its conjugates have absolute value strictly
below 1, and its trace Tr_{Q(α)/Q}(α) is a rational integer (recalled
from [CZ04, §2]).

**Theorem 4.1 (Corvaja–Zannier Main Theorem [CZ04])** (page 6). Let
Γ ⊂ Q̄^× be a finitely generated multiplicative group of algebraic
numbers, let δ ∈ Q̄^× be fixed, and let ϵ > 0. Then there are only
finitely many pairs (q, u) ∈ Z × Γ, with d = [Q(u) : Q], such that
|δqu| > 1, δqu is not pseudo-Pisot, and

    0 < ‖δqu‖ < H(u)^{−ϵ} |q|^{−d−ϵ}.

Page 7: "This is the Main Theorem of [CZ04, p. 2], a consequence of the
Schmidt subspace theorem (their Lemma 3, over Q a single two-variable
application). It does not enter the formal development as an axiom: the
specialization of Remark 4.2 is proved there from the Evertse–Schlickewei
subspace theorem (see Remark 5.9)."

**Remark 4.2 (The specialization used)** (page 7). We invoke Theorem 4.1
only for Γ = ⟨2, 3⟩ (so u = 2^x 3^y, encoded by the exponent pair, and
d = 1), with positive integer multipliers q ≥ 1. Over Q the pseudo-Pisot
exclusion, given |δqu| > 1, is exactly "δqu ∉ Z", which is automatic once
‖δqu‖ > 0. Each of these is a restriction of the source statement, hence
harmless.

## Proof and use

**Read status: claims checked; the source theorem not verified.** The
theorem was read on the page image of page 6 and the remark on the page
image of page 7. This card transcribes Stephan's statement of the
Corvaja–Zannier theorem; the Acta Math. paper itself (P. Corvaja and U.
Zannier, Acta Math. 193 (2004), 175–191) is not covered here but is
carded at
[[library/corvaja_zannier_2004_powers_algebraic_number/main_theorem|the Corvaja–Zannier Main Theorem card]],
and a consumer citing [CZ04] directly must read the statement in that
paper. The
paper's own applications are Theorem 4.3 (δ = (3/2)^{s_0} − 1, q = 1,
u = (3/2)^a, ϵ = log θ^{-1}/(2 log 3), strict positivity from Lemma 2.8)
and Theorem 4.5 (δ = 1, q = 3^a, u = (3/2)^s, using the uniformity in the
integer multiplier); Appendix A names the Lean derivation
`CZ.pseudoPisot_approx_of_subspace` from the single cited theorem.

In the corpus,
[[research/spine_potential/g1_tower_kill_l527/routes/band_return_seed_floors/_index|L527's band_return_seed_floors route]]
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
