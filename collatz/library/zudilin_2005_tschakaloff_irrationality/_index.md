---
name: library/zudilin_2005_tschakaloff_irrationality
title: "Zudilin (2005): elementary irrationality of Tschakaloff series"
desc: |
  Zudilin (2005): an elementary proof that the Tschakaloff value T_q(z)
  is irrational for non-zero rationals q = q_1/q_2 and z with |q| > 1
  and log|q_2|/log|q_1| < (3 - sqrt 5)/2, with a measure, through
  explicit integer forms B_n T_q(z) - A_n.
tags: []
sources: []
license: reserved
created: 2026-09-09T15:29:19Z
updated: 2026-09-09T19:02:04Z
---

# Zudilin (2005): elementary irrationality of Tschakaloff series

[[library/_index|..]]

[[library/zudilin_2005_tschakaloff_irrationality/displays_3_10|displays_3_10]]: Displays (3)-(10) (pages 2-3): the polynomial R_n(T; q) with integer
coefficients C_k(q) of degree at most n(n+1)/2, the series I_n with
shift m = floor(beta n), its expansion (8), and the clearing (9) that
makes I~_n = B_n T_q(z) - A_n with A_n, B_n integers.

[[library/zudilin_2005_tschakaloff_irrationality/theorem|theorem]]: The Theorem (page 1): for nonzero rationals q = q_1/q_2 and z with
|q| > 1 and gamma = log|q_2|/log|q_1| < gamma_0 = (3 - sqrt 5)/2, T_q(z)
is irrational and |T_q(z) - a/b| > |b|^{-1 - (sqrt 5 - 1)/(2(gamma_0 -
gamma)) - eps} for |b| >= b_0(eps).

[[library/zudilin_2005_tschakaloff_irrationality/zudilin_2005_tschakaloff_irrationality.pdf|zudilin_2005_tschakaloff_irrationality.pdf]]: ...

***

## Source and access

Wadim Zudilin, *An elementary proof of the irrationality of Tschakaloff
series*, [arXiv:math/0506086v1](https://arxiv.org/abs/math/0506086)
[math.NT], 5 June 2005, 5 pages, AMSTeX, the only version; dedicated to
A. B. Shidlovskii on his 90th birthday. The arXiv record gives the
journal reference Fundam. Prikl. Mat. **11** (2005), no. 6, 59–64
(Russian), with English translation in Journal of Mathematical Sciences
**146** (2007), no. 2, 5669–5673, DOI
[10.1007/s10958-007-0382-0](https://doi.org/10.1007/s10958-007-0382-0)
(the DOI and the translation's volume and pages confirmed on Crossref;
the Russian pages rest on the arXiv metadata alone). Inspected copy:
the arXiv PDF (`https://arxiv.org/pdf/math/0506086`, stamp
"arXiv:math/0506086v1 [math.NT] 5 Jun 2005"); page numbers below refer to
it. Neither journal version was inspected. Held as
[zudilin_2005_tschakaloff_irrationality.pdf](zudilin_2005_tschakaloff_irrationality.pdf):
108,847 bytes, SHA-256
`2a2f512086e806c1c4ffc9c4739a3a5683f5b1049b209e1283421d47b681671a`. The
arXiv abstract page reads "assumed 1991-2003 license"
(https://arxiv.org/abs/math/0506086v1, read 2026-10-02): arXiv's assumed
license, every other right reserved. No redistribution license is
verified; the ramp lead keeps the arXiv TeX source as its own evidence
asset (`evidence/assets/literature/zudilin_math0506086.tex`), a different
file from the PDF held here.

## Digest and reading status

The Tschakaloff series is T_q(z) = Σ_{n≥0} z^n q^{−n(n−1)/2} (1),
entire for |q| > 1; Tschakaloff (1919), the introduction says (page 1),
proved irrationality and linear independence of its values at non-zero
rational z, q under conditions on q, generalizing Szász's method for
Θ_q(z) = Σ z^n q^{−n²} = T_{q²}(z/q); the held 1919 print proves
irrationality alone (Satz I and Satz II, page 63), as the
[[library/tschakaloff_1919_arithmetic_properties_theta_series/_index|Tschakaloff (1919) card]]
records. The note gives an elementary proof of Tschakaloff's theorem and
of its quantitative form in Bundschuh's [3, Satz 2]. The
[[library/zudilin_2005_tschakaloff_irrationality/theorem|Theorem]]
(page 1): for nonzero rationals q = q_1/q_2 and z with |q| > 1 and
q_1, q_2 ∈ Z, if γ = log|q_2|/log|q_1| < γ_0 = (3 − √5)/2 then T_q(z) is
irrational, and for every ε > 0 there is b_0(ε) with
|T_q(z) − a/b| > |b|^{−1 − (√5−1)/(2(γ_0−γ)) − ε} for all integers a, b
with |b| ≥ b_0(ε) (2). Section 2 (pages 2–4) is the proof: the
[[library/zudilin_2005_tschakaloff_irrationality/displays_3_10|displays (3)–(10)]]
build R_n(T; q) = Π_{k=1}^{n} (1 − q^k T) = Σ C_k(q) T^k with
C_k ∈ Z[q] of degree ≤ n(n+1)/2, so that q_2^{n(n+1)/2} C_k(q_1/q_2) is
an integer (6); with m = ⌊βn⌋ and β = (√5 − 1)/2 the series
I_n = Σ_{t≥1} R_n(q^{−t}; q) z^{t+m} q^{−(t+m)(t+m−1)/2} (7) expands as
a Q-combination of T_q(z) and a finite sum (8), and clearing by
z_1^n z_2^m q_1^{m(m−1)/2} q_2^{n(n+1)/2 + n(n−1)/2 + nm} (9) gives
Ĩ_n = B_n T_q(z) − A_n with A_n, B_n ∈ Z (10). Displays (11)–(14) give
the growth of B_n and the decay of Ĩ_n (the sum starts at t = n + 1
because R_n(q^{−t}; q) = 0 for t ≤ n, so I_n ≠ 0 for large n), the
irrationality follows from |bĨ_n| ≥ 1 against |bĨ_n| → 0, and the
measure (2) is left to the reader from (10), (13), (14) and a standard
lemma stated on page 4. Section 3 (pages 4–5) records that the
hypothesis γ < γ_0 = 0.381966… is expected to be removable but open,
that Szász's method "requires the condition γ < 1/3 (which is worse,
since 1/3 < γ_0) corresponding to the simpler choice β = 0", that
β = (√5 − 1)/2 is optimal for this construction, the transcendence of
T_q(q^k) for algebraic q via Nesterenko's theorem, the functional
equation T_q(z) = 1 + z T_q(z/q) as an instance of Mahler's general
problem outside the reach of Mahler's method, and the closed form
C_k(q) = (−1)^k [n choose k]_q q^{k(k+1)/2}.

The corpus consumes the construction as algebra and the theorem as a
window, never the theorem as a 2-adic statement:
[[research/g1_tower/tape_infinitude_form_l601/leads/qdiff_tschakaloff_transposition/_index|qdiff_tschakaloff_transposition]]
reads the note whole (pin T1) and transposes displays (3), (8), (9) at
z = 1 to Q_2 with a variable shift β, the size estimates being its own;
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|tschakaloff_ramp_seed_irrationality]]
imports only the finite algebra of (3)–(10) into its
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/derivation|derivation]]
and records on its
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/literature|literature audit]]
that the printed theorem, being Archimedean with γ < γ_0, does not
settle the ramp value;
[[research/spine_potential/g1_tower_kill_l527/leads/qdifference_window_correction/_index|qdifference_window_correction]]
transcribes the theorem's window and the Section 3 sentence on Szász's
β = 0 slice, which
[[research/spine_potential/g1_tower_kill_l527/leads/cut_criterion_wall/_index|cut_criterion_wall]]
cites for the golden window; and
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/steady_drift_return_residual/_index|steady_drift_return_residual]]
takes displays (7)–(10) at zero shift as the classical Padé pair. No
theory page consumes this note.

**Read status: claims checked.** The whole note was read; the Theorem
with display (2) and displays (1), (3)–(13) were read clause by clause
on the page images of pages 1–3, Section 3 in the text layer. The proof
(pages 2–4) was read but is not verified, and the derivation of the
measure (2) from the concluding lemma is left to the reader in the
print. The journal versions were not inspected.

## Extracted results

- [[library/zudilin_2005_tschakaloff_irrationality/theorem|Theorem: irrationality and measure for Tschakaloff values]].
- [[library/zudilin_2005_tschakaloff_irrationality/displays_3_10|Displays (3)–(10): the integer forms B_n T_q(z) − A_n]].
