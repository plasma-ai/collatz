---
name: library/stephan_2026_steering_word_complexity
title: "Stephan (2026): superlinear complexity of the (3/2)^n steering word"
desc: |
  Stephan (arXiv:2607.11648v2, 2026, unrefereed): the steering word
  t_n = 2m_{n+1} − 3m_n of the nearest-integer orbit m_n = round((3/2)^n)
  has superlinear subword complexity (Theorem 1.1 = 5.7), formalized in
  Lean 4 from the Evertse–Schlickewei subspace theorem through the
  Corvaja–Zannier Main Theorem (Theorem 4.1) and a corrected
  Nair–Kumar–Rout S-unit pair theorem (Theorem 5.3, Remark 5.4); v2
  numbering, partly renumbered in v3.
tags: []
sources: []
license:
  stephan_2026_steering_word_complexity_arxiv_v2.pdf: CC0-1.0
  stephan_2026_steering_word_complexity_arxiv_v3.pdf: CC0-1.0
created: 2026-09-09T18:05:16Z
updated: 2026-09-09T19:05:06Z
---

# Stephan (2026): superlinear complexity of the (3/2)^n steering word

[[library/_index|..]]

[[library/stephan_2026_steering_word_complexity/definition_1_2|definition_1_2]]: m_n = round((3/2)^n) with half-integers rounded up, ε_n = (3/2)^n − m_n ∈
[−1/2, 1/2), R_n = 3^n − 2^n m_n, steering letter t_n = 2m_{n+1} − 3m_n,
steering word T = (t_n), parity word b_n = m_n mod 2; page 3 of v2
(Definition 1.4 in v3), with t_n = 3ε_n − 2ε_{n+1} and R_n odd for n ≥ 1.

[[library/stephan_2026_steering_word_complexity/stephan_2026_steering_word_complexity_arxiv_v2.pdf|stephan_2026_steering_word_complexity_arxiv_v2.pdf]]: ...

[[library/stephan_2026_steering_word_complexity/stephan_2026_steering_word_complexity_arxiv_v3.pdf|stephan_2026_steering_word_complexity_arxiv_v3.pdf]]: ...

[[library/stephan_2026_steering_word_complexity/theorem_1_1|theorem_1_1]]: The subword complexity p_T(k) of the steering word T = (2m_{n+1} − 3m_n)
of the nearest-integer orbit of (3/2)^n is superlinear: for every C there
is K with p_T(k) > Ck for k ≥ K; page 2, proved as Theorem 5.7 (page 10)
from the Evertse–Schlickewei subspace theorem, ineffectively, in Lean 4.

[[library/stephan_2026_steering_word_complexity/theorem_4_1|theorem_4_1]]: For a finitely generated Γ ⊂ Q̄^×, fixed δ ∈ Q̄^× and ϵ > 0, only finitely
many (q, u) ∈ Z × Γ with d = [Q(u):Q] have |δqu| > 1, δqu not pseudo-Pisot
and 0 < ‖δqu‖ < H(u)^{−ϵ}|q|^{−d−ϵ}; page 6, used only for Γ = ⟨2, 3⟩,
d = 1, q ≥ 1 (Remark 4.2, page 7), where it is derived from the subspace
theorem in the formalization.

[[library/stephan_2026_steering_word_complexity/theorem_5_3|theorem_5_3]]: For α_1, α_2 ∈ Q^×, ϵ_1 > 0 and an infinite family of pairs (u_1, u_2) ∈
⟨2, 3⟩² with |u_i| ≥ 1, u_1 ≠ −u_2, pairwise distinct ratios and
0 < ‖α_1u_1 + α_2u_2‖ < (H(u_1)H(u_2))^{−ϵ_1}, some pair lies in Z² (the
hypotheses are contradictory); page 8. Remark 5.4: [NKR25, Thm 1.3(i)]
is false as printed, counterexample (3^m/2, 3^{2m}/2).

***

## Source and access

Ralf Stephan, *Superlinear complexity of the (3/2)^n steering word*,
[arXiv:2607.11648](https://arxiv.org/abs/2607.11648) [math.NT]; v1 13 July 2026,
v2 14 July 2026, v3 3 August 2026 ("added figures"); the listing shows no
journal reference, and the manuscript is unrefereed. The author's affiliation is
the Institute for Globally Distributed Open Research and Education (IGDORE). The
inspected copy is v2, the version the corpus cites
(`https://arxiv.org/pdf/2607.11648v2`): 12 pages, stamp "arXiv:2607.11648v2
[math.NT] 14 Jul 2026". Held as
[stephan_2026_steering_word_complexity_arxiv_v2.pdf](stephan_2026_steering_word_complexity_arxiv_v2.pdf):
320,275 bytes, SHA-256
`5c3c4df9570bc71e0c97ee02aaff05270127198d78dca67652511f84bf8c8330`. The v3
file (`https://arxiv.org/pdf/2607.11648v3`), 25 pages, stamped
"arXiv:2607.11648v3 [math.NT] 3 Aug 2026", is used for the numbering
comparison only. Held as
[stephan_2026_steering_word_complexity_arxiv_v3.pdf](stephan_2026_steering_word_complexity_arxiv_v3.pdf):
439,410 bytes, SHA-256
`8ed933403a1843d864a269482d0a505050704c7de72a2448b3224b42b09734ee`. The arXiv
record places both versions under the CC0 1.0 Universal public domain dedication
(https://creativecommons.org/publicdomain/zero/1.0/). The comparison: Sections
2–4 keep their numbers (Lemma 2.1, Theorem 2.3, Proposition 2.5, Lemmas 2.7–2.8,
Theorem 4.1, Remark 4.2); Definition 1.2 becomes Definition 1.4 behind a new
Proposition 1.2 and Corollary 1.3; Theorem 5.3 keeps its number and wording but
is retitled "repair of [NKR25, Thm. 1.3(i)]"; Remark 5.4 is retitled "a
counterexample to the printed statement" and a new Remark 5.5 ("The authors'
correction") follows it; Lemma 5.5, Theorem 5.6, Theorem 5.7, Corollary 5.8 and
Remark 5.9 become Lemma 5.6, Theorems 5.7–5.8, Corollary 5.9 and Remark 5.10;
and v3 adds a Section 6 on implications. Neither file prints a usage notice.
Appendix A names the Lean 4 repository
(`github.com/rwst/Superlinear-Complexity`), and the acknowledgments state that
an AI coding assistant was used for the formalization under the author's
direction; the repository was not inspected.

## Digest and reading status

Setup (pages 1–3). ‖x‖ is the distance from x to the nearest integer,
H(u) = max(|p|, |q|) the height of u = p/q in lowest terms, and
Γ = ⟨2, 3⟩ ≤ Q^× the multiplicative group generated by 2 and 3.
[[library/stephan_2026_steering_word_complexity/definition_1_2|Definition 1.2]]
sets m_n = round((3/2)^n) with half-integers rounded up,
ε_n = (3/2)^n − m_n ∈ [−1/2, 1/2), R_n = 3^n − 2^n m_n (so ε_n = R_n/2^n,
R_n odd for n ≥ 1), the steering letter t_n = 2m_{n+1} − 3m_n ∈
{−2, …, 2}, the steering word T = (t_n)_{n≥0} and the parity word
b_n = m_n mod 2; t_n = 3ε_n − 2ε_{n+1}. Stage 0 (Section 2) is exact
arithmetic: Lemma 2.1 gives the circuit sum
W(a, k) = Σ_{i<k} 3^{k−1−i} 2^i t_{a+i} the closed form 3^k ε_a −
2^k ε_{a+k}, and a repetition of length k at positions a < c (equal
factors, Definition 2.2) yields the repetition identity of Theorem 2.3,
3^k(ε_c − ε_a) = 2^k(ε_{c+k} − ε_{a+k}) and
3^k(m_c − m_a) = 2^k(m_{c+k} − m_{a+k}), hence the divisibilities of
Corollary 2.4, the growth ceiling 2^{k+c+1} ≤ 3^{c+1} for 2 ≤ a < c
(Proposition 2.5), the contraction |ε_c − ε_a| ≤ (2/3)^k (Lemma 2.7) and
the trivial repulsion floor 2^c ‖(3/2)^c − (3/2)^a‖ ≥ 1 (Lemma 2.8, from
the odd numerator 3^a(3^{c−a} − 2^{c−a})); these give aperiodicity
(Theorem 2.9) and the linear floor p_T(k) ≥ (41/24)k − 3 (Theorem 2.10,
with the certificate 3^{41} ≤ 2^{65}; Remark 2.11 credits Dubickas
[Dub09] with the analogous bound for the digit words of ⌈(p/q)^n⌉).
Remark 2.13 records that synchronized windows have
ε_{c+j} − ε_{a+j} = (3/2)^j(ε_c − ε_a), an expansion by exactly 3/2 per
step. Stage 1 (Section 3) reduces superlinearity to the kernel (K):
V(θ) = {(a, c) : 2 ≤ a < c, ‖(3/2)^c − (3/2)^a‖ ≤ θ^c} is finite for
every rational θ ∈ (0, 1) (Theorem 3.2, by pigeonhole and Lemma 2.7).
Stage 2 (Sections 4–5) proves (K):
[[library/stephan_2026_steering_word_complexity/theorem_4_1|Theorem 4.1]]
transcribes the Corvaja–Zannier Main Theorem [CZ04] and Remark 4.2 the
specialization used (Γ = ⟨2, 3⟩, degree d = 1, positive integer
multipliers q, pseudo-Pisot exclusion automatic over Q); Theorem 4.3 and
Corollary 4.4 dispose of bounded gaps c − a ≤ S and Theorem 4.5 of the
huge-gap band a ≤ ε′c, the latter through the integer-multiplier slot
q = 3^a; Theorem 5.2 is the conditional main theorem resting on [CZ04]
alone;
[[library/stephan_2026_steering_word_complexity/theorem_5_3|Theorem 5.3]]
is an S-unit pair theorem corrected from Nair–Kumar–Rout [NKR25, Theorem
1.3(i)], with Remark 5.4 giving the counterexample
(u_1, u_2) = (3^m/2, 3^{2m}/2), (α_1, α_2) = (1, 1) to the printed
statement, which lacks the strict-positivity hypothesis; Lemma 5.5
applies it to one violator per gap, Theorem 5.6 (the gap dichotomy)
proves (K), and Theorem 5.7 restates
[[library/stephan_2026_steering_word_complexity/theorem_1_1|Theorem 1.1]]:
p_T(k)/k → ∞. Remark 5.9: Sections 2–3 are unconditional; every other
result depends on exactly one external input, the Evertse–Schlickewei
S-arithmetic subspace theorem, from which Theorems 4.1 and 5.3 are
derived inside the formalization in two and three variables; every
dependency is ineffective, with no bound on the exceptional sets.
Appendix A lists the Lean declaration for each numbered environment.

The corpus consumes the paper on one route and one lead, at research
standing.
[[research/spine_potential/g1_tower_kill_l527/routes/band_return_seed_floors/_index|L527's band_return_seed_floors route]]
lists Definition 1.2, Lemma 2.1, Theorem 2.3, Proposition 2.5, Lemmas
2.7–2.8, Theorem 4.1 with Remark 4.2, Theorem 5.3 with Remark 5.4, Lemma
5.5 and Remark 5.9 as its sources, all by their v2 numbers; its body
reads the steering word's remainder cocycle as expanding at log(3/2) per
step (Remark 2.13), contrasts the published superlinear floor (Theorem
1.1) with the p_w(K) = O(K² log K) bound it states for the rigid members
of its own block-band family (its p_w(K) = O(K) assertion covers only
lingering rigid words, as one arm of an undischarged rotation-coding
pincer), imports the Corvaja–Zannier Main Theorem in the Remark 4.2
specialization (integer multiplier q = M_i, u = 3^{b_i} 2^{−a_i} ∈ Γ,
strict positivity from an odd carry) as the instrument of its lingering
face, cites Remark 5.4's machine-checked correction of [NKR25] as
external confirmation that strict positivity is load-bearing, and
inherits Remark 5.9's ineffectivity. The route's other listed statements
(Lemma 2.1, Theorem 2.3, Proposition 2.5, Lemmas 2.7–2.8, Lemma 5.5) are
not used in its body.
[[research/spine_potential/g1_tower_kill_l527/leads/novelty_pass_mn_family/_index|L527's novelty_pass_mn_family lead]]
cites the paper (without a version) as the one above-κ complexity result
in print, a proof of superlinear complexity for a boundary word via the
subspace theorem, and proposes a Stephan-method probe on its own family.
The Corvaja–Zannier source itself, Acta Math. 193 (2004), is cited by
the route directly and is not covered by this card; it is carded at
[[library/corvaja_zannier_2004_powers_algebraic_number/_index|Corvaja–Zannier (2004)]].

**Read status: claims checked.** Theorem 1.1 (page 2), Definitions
1.2–1.3, Lemma 2.1 and Theorem 2.3 (page 3), Corollary 2.4, Proposition
2.5 and Lemmas 2.7–2.8 (page 4), Definition 3.1 and Theorems 3.2 and 4.1
(page 6), Remark 4.2 (page 7), Theorem 5.3 (page 8), Remark 5.4 and
Lemma 5.5 (page 9) and Theorem 5.7 with Remark 5.9 (page 10) were read
clause by clause on the page images of the v2 copy; Theorems 2.9–2.10,
Remarks 2.11–2.13, Theorems 4.3–4.5 and 5.2 and Appendix A in its text
layer; the v3 statements of Theorem 5.3 and Remarks 5.4–5.5 in v3's text
layer. No proof, and none of the Lean development, is verified here.

## Extracted results

- [[library/stephan_2026_steering_word_complexity/theorem_1_1|Theorem 1.1: the steering word has superlinear subword complexity]].
- [[library/stephan_2026_steering_word_complexity/definition_1_2|Definition 1.2: the orbit decomposition and the steering word]].
- [[library/stephan_2026_steering_word_complexity/theorem_4_1|Theorem 4.1: the Corvaja–Zannier Main Theorem, with Remark 4.2]].
- [[library/stephan_2026_steering_word_complexity/theorem_5_3|Theorem 5.3: S-unit pairs near integers, with Remark 5.4]].
