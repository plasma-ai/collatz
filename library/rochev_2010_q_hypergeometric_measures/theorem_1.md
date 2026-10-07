---
name: rochev_2010_q_hypergeometric_measures/theorem_1
title: "Theorem 1: the M-formula linear independence measure"
desc: |
  Theorem 1 (page 1): for q = q_1/q_2 with |q_1| > |q_2| and points
  alpha_j with alpha_j/alpha_k not in q^Z and alpha_j not in P(0) q^{Z>0},
  the numbers 1, f^{(sigma)}(alpha_j q^k) are linearly independent over Q
  when gamma = log|q_2|/log|q_1| < 1/M, with the measure
  H^{-mu - C_0/sqrt(log H)}, mu = (M - 1)/(1 - M gamma); Archimedean only.
tags: []
sources: []
created: 2026-09-09T15:42:08Z
updated: 2026-10-07T19:40:41Z
---

# Theorem 1: the M-formula linear independence measure

[[rochev_2010_q_hypergeometric_measures/_index|Source digest]]

***

## Statement

From I. Rochev, *New linear independence measures for values of
q-hypergeometric series*, arXiv:1006.5413v1 (28 June 2010), page 1.
The setting: q = q_1/q_2 ∈ Q with q_1, q_2 ∈ Z \ {0} coprime and
|q_1| > |q_2|, with

    γ = log |q_2| / log |q_1|;                                      (1.1)

a polynomial P(z) ∈ Q[z] of degree d ≥ 1 with P(q^n) ≠ 0 for every
n ≥ 1; and the series f(z) = Σ_{n≥0} z^n / Π_{k=1}^{n} P(q^k).

**Theorem 1.** Take points α_1, …, α_m ∈ Q* with (1) α_j α_k^{-1} ∉ q^Z
whenever j ≠ k and (2) α_j ∉ P(0) q^{Z>0} for every j, take derivative
orders s_1, …, s_m ≥ 1, and set

    S = s_1 + … + s_m,                                              (1.2)

    M = dS + 1/2 + √(d²S² + 1/4)    if P(z) = p_d z^d, p_d ∈ Q*,
        dS + 1 + √(dS(dS + 1))      otherwise.                      (1.3)

If γ < 1/M, with γ from (1.1), then the 1 + dS numbers 1 and
f^{(σ)}(α_j q^k) (1 ≤ j ≤ m, 0 ≤ k < d, 0 ≤ σ < s_j) are linearly
independent over Q. Quantitatively, some constant
C_0 = C_0(q, P, m, α_j, s_j) > 0 makes every nonzero integer vector
A = (A_0, A_{j,k,σ}) ∈ Z^{1+dS} satisfy

    |A_0 + Σ_{j=1}^{m} Σ_{k=0}^{d−1} Σ_{σ=0}^{s_j−1}
                       A_{j,k,σ} f^{(σ)}(α_j q^k)|
        ≥ H^{−μ − C_0/√(log H)},

with H = max{max_{j,k,σ} |A_{j,k,σ}|, 2} and

    μ = (M − 1)/(1 − Mγ).                                           (1.4)

Read from the page image: the two branches of (1.3) are as displayed,
and the exponent of H is −μ − C_0/√(log H) with μ from (1.4). The
absolute value is the ordinary one: the note works over Q at the
Archimedean place only. Its introduction records that the case of
rational roots of P with P(0) = 0 was proved by Katsurada [2] with a
larger M when P is not a monomial (see also Sankilampi–Väänänen [4]),
that the qualitative general case for q ∈ Z is essentially in
Amou–Väänänen [1] under α_j ∉ P(0) q^Z, and that the Izvestiya paper
[3] — carded at
[[rochev_2011_q_series_linear_independence/theorem_1_1|Theorem 1.1]]
— proved "quantitative results in the general case under a milder
condition posed on q but with the estimate of the form
exp(−C(log H)^{3/2})"; the note modifies that method.

## Proof and use

**Read status: claims checked; proof read for structure, not
verified.** Theorem 1 with (1.1)–(1.4) was read on the page image of
page 1; §§ 2–5 were read in the text layer. § 2 defines the linear
forms v_n (2.2), the recursion v_n = P(q^n) v_{n−1} + u_n (2.3), the
difference operators D_a = I − aB (2.4) and the iterates v_{l,n} (2.7);
§ 3 proves that a run of dS + 1 vanishing v_{l_0,n} would make the
generating function of the v_n rational (Lemma 3) and that it is not
(Lemma 4), whence Lemma 5, the non-vanishing lemma; § 4 ("Main
proposition") clears denominators to integer forms
w_{l,n} = D^n q_1^{Sl(l+1)/2} q_2^{dn(n+1)/2} v_{l,n} ∈ Z[x] and
records their height, smallness and non-vanishing (Proposition 1); § 5
("Proof of Theorem 1") chooses l and n from H and derives the measure —
the forms-to-measure template.

The corpus consumes the note, not the Izvestiya theorem, wherever it
writes "arXiv:1006.5413":
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/vw_measure_dividend/_index|vw_measure_dividend]]
reads (1.3)–(1.4) as the lane identity θ = (M − 1)/(1 − Mγ) with
M = 1/Γ(D, 0) against the Väänänen–Wallisser threshold — at d = 1 and
monomial P, M = S + 1/2 + √(S² + 1/4) is indeed the reciprocal of
Γ(S, 0) = (2S + 1 − √(1 + 4S²))/(2S) — and
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/measure_extraction_endgame/_index|measure_extraction_endgame]]
takes the integer-forms endgame as its template, citing "§§4–5"; the
forms are § 4 and the passage to the measure is § 5. The route
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/cyclotomic_hankel_2adic_window/_index|cyclotomic_hankel_2adic_window]]
and the lead
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|tschakaloff_ramp_seed_irrationality]]
name the threshold γ < 1/M without the id, as "the SV 2007/Rochev
M-formula" of a three-print wall: at d = 1, monomial P and S = 2,
M = (5 + √17)/2 and γ < 1/M is λ < M/(M − 1) = (√17 + 1)/4 with
λ = 1/(1 − γ). Cautions: the hypothesis |q_1| > |q_2| places |q| > 1
at the Archimedean place, and any 2-adic use is the consumer's
transposition; the constant C_0 is existential; H is measured on the
coefficients A_{j,k,σ} only, with A_0 free; condition 1 ranges over
all integer exponents including 0, so the points must be distinct.
