---
name: rochev_2010_q_hypergeometric_measures
title: "Rochev (2010): linear independence measures for q-series values"
desc: |
  Rochev (2010, arXiv note): Archimedean linear independence of 1 and the
  derivatives f^{(sigma)}(alpha_j q^k) of a q-hypergeometric series when
  gamma < 1/M, with the polynomial-type measure exponent
  mu = (M - 1)/(1 - M gamma); the integer-forms endgame of sections 4-5.
tags: []
sources: []
license: reserved
created: 2026-09-09T15:42:08Z
updated: 2026-10-07T19:40:41Z
---

# Rochev (2010): linear independence measures for q-series values

[[_index|..]]

[[rochev_2010_q_hypergeometric_measures/rochev_2010_q_hypergeometric_measures.pdf|rochev_2010_q_hypergeometric_measures.pdf]]: ...

[[rochev_2010_q_hypergeometric_measures/theorem_1|theorem_1]]: Theorem 1 (page 1): for q = q_1/q_2 with |q_1| > |q_2| and points
alpha_j with alpha_j/alpha_k not in q^Z and alpha_j not in P(0) q^{Z>0},
the numbers 1, f^{(sigma)}(alpha_j q^k) are linearly independent over Q
when gamma = log|q_2|/log|q_1| < 1/M, with the measure
H^{-mu - C_0/sqrt(log H)}, mu = (M - 1)/(1 - M gamma); Archimedean only.

***

## Source and access

I. Rochev, *New linear independence measures for values of
q-hypergeometric series*,
[arXiv:1006.5413v1](https://arxiv.org/abs/1006.5413) [math.NT],
submitted 28 June 2010, 8 pages, the only version; the arXiv record
carries no journal reference, and no DOI beyond the arXiv-issued one is
asserted. The footnote on page 1 records support by RFBR grant
09-01-00371a. Inspected copy: the arXiv PDF
(`https://arxiv.org/pdf/1006.5413`, stamp "arXiv:1006.5413v1 [math.NT]
28 Jun 2010"); page numbers below refer to it. Held as
[rochev_2010_q_hypergeometric_measures.pdf](rochev_2010_q_hypergeometric_measures.pdf):
131,037 bytes. The arXiv record names arXiv's non-exclusive distribution license
(arXiv:1006.5413), every other right reserved. No redistribution license
is verified, and the copy carries no printed usage notice.

**Not the arXiv version of the Izvestiya paper.** This note and
I. P. Rochev, *On linear independence of values of certain q-series*,
Izv. Math. 75 (2011) 177–221
([[rochev_2011_q_series_linear_independence/_index|its card]])
are distinct papers, and this card exists so that the two are not read
as one. The corpus cites them on disjoint pages: the note by its arXiv
id on two route pages, vw_measure_dividend and
measure_extraction_endgame, that never name the Izvestiya paper, and the
Izvestiya paper by theorem, remarks and pages on other pages that never
write the id; no corpus page treats the two as one work. They
cross-cite: the note's reference [3] cites the Izvestiya paper as
"accepted for publication in Izv. RAN. Ser. Mat."; the Izvestiya paper's
reference [17] cites the note as "arXiv: math/1006.5413v1"; the note has
one theorem ("Theorem 1") and displays (1.1)–(1.4), (2.1)–(2.12),
(3.1)–(3.3); and the Izvestiya paper has no arXiv version (the arXiv
author listing for Igor Rochev, checked 9 September 2026, holds
0811.1547, 0812.2921, 1006.5413 and 1102.2014, the last carded at
[[rochev_2011_finite_place_measures/_index|rochev_2011_finite_place_measures]]).
"Theorem 1.1", "(1.7)–(1.13)", "Remark 1.1/1.2" and "Corollary 1.1"
belong to the Izvestiya paper; the "M-window", the "lane identity
θ = (M − 1)/(1 − Mγ)", the "§§4–5 endgame" and the Rochev half of
"the SV 2007/Rochev M-formula" belong to this note. The corpus never names the note by
title: it appears as "arXiv:1006.5413", "Rochev 2010" and "Rochev's
primary" on the two route pages, neither of which cites the Izvestiya
paper or its Theorem 1.1, and by its M-formula alone on the flank route
and the ramp lead, which cite "Rochev 2011 Theorem 1.1" and never write
the note's id; the sites are named under the hooks below.

## Digest and reading status

Setting (page 1). q = q_1/q_2 ∈ Q with q_1, q_2 ∈ Z \ {0},
gcd(q_1, q_2) = 1, |q_1| > |q_2|, and γ = log|q_2|/log|q_1| (1.1);
P(z) ∈ Q[z] with d := deg P ≥ 1 and P(q^n) ≠ 0 for n ≥ 1;
f(z) = Σ_{n≥0} z^n / Π_{k=1}^{n} P(q^k), the q-hypergeometric series
with denominator P (P(z) = z gives the Tschakaloff series
Σ z^n q^{−n(n+1)/2}). The absolute value is the ordinary one: the note
works over Q at the Archimedean place.

[[rochev_2010_q_hypergeometric_measures/theorem_1|Theorem 1]]
(page 1): for α_1, …, α_m ∈ Q* with 1. α_j α_k^{-1} ∉ q^Z for j ≠ k and
2. α_j ∉ P(0) q^{Z>0}, and s_1, …, s_m ≥ 1 with S = Σ s_j (1.2), put
M = dS + 1/2 + √(d²S² + 1/4) if P(z) = p_d z^d and
M = dS + 1 + √(dS(dS + 1)) otherwise (1.3); if γ < 1/M then 1 and the
f^{(σ)}(α_j q^k) (1 ≤ j ≤ m, 0 ≤ k < d, 0 ≤ σ < s_j) are linearly
independent over Q, and
|A_0 + Σ A_{j,k,σ} f^{(σ)}(α_j q^k)| ≥ H^{−μ − C_0/√(log H)} for
integer vectors A ≠ 0, H = max{max |A_{j,k,σ}|, 2}, with
μ = (M − 1)/(1 − Mγ) (1.4). The introduction (page 2) places the
result: Katsurada [2] proved the case of rational roots of P with
P(0) = 0, with a larger M for non-monomial P (see also
Sankilampi–Väänänen [4]); Amou–Väänänen [1] essentially proved the
qualitative general case for q ∈ Z under α_j ∉ P(0) q^Z; and the
Izvestiya paper [3] "proved quantitative results in the general case
under a milder condition posed on q but with the estimate of the form
exp(−C(log H)^{3/2})" — the note modifies that method to reach a
polynomial-type measure. § 2 (pages 2–4) constructs the linear forms
u_n, v_n (2.1)–(2.3), the difference operators D_a = I − aB (2.4) and
the iterates v_{l,n} (2.7), with the size Lemmas 1–2; § 3 (pages 4–6)
is the non-vanishing lemma: dS + 1 consecutive vanishing v_{l_0,n}
would make the generating function of the v_n rational (Lemma 3),
which conditions 1–2 forbid (Lemma 4), whence Lemma 5; § 4 ("Main
proposition", pages 6–7) clears denominators to integer forms
w_{l,n} = D^n q_1^{Sl(l+1)/2} q_2^{dn(n+1)/2} v_{l,n} ∈ Z[x] with height
at most |q_1|^{dn²/2 + Sl²/2 + O(n+1)}, a smallness bound at any vector
ω annihilating the values, and non-vanishing within dS + 1 consecutive
n (Proposition 1); § 5 ("Proof of Theorem 1", page 7) chooses
l ≍ √(log H) and n ≍ (M − 1)l/d so that w_{l,n} at the integer vector
is a nonzero integer while at the annihilating vector it is at most
1/2, and reads the measure off the height bound — the
forms-to-measure step.

The corpus consumes the note, not the Izvestiya theorem, wherever it
writes "arXiv:1006.5413":
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/vw_measure_dividend/_index|vw_measure_dividend]]
reads (1.3)–(1.4) as the lane identity θ = (M − 1)/(1 − Mγ) with
M = 1/Γ(D, 0) against the Väänänen–Wallisser threshold
([[vaananen_wallisser_1989_tschakaloff_independence/satz|the
VW SATZ]]; at d = 1 and monomial P, M = S + 1/2 + √(S² + 1/4) is the
reciprocal of Γ(S, 0) = (2S + 1 − √(1 + 4S²))/(2S)), calls the note
"Rochev's primary (arXiv:1006.5413, in hand, self-contained)" in its
surcharge-question paragraph and "Rochev 2010" in the audit it
proposes, and verifies its transposed 2-adic window "term-by-term on
the 1006.5413 M-window";
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/measure_extraction_endgame/_index|measure_extraction_endgame]]
quotes "the Rochev linear-independence law transposed to the 2-adic
place" for its cross-check exponent μ = 47.91 — the polynomial exponent
(1.4), which the Izvestiya theorem does not have — and takes the
integer-forms endgame as its worked template, citing "arXiv:1006.5413
§§4–5": the forms are § 4 and the passage to the measure is § 5. Those
two pages name this note only (as "Rochev's primary" and by id) and
never cite the Izvestiya paper. The route
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/cyclotomic_hankel_2adic_window/_index|cyclotomic_hankel_2adic_window]]
and the lead
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|tschakaloff_ramp_seed_irrationality]]
cite the Izvestiya paper and also name this note's threshold, without
its id, as "the SV 2007/Rochev M-formula" (the lead: the
"VW–SV–Rochev-2010 M-formula lineage") in a three-print wall: their
bound M/(M − 1) = (√17 + 1)/4 is γ < 1/M written as λ < M/(M − 1) with
λ = 1/(1 − γ), at d = 1, monomial P and S = 2, where (1.3) gives
M = (5 + √17)/2. The lead
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/_index|hankel_window_period_perimeter]]
cites the Izvestiya paper only and consumes nothing from this note. No
theory page cites the note.

**Read status: claims checked.** Theorem 1 with displays (1.1)–(1.4)
was read clause by clause on the page image of page 1; §§ 2–5 were read
in the text layer for structure, Proposition 1's three clauses on
pages 6–7 included. The proof is not verified. The 2-adic uses of the
M-formula and of the endgame are transpositions the consumers own; the
note itself is Archimedean.

## Extracted result

- [[rochev_2010_q_hypergeometric_measures/theorem_1|Theorem 1: the M-formula linear independence measure]].
