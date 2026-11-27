---
name: diophantine_rational_approximation
desc: |
  Effective rational approximation beyond linear forms: Zudilin's distance
  of (3/2)^k from integers; Calegari-Dimitrov-Tang's holonomy bounds (2024
  development and 2025 survey); Bugeaud-Yao's Pade/Hankel method for p-adic
  transcendence and irrationality exponents of automatic and Mahler numbers;
  and the 2006 Wang-Xu transcendence measures underlying Bugeaud-Yao, with
  Wang's theorem as a special case.
tags: []
sources: []
created: 2026-07-23T19:53:05Z
updated: 2026-11-25T05:30:46Z
---

# diophantine_rational_approximation

***

Separate statements about functions from statements about their values.
[[bell_bugeaud_coons_2015_mahler_numbers/_index|Mahler-number
approximation]], [[adamczewski_faverjon_2023_nishioka/_index|Nishioka's
theorems]], and
[[adamczewski_faverjon_2020_multivariate_mahler/_index|multivariate
Mahler theory]] enlarge the function-to-value route; the last card distinguishes
the historical preprint, final text, and addendum. A Collatz application needs
a genuine functional equation and a specialization satisfying the source's
regularity and independence assumptions. The p-adic results below have their
own convergence and field hypotheses and cannot be substituted for complex
specialization results without a new argument.

## Source catalog

Sources in this subject are cataloged individually:

- [[bugeaud_yao_2017_padic_irrationality_exponents/_index|bugeaud_yao_2017_padic_irrationality_exponents]]
- [[wang_xu_2006_padic_transcendence_measures_mahler/_index|wang_xu_2006_padic_transcendence_measures_mahler]]
- [[wang_2006_padic_transcendence_mahler_values/_index|wang_2006_padic_transcendence_mahler_values]]
- [[zudilin_2007_three_halves_power_bound/_index|zudilin_2007_three_halves_power_bound]]
- [[calegari_dimitrov_tang_2025_holonomy_bounds/_index|calegari_dimitrov_tang_2025_holonomy_bounds]]
- [[mahler_1968_powers_three_halves/_index|mahler_1968_powers_three_halves]]
- [[stephan_2026_confinement_certificates/_index|Stephan (2026): confinement certificates, kernel-checked emptiness of generalized Z-number windows and unions at base 3/2 beyond length 1/3]] (unrefereed repository preprint; claims checked; proofs unverified here, Lean development registry-checked and reported only).
- [[stephan_2026_confinement_schemas/_index|Stephan (2026): confinement schemas, a depth criterion for windows of length 1/p and Z_{3/2}(2/7, 5/7) = ∅, implied by Dubickas (2006)]] (unrefereed repository preprint; claims checked; proofs unverified here, Lean development registry-checked and reported only).
- [[calegari_dimitrov_tang_2024_holonomy_bounds/_index|calegari_dimitrov_tang_2024_holonomy_bounds]]
- [[khinchin_continued_fractions/_index|Khinchin (1964): Continued Fractions; the elementary convergent theory five corpus proofs cite (Theorems 2, 8, 9, 12, 13, 17 and 19)]] (claims checked on the page images of the 1964 copy read; no proof verified).
- [[openai_2026_irrationality_exponent_of_pi_is_2/_index|OpenAI (2026): the irrationality exponent of pi is 2, by an interpolation determinant on logarithmic curves; release preprint, Theorem 1.1 claims checked and formally verified by a Lean build; the threshold is stated to be ineffective and nothing is said about log 2 and log 3]]
- [[chudnovsky_2026_irrationality_exponents_logarithmic_numbers/_index|Chudnovsky (2026): irrationality exponents of logarithms; Theorem 11.1 gives mu(log a / log b) <= 3 for multiplicatively independent positive rationals, so mu(log2(3)) <= 3, by a two-torus version of the pi paper's interpolation determinant, with no constant or threshold computed]] (unrefereed arXiv v1; claims checked for Theorem 11.1 and Corollary 11.5; the author's Lean supplement not built).

## Lacunary avoidance

[[peres_schlag_2010_lacunary_sequences/_index|Peres–Schlag]] and
[[dubickas_2006_fractional_parts_lacunary/_index|Dubickas]] construct
multipliers producing avoidance for lacunary sequences under distinct integer
and real frequency hypotheses. Use them to test which arithmetic assumption a
proposed distribution argument needs. A multiplier prescribed by an integer
origin is a different problem from an existential real multiplier.
