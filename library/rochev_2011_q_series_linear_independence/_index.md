---
name: rochev_2011_q_series_linear_independence
title: "Rochev (2011): linear independence of q-series values"
desc: |
  Rochev (2011): the Archimedean and p-adic m-point linear independence
  theorem for q-hypergeometric values with the explicit threshold
  (1.13); the paper has no arXiv version, and the 2010 note
  arXiv:1006.5413, cited by its id on two route pages that never name
  this paper, is a distinct paper carded apart.
tags: []
sources: []
license:
  rochev_2011_q_series_linear_independence_english.pdf: reserved
  rochev_2011_q_series_linear_independence_russian.pdf: reserved
created: 2026-09-09T15:29:19Z
updated: 2026-12-09T06:13:11Z
---

# Rochev (2011): linear independence of q-series values

[[_index|..]]

[[rochev_2011_q_series_linear_independence/theorem_1_1|theorem_1_1]]: Theorem 1.1 (Izv. Math. 75 (2011), pages 179-180): for P(y), Q = 1 and
points alpha_j with (i)-(ii), the numbers 1, f^{(sigma)}(alpha_j q^k)
are linearly independent over K at any place w with |q|_w > 1 once
lambda < (2d/3 + alpha)/(2d/3 - gamma) (1.13), with the measure
exp(-(C_0 + eps)(log H)^{3/2}).

***

## Source and access

I. P. Rochev, *On linear independence of values of certain q-series*, Izvestiya:
Mathematics **75** (2011), no. 1, 177–221, DOI
[10.1070/IM2011v075n01ABEH002531](https://doi.org/10.1070/IM2011v075n01ABEH002531);
English translation of *О линейной независимости значений некоторых q-рядов*,
Izvestiya Rossiiskoi Akademii Nauk, Seriya Matematicheskaya **75** (2011), no.
1, 181–224, DOI [10.4213/im4062](https://doi.org/10.4213/im4062). Received 26
November 2008, revised 22 October 2009 (Math-Net.Ru record); UDC 511; MSC 11J72,
11J82.

Both versions are free at Math-Net.Ru, reached from the [record
page](https://www.mathnet.ru/php/archive.phtml?wshow=paper&jrnid=im&paperid=4062&option_lang=eng).
The inspected copies were: English translation and Russian original. No
redistribution license has been verified; neither copy carries a printed usage
notice on the pages read.

- English translation
  (`https://www.mathnet.ru/php/getFT.phtml?jrnid=im&paperid=4062&what=fullteng&option_lang=eng`).
  The copy read was
  `rochev_2011_q_series_linear_independence_english.pdf`
  (533,385 bytes). It has 45 pages, pdfeTeX; first-page header "Izvestiya:
  Mathematics 75:1 177–221 © 2011 RAS(DoM) and LMS / Izvestiya RAN: Ser. Mat.
  75:1 181–224 DOI 10.1070/IM2011v075n01ABEH002531". Page numbers below
  refer to it.
- Russian original
  (`https://www.mathnet.ru/php/getFT.phtml?jrnid=im&paperid=4062&what=fullt&option_lang=eng`).
  The copy read was
  `rochev_2011_q_series_linear_independence_russian.pdf`
  (764,776 bytes). It has 44 pages; header "СЕРИЯ МАТЕМАТИЧЕСКАЯ Том 75, № 1,
  2011", "УДК 511", "© И. П. Рочев, 2011". Its page numbers exceed the
  translation's by 4 in § 1 (Theorem 1.1 on pages 183–184 there, 179–180
  in the translation) and by 3 at the end (224 against 221).

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

**This paper has no arXiv version.** The arXiv id 1006.5413, which the corpus
cites on two route pages, vw_measure_dividend and measure_extraction_endgame,
that never name this paper, is I. Rochev, *New linear independence measures for
values of q-hypergeometric series* (28 June 2010, 8 pages), a distinct paper
carded at
[[rochev_2010_q_hypergeometric_measures/_index|rochev_2010_q_hypergeometric_measures]]
so that the two are not read as one: this paper's reference [17] cites that note
as "arXiv: math/1006.5413v1", and the note's reference [3] cites this paper as
"accepted for publication in Izv. RAN. Ser. Mat."; the note has one theorem
("Theorem 1") and displays (1.1)–(1.4), so the corpus's "Theorem 1.1",
"(1.7)–(1.13)", "Remark 1.1/1.2" and "Corollary 1.1", cited on pages that never
write the id, are this paper's. The arXiv author listing for Igor Rochev
(checked 9 September 2026) holds 0811.1547, 0812.2921 (with Krattenthaler,
Väänänen and Zudilin), 1006.5413 and 1102.2014 only.

## Digest and reading status

Setting (pages 177–178). K is a number field of degree κ, M its set of
places, with |p|_v = p^{-1} for v | p and |x|_v = |x| on Q for v | ∞;
H(α) is the absolute multiplicative height, so H(a/b) = max{|a|, |b|}
for coprime integers. For q ∈ K and a place w with |q|_w > 1,
λ = κ log H(q) / (κ_w log |q|_w) (1.1); λ ≥ 1, with λ = 1 iff |q|_v ≤ 1
at every other place. Polynomials P(x, y) ∈ K[x, y], Q(x) ∈ K[x] with
d = deg_y P ≥ 1 and P(n, q^n) Q(n) ≠ 0 for n ≥ 1 define
Π_n(z) = Π_{k=1}^{n} P(k, z^k)/Q(k) (1.2) and the entire function
f(z) = Σ_{n≥0} z^n / Π_n(q) (1.3) on C_w; the q-exponential E_q (1.5)
and the Chakalov function T_q(z) = Σ z^n q^{-n(n+1)/2} (1.6) are the
cases P(y) = y − 1 and P(y) = y with Q = 1. The abstract states that
the results "are proved in both the Archimedean and p-adic cases".

[[rochev_2011_q_series_linear_independence/theorem_1_1|Theorem 1.1]]
(pages 179–180) is the m-point theorem for P(x, y) = P(y), Q = 1:
points α_1, …, α_m ∈ K* with (i) α_j α_k^{-1} ∉ q^Z for j ≠ k and
(ii) α_j ∉ P(0) q^{Z>0}, derivative orders s_j ≥ 1 with s = Σ s_j
(1.8), the constants α (1.9), β (1.10) and γ (1.11)/(1.12) built from
Z(a, b) = π^{-2} Σ_{n≥0} ⌊an + b⌋^{-2} (1.7); if
λ < (2d/3 + α)/(2d/3 − γ) (1.13) then 1 and the f^{(σ)}(α_j q^k)
(1 ≤ j ≤ m, 0 ≤ k < d, 0 ≤ σ < s_j) are linearly independent over K,
with the measure |η_0 + Σ η_{j,k,σ} f^{(σ)}(α_j q^k)|_w ≥
|η|_w exp(−(C_0 + ε)(log H)^{3/2}) for H = max{H(η), H_0} and an
explicit C_0. Remark 1.1 (page 180) says the proof can often weaken
(1.13) a little, for example when P has roots of unity other than 1
among its roots, and notes the re-encoding P(y) = R(y^t) with
λ(q^t) = λ(q); Remark 1.2 (pages 180–181) weakens it when two of the
α_j q^k have a root-of-unity ratio (for 1, E_q(α), E_q(−α):
λ < 270/163 against the theorem's λ < 45/28). Corollary 1.1
(page 181) is the case E_q, K = Q, q = ρ/σ, |ρ| > |σ|, α ∈ Q*,
α ∉ −q^{Z>0}: E_q(α) is irrational when γ = log|σ|/log|ρ| < 7/12, with
an exp(−(C_1 + ε)(log S)^{3/2}) measure, and not a quadratic irrational
when γ < 1/6. The paper's further results (Theorems 1.2 and 1.3 and
the later corollaries) and its §§ 2–6 (difference operators, Bézivin's
auxiliary polynomials with their Hankel determinants and cyclotomic
content, the non-vanishing lemma, the approximation lemma, the proofs)
were not read.

The 2010 arXiv note's Theorem 1 is the Archimedean, K = Q case of the
same shape with a sharper, polynomial-type measure
(γ < 1/M, μ = (M − 1)/(1 − Mγ)); its introduction describes this paper
as treating the general case "under a milder condition posed on q but
with the estimate of the form exp(−C(log H)^{3/2})". It is carded at
[[rochev_2010_q_hypergeometric_measures/theorem_1|Theorem 1 of
the 2010 note]].

The corpus consumes Theorem 1.1 as a located print, never re-proved, always
fenced as an unverified import: the route
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/cyclotomic_hankel_2adic_window/_index|cyclotomic_hankel_2adic_window]]
applies it at K = Q, w = 2, P(y) = y, Q = 1, m = 2, s_1 = s_2 = 1 (α = 5/24, β =
7/54, γ = 7/54 + Z(4, 3) + Z(4, 4), threshold (7/8)/(2/3 − γ)), checks (i)–(ii)
for its two points, records the measure shape and reproduces Corollary 1.1 and
Remark 1.2 as checks of its transcription; the lead
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/_index|hankel_window_period_perimeter]]
measures the (m, s) perimeter of (1.13) from (1.9)–(1.11) and uses Remark 1.1's
re-encoding and Remark 1.2's scope (P1–P4, P7); the derivation package of
[[../wiki/theory/g1_tower/L602_quasi_affine_reach_package/derivation/_index|L602]]
names the theorem as the strongest located print on its threshold currency (the
L602 card itself asserts no irrationality);
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/tape_path_map/_index|tape_path_map]],
[[../wiki/research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]
(the (log H)^{3/2} measure shape against the polynomial VW measure) and the
retrieval census of
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|tschakaloff_ramp_seed_irrationality]]
cite it at the same standing. The two pages that write "arXiv:1006.5413" —
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/vw_measure_dividend/_index|vw_measure_dividend]]
(the M-formula and the lane identity μ = (M − 1)/(1 − Mγ)) and
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/measure_extraction_endgame/_index|measure_extraction_endgame]]
(the integer-forms endgame) — consume the 2010 note, carded apart, not this
theorem. The
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/sparse_twist_minimal_fold/_index|sparse_twist_minimal_fold]]
lead names "the Rochev-type construction" without consuming a statement.
Rochev's later note arXiv:1102.2014 — listed on the ramp lead among the
instruments whose q-hypothesis forces |q|_∞ ≤ 1 and as the burn-guard that fires
at w = 2 on h/c > log₂3 − 1 words, and read on vw_measure_dividend as "Rochev's
own printed finite-place endgame" (proof of its Theorem 1) — is neither of these
papers; it is carded at
[[rochev_2011_finite_place_measures/_index|rochev_2011_finite_place_measures]]
(claims checked; proof not verified).

**Read status: claims checked.** Theorem 1.1 with displays (1.7)–(1.13),
Remarks 1.1–1.2 and Corollary 1.1 were read clause by clause on the
page images of pages 179–181 of the English translation and pages
183–185 of the Russian original; the setting displays (1.1)–(1.6)
stand on page 178 (Russian page 182) and were read on the page image
of Russian page 182 and the translation's text layer.
No proof is verified: §§ 2–6 are unaudited, and the paper's other
theorems and corollaries were not read. Of the consumers' arithmetic,
the route's α = 5/24, β = 7/54 and its C_0 at d = 1 were re-derived from
the printed displays; the perimeter table's numerics were not.

The auxiliary construction in displays (3.1)–(3.4) was also checked
against English print page 189. The
[[../wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/scalar_controls|bank-direction specialization]]
re-derives its reduction to a doubly decimated determinant and retains
finite primitive-size tests. This consumes the defining construction,
not a linear-independence theorem. No complete proof audit of §§ 2–6
is recorded.

The
[[../wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/polynomial_clocks/_index|polynomial-clock specialization]]
checks the two-point window at q=243/64, alpha1=512/6561 and
alpha2=128/2187 against English print pages 179–180. Its
[[../wiki/theory/g1_tower/L12399_shallow_clock_polynomial_exclusion/_index|L12399
derivation]] proves the needed restricted irrationality by explicit
binary moments and ternary coefficient-content bounds. It credits the
auxiliary construction without consuming the paper's unaudited proof
as a premise or asserting novelty over its theorem.

## Extracted result

- [[rochev_2011_q_series_linear_independence/theorem_1_1|Theorem 1.1: the m-point threshold theorem with its measure]].
