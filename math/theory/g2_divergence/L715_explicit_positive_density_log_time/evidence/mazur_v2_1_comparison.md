---
name: theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/mazur_v2_1_comparison
title: Mazur version 2.1 against the recorded version 2 statements
desc: |
  Author-recorded comparison of the held version 2.1 (September 6,
  2026) of Mazur's positive-density paper with every statement the
  source card, its result pages, the L715 claim card and the fidelity
  record attribute to version 2: theorem numbers, constants,
  hypotheses and pages. Every recorded statement holds in 2.1 at the
  recorded page; no standing changes.
tags: []
sources: []
created: 2026-09-22T18:07:21Z
updated: 2026-09-22T18:07:21Z
---

# Mazur version 2.1 against the recorded version 2 statements

***

Tier-0 author reading. This page is not an independent verification and
is not part of the fidelity record beside it; the
[graded assessment](verify/fidelity_v2_graded.md) and the
[reviewer report](verify/fidelity_v2_report.md) keep their subject, the
version 2 statement, and this page changes nothing they say.

## Subject and method

The file read is the held
[[../library/mazur_2026_positive_density_log_time/_index|source card]]'s
`mazur_2026_positive_density_log_time_v2_1.pdf` (13 pages; the first
page prints "Date: September 6, 2026; version 2.1"; the card carries its
provenance line). The version 2 bytes the card and the record read are
not held, so the comparison is of 2.1 against the statements the corpus
recorded from version 2, not of two texts against each other. The
records compared are the source card and its result pages
([[../library/mazur_2026_positive_density_log_time/theorem_1_1|Theorem 1.1]],
[[../library/mazur_2026_positive_density_log_time/corollary_1_2|Corollary 1.2]],
[[../library/mazur_2026_positive_density_log_time/proposition_4_2|Proposition 4.2]],
[[../library/mazur_2026_positive_density_log_time/proposition_5_3|Proposition 5.3]],
[[../library/mazur_2026_positive_density_log_time/lemma_6_1|Lemma 6.1]],
[[../library/mazur_2026_positive_density_log_time/lemma_7_3|Lemma 7.3]],
[[../library/mazur_2026_positive_density_log_time/section_8|Section 8]],
[[../library/mazur_2026_positive_density_log_time/formalization|formalization]]),
the [[theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715 claim card]]
(its `statement`, Significance, Exact scope and Consequences), the
[graded assessment](verify/fidelity_v2_graded.md) and
[reviewer report](verify/fidelity_v2_report.md), and the record's
paper-side inputs `assets/fidelity_v2/paper-identity.json` and
`assets/fidelity_v2/mathematical-specification.md.txt`. The 2.1 text
layer was extracted page by page and each statement located by its
printed page (the PDF page indices coincide with the printed page
numbers 1–13); displayed formulas were compared symbol by symbol with
the recorded ones.

## Comparison

| statement | where recorded | version 2 wording, as recorded | version 2.1 page and wording | verdict |
| --- | --- | --- | --- | --- |
| paper identity | `paper-identity.json`; card frontmatter and body | version 2, September 5, 2026, 13 pages, the `_v2.pdf` URL | page 1: "Date: September 6, 2026; version 2.1"; same title and author; 13 pages; the card's held file | new version, as the card already records; title, author and page count the same |
| required mathematical scope | `paper-identity.json` | Theorem 1.1 and Corollary 1.2 on page 1; the finite arithmetic recipe in Section 8, pages 10–13 | Theorem 1.1 and Corollary 1.2 on page 1; Section 8 on pages 10–13 | unchanged |
| the map and the clock | Theorem 1.1 page; L715 `statement`; the specification | T(n) = n/2 for even n, 3n + 1 for odd n; τ(n) the least t ≥ 0 with T^t(n) = 1, ∞ otherwise, τ(1) = 0; natural logarithm; every application of T counts one step | page 1, display (1.1) and the paragraph after it: the same map, τ(n) = min{t ≥ 0 : T^t(n) = 1}, τ(1) = 0, "log denotes the natural logarithm", "We count every application of (1.1)" | unchanged |
| Theorem 1.1 | Theorem 1.1 page; L715 `statement`; graded clause 3; the specification | for the positive rational c and positive integer X0 of Section 8, every integer X ≥ X0 has #{n : 1 ≤ n < X, τ(n) ≤ (523/50) log n} ≥ cX | page 1: "The rational c and integer X0 defined in Section 8 are positive. For every integer X ≥ X0, (1.2) #{n ∈ N : 1 ≤ n < X, τ(n) ≤ (523/50) log n} ≥ cX." | unchanged |
| stated limits | Theorem 1.1 page; card "Result and limits"; L715 Consequences | positive lower natural density; neither the existence of the natural density nor density one; not every start; the conjecture unresolved | page 1: "positive lower natural density. Neither the existence of its natural density nor density one is asserted. The result does not settle the Collatz conjecture." | unchanged |
| Corollary 1.2 | Corollary 1.2 page; L715 Consequences; graded `positive_density_ten48` row | the same c and X0 with 262/25 = 10.48 in place of 523/50 = 10.46, by log n ≥ 0 for n ≥ 1 and 523/50 < 262/25 | page 1: "The same c and X0 satisfy (1.2) with 262/25 = 10.48 in place of 523/50 = 10.46. Proof. For every n ≥ 1, log n ≥ 0 and 523/50 < 262/25." | unchanged |
| comparisons | card "Result and limits" | strengthens the target-1 sublinear count of Krasikov–Lagarias; no positive-density conclusion for every target; Tao's almost-bounded conclusion distinguished | pages 1–2: Krasikov–Lagarias X^0.84 [1] and the predecessor bound X^0.90 [3]; "strengthens this target-1 counting conclusion from a sublinear power to a linear lower bound"; "does not assert a positive-density result for every target"; the Tao paragraph | unchanged in substance; 2.1 names both earlier bounds |
| Section 2 objects | Proposition 4.2 page | a(x) = v_2(3x + 1), S(x) = (3x + 1)/2^a(x); inverse words listed from the root outward; weight 3^d 2^(−A) (2.1); μ_q from independent geometric valuations, ρ_q = (2/3) 3^q μ_q (2.2); mixing (2.3) at exponents 6 and 2 | pages 2–3: the same definitions and displays, "We use fixed exponents 6 and 2" | unchanged |
| Section 3 parameters | Proposition 4.2 page | b_(j+1) = b_j + ⌊b_j/100⌋, K_j = ⌊j/100⌋, m_b = ⌈b^(3/5)⌉ (3.4); central length in [b_j − m_(b_j), b_j + m_(b_j)]; k_n = ⌊b_n/4⌋; Z_n(M) and its limit z(M) (Proposition 3.1) | pages 3–4: display (3.4), the central definition, "k_n = ⌊b_n/4⌋", Proposition 3.1 with (3.8) | unchanged |
| Lemma 4.1 | Proposition 4.2 page | arbitrarily large one-step convergent roots (4^j − 1)/3 in each ternary residue class | page 5: "Every residue class modulo 3^q contains arbitrarily large positive odd integers M with S(M) = 1", R_j = (4^j − 1)/3 | unchanged |
| Proposition 4.2 | Proposition 4.2 page (pages 5–6) | for every b_0 ≥ 32^5 a fixed odd M ≥ 16^(b_0), 3 ∤ M, S(M) = 1, z(M) > 0 | page 5 (proof to page 6): "For every b_0 ≥ 32^5, there is a fixed odd integer M ≥ 16^(b_0), not divisible by 3, such that S(M) = 1 and z(M) > 0." | unchanged |
| Section 5 definitions | Proposition 5.3 page (pages 6–7) | L_b(R) = 4^b R/(4 · 2^(r_b) · 3^b), U_b(R) = 2^(2r_b) L_b(R); the least u with 2^u L_b(R) ≥ X (5.1); 2s ≤ H_(b,u)(s) + ⌊b/8⌋ (5.2); M_(n,X) with cap K_n and ρ_(k_n); U_(n,X) with cap 1, no ρ, not a count, nonunit sources allowed | page 6: the displays and (5.1), (5.2), M_(n,X); page 7: U_(n,X) "with overshoot allowance 1", "counts every admitted source" | unchanged |
| Proposition 5.3 | Proposition 5.3 page | C_2 ≥ 0; whenever M_(n,X) > 0, 1 ≤ m ≤ k_n and n is large, M_(n,X) ≤ (8/9) 3^m U_(n,X) + 44 P C_2/m²; a fixed m with m² ≥ 88 P C_2/a; U_(n,X) ≥ η = 9a/(16 · 3^m) | page 7: display (5.4) as recorded; the proof's "m² ≥ 88 P C_2/a"; (5.5) η := 9a/(16 · 3^m) at the foot of page 7 | unchanged |
| Lemma 6.1 | Lemma 6.1 page (pages 7–8) | X U_(n,X) ≤ P #S_(n,X), S_(n,X) ⊂ [X, 32X); charge at most P/x; 3^d x < 2^A M; M not hit twice since M > 1 and S(M) = 1 | page 8, display (6.1) and its proof as recorded | unchanged; the statement is on page 8, the recorded range 7–8 covering the U_(n,X) definition on page 7 |
| Lemma 6.2 and Proposition 6.3 | Lemma 6.1 page | a common admissible generation for every large scale; #{1 ≤ x < Y : τ(x) ≤ C log x} ≥ (η/(32P)) Y for every large Y, with seed, modulus and constants fixed before Y | page 8: Lemma 6.2 and Proposition 6.3 as recorded | unchanged |
| Section 7 | Lemma 7.3 page (pages 8–10) | b_0 = 512^5; κ = 34881/10000 (7.7); every odd value before 1 at least 4096; L = log 2, h = log(12289/4096); (D + A_all) L ≤ D(L + h) + log x; κ(L + h) + 1 ≤ (523/50) L (7.9); Lemma 7.3: τ(x) ≤ (523/50) log x | page 8: "We now choose b_0 = 512^5"; page 9: (7.7) with κ = 34881/10000, the 4096 bound, L, g, h, γ; page 10: Lemma 7.3, the telescoped inequality and (7.9) | unchanged |
| Section 8.1 constants | Section 8 page; the specification; graded recipe | A_* = 6409, E_* = 2^170, L_* = 2^80, T_*, R_*, g, P_* = g^(R_* − 1)(T_*), P, S_* = 2^34 (P_* + 1), D_1, D_pt, D_exp, D_2, D_sc, D_bad, D_3, D_*, C_* = (32 A_* D_*)^(A_*), C = 2 C_* 20^6409 + 2 + 2^481 | pages 10–11: every display as recorded, symbol by symbol | unchanged |
| Lemma 8.1 | Section 8 page | ⟨\|ρ_q − ρ_m ∘ π_(q,m)\|⟩_q ≤ 2C/(3 m^6) for 1 ≤ m ≤ q | page 10: Lemma 8.1 as recorded; the Fourier–renewal specialization "proved in the accompanying formal development" (page 11) | unchanged |
| Section 8.2 recipe | Section 8 page; L715 Exact scope; the specification; graded recipe | b = 2^80; caps K_j = 16 + ⌊j/100⌋; F (8.1); N, N_t (8.2); β (8.3); Q, q, M_bound = 4^(2b + 1 + 3^q) (8.4); m = ⌊(88 M_bound C)^(1/6)⌋ + 1, J (8.5); t(u), E(0) = 0, E(j + 1) = E(j) + 17 + ⌊j/100⌋ + t(β(j)), B; c = 3/(256 M_bound 2^m), X0 = 32(2^B M_bound + 1) (8.6) | page 11: "Set b = 2^80 and, for this section, use the overshoot caps K_j = 16 + ⌊j/100⌋", displays (8.1)–(8.6), t, E and B as recorded | unchanged; the cap 16 and the recurrence's 17 = K_j + 1 are both printed, as the specification stated them |
| Sections 8.3–8.5 | Section 8 page; L715 proof page | mass at least 2/3 (8.8); ρ_m ≤ (2/3) 2^m (8.9); U_(n,X) ≥ 3/(8 · 2^m) (8.10); the seed M = (4^v − 1)/3 with 16^b < M < M_bound and S(M) = 1; a height bound for every history; the overlap threshold effective at j ≥ 20 · 10^9 | pages 11–13: (8.8) 175/256 ≥ 2/3, the root r_v with 16^b < M < 𝓜 and S(M) = 1, (8.9), (8.10), Section 8.5's 2^B 𝓜 bound and the j ≥ 20 · 10^9 threshold | unchanged |
| proof of Theorem 1.1 | Theorem 1.1 page ("assembled on page 13"); Lemma 7.3 page | X = Y/32, the common admissible generation n ≥ J, at least (Y/(32 𝓜)) · 3/(8 · 2^m) = cY sources below Y, each with τ(x) ≤ (523/50) log x | page 13: "Proof of Theorem 1.1" as recorded | unchanged |
| formal verification | formalization page | axioms propext, Classical.choice, Quot.sound; no sorry or project axiom | page 13, Section 9: the same three axioms, "no admitted proof, unproved project axiom, or native-evaluation axiom" | unchanged |
| the companion paper | card body | the natural-density paper: 27 pages, version 2 of July 21, 2026 | page 13, reference [4]: "version 2, July 21, 2026, 27 pp." | unchanged |
| the record's paper-side input | reviewer report "Paper"; graded scope | the version 2 PDF was not fetched; the transcript `mathematical-specification.md.txt` was the only paper-side input | the transcript's recipe agrees with 2.1's Section 8 in every constant and display | the record's transcript matches 2.1 |

## Outcome

Unchanged: every statement, constant, hypothesis and page the source
card, its result pages, the L715 claim card and the fidelity record
attribute to version 2 is printed in version 2.1 as recorded. Moved:
nothing; the one page detail worth noting is that Lemma 6.1's statement
is on page 8, inside the recorded range 7–8. Changed: nothing recorded.
The first page of 2.1 prints the date line and a generative-AI
disclosure paragraph; since the version 2 bytes are not held, wording
differences between the two versions outside the recorded statements
cannot be listed. No recorded statement fails in 2.1, so no discrepancy
is marked for review and no standing, status or tier is touched.
