---
name: corvaja_zannier_2004_powers_algebraic_number/main_theorem
title: "Main Theorem: finitely many well-approximating pairs (q, u) in Z × Γ"
desc: |
  For Γ ⊂ Q̄* finitely generated, δ ∈ Q̄* and ε > 0, only finitely many pairs
  (q, u) ∈ Z × Γ with d = [Q(u) : Q] satisfy |δqu| > 1, δqu not pseudo-Pisot
  and 0 < ‖δqu‖ < H(u)^{−ε} q^{−d−ε} (page 177); ‖·‖ is the distance to the
  nearest integer and H the absolute Weil height; finiteness only, by the
  subspace theorem.
tags: []
sources: []
created: 2026-09-09T17:59:57Z
updated: 2026-10-07T19:25:10Z
---

# Main Theorem: finitely many well-approximating pairs (q, u) in Z × Γ

[[corvaja_zannier_2004_powers_algebraic_number/_index|Source digest]]

***

## Statement

Setting: ‖x‖ := min{|x − m| : m ∈ Z} is the distance of a complex number x
from the nearest integer (page 175). A complex algebraic number α is a
pseudo-Pisot number if (i) |α| > 1 and all its conjugates have complex
absolute value strictly less than 1, and (ii) α has an integral trace,
Tr_{Q(α)/Q}(α) ∈ Z (Definition, page 176). H is the absolute Weil height,
H(x) = ∏_{v ∈ M_K} max{1, |x|_v} with the absolute values normalized so that
the product formula holds (§2, page 177).

Main Theorem (page 177). Let Γ ⊂ Q̄* be a finitely generated multiplicative
group of algebraic numbers, let δ ∈ Q̄* be a non-zero algebraic number and let
ε > 0 be fixed. Then there are only finitely many pairs (q, u) ∈ Z × Γ with
d = [Q(u) : Q] such that |δqu| > 1, δqu is not a pseudo-Pisot number and

    (1.1)  0 < ‖δqu‖ < H(u)^{−ε} q^{−d−ε}.

The page adds that, conversely, a Pisot number α with q = 1 and u = α^n
(n = 1, 2, ...) gives an infinite sequence of solutions of
0 < ‖qu‖ < H(u)^{−ε} for a suitable ε > 0, and that the theorem "can be
viewed as a Thue–Roth inequality with 'moving target'".

## Proof and use

**Read status: claims checked; proof not read.** The statement, the
Definition and the notation were read on the page images of pages 175–177.
The proof (§2, pages 178–184: Lemmas 1–3 from page 178 and the paragraph
"Proof of the main theorem" on pages 183–184) was located and not read; the
introduction announces the Schmidt subspace theorem as the tool, and the
statement carries no count and no bound on q or H(u).

In the corpus
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/band_return_seed_floors/_index|the
band_return_seed_floors route]] lists the theorem as a source and reads each
block of a realizer on its lingering face as a data point with q = M_i ∈ Z,
u = 3^{b_i} 2^{−a_i} ∈ Γ = ⟨2, 3⟩ and 0 < ‖qu‖ = C_i/2^{a_i} bounded by the
band, the finiteness over pairs being the lever; the route marks the
composed candidate as pending adversarial audit. At that instance δ = 1, u
is rational so d = 1 and q^{−d−ε} = q^{−1−ε}, and the pseudo-Pisot exclusion
is automatic once ‖qu‖ > 0 (a rational pseudo-Pisot number is an integer of
absolute value greater than 1). Cautions: the threshold in (1.1) is
H(u)^{−ε} q^{−1−ε}, with H(u) = max(3^b, 2^a) for u = 3^b/2^a, so the height
of u enters even though the route's summary prices the mantissa by q alone;
the hypothesis |qu| > 1 must be checked for each pair; q enters as a positive
integer in q^{−d−ε}; and the conclusion is finiteness with no bound on where
the exceptional pairs lie, so the theorem alone yields no threshold and no
count.
