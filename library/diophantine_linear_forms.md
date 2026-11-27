---
name: diophantine_linear_forms
desc: |
  Linear forms in logarithms: Evertse's textbook chapter (Baker's theorem with
  explicit bounds), Wu's explicit independence measures for logarithms of
  small primes (the printed source of Rhin's H^(-13.3) measure), Waldschmidt's
  lecture notes, the Simons-de Weger m-cycles application, a p-adic lower
  bound (Palojarvi-Seppala), and Yamada's refinement of Laurent's
  two-logarithm bound; Laurent 2008 itself is reference-only.
tags: []
sources: []
created: 2026-07-23T19:53:05Z
updated: 2026-11-25T05:30:46Z
---

# diophantine_linear_forms

***

[[matveev_2000_linear_forms/_index|Matveev's explicit linear-forms
paper]] provides an additional foundational reference; its card is claims
checked for Theorems 2.1–2.2 and Corollary 2.3 (printed page 1219), proofs
unread. Compare exact parameter dependence with the
specialized bounds below. For an application, state the algebraic numbers,
logarithm choices, nonvanishing, degrees, heights, and coefficient bounds.
The research question is often whether orbit structure improves those inputs,
rather than merely changing the numerical constant.

[[schinzel_1967_two_theorems_gelfond/_index|Schinzel's Gelfond estimates
and applications]] offer historical ordinary and p-adic logarithmic machinery;
the card locates its applications while leaving the technical constants unread.
[[stewart_1975_greatest_prime_factor/theorem_2|Stewart's prime-factor
theorem]] is one example of logarithmic estimates feeding a concrete
divisibility conclusion. Its prime-index hypotheses and fixed bases must be
matched in any proposed application. [[stewart_1980_two_bases/_index|Stewart's two-base digit
theorem]] is the effective digit-rigidity statement the corpus compares
against; its doubly logarithmic strength is recorded where it is cited.

## Source catalog

Sources in this subject are cataloged individually:

- [[evertse_2014_linear_forms_logarithms/_index|evertse_2014_linear_forms_logarithms]]
- [[evertse_2023_linear_forms_logarithms/_index|evertse_2023_linear_forms_logarithms]]
- [[wu_2003_linear_independence_logs/_index|wu_2003_linear_independence_logs]]
- [[palojarvi_seppala_2022_padic_linear_form/_index|palojarvi_seppala_2022_padic_linear_form]]
- [[yamada_2025_argument_algebraic_power/_index|yamada_2025_argument_algebraic_power]]
- [[wu_2000_linear_independence_thesis/_index|wu_2000_linear_independence_thesis]]
- [[waldschmidt_2016_linear_independence_logs/_index|waldschmidt_2016_linear_independence_logs]]
- [[simons_de_weger_2010_mcycles_bounds/_index|simons_de_weger_2010_mcycles_bounds]]
- [[rhin_1987_pade_effective_measures/_index|rhin_1987_pade_effective_measures]]
- [[zudilin_2004_arxiv_rhin/_index|Zudilin (2004): an essay on irrationality measures of π and other logarithms; Section 3.4 prints Rhin's polynomial H_n(z) and Theorem 3 "after Rhin", μ(γ) < 8.616 on Q log 2 + Q log 3, the digit-level cross-check of L328's source ledger]] (both arXiv versions read; claims checked; no proof verified).
- [[bugeaud_laurent_1996_padic_distance_powers/_index|bugeaud_laurent_1996_padic_distance_powers]]
- [[yu_1989_linear_forms_padic_logarithms/_index|Yu (1989): Theorem 1 bounds ord_P(α_1^{b_1} ⋯ α_n^{b_n} − 1) under the Kummer and coefficient conditions with the constant table C_1(p, n), the print behind de Weger's Lemma 2.6]] (claims checked; proofs not verified).
- [[yu_2007_padic_logarithmic_forms_iii/_index|Yu (2007): p-adic logarithmic forms and group varieties III, named on three routes; the Main Theorem (1.17), its two consequences and Theorems 1–4 read clause by clause (pages 190–194), the rational form the dlog trichotomy route uses being the first consequence (page 190), not the Main Theorem]] (claims checked; proofs unread; publisher's PDF read).
- [[yu_1999_padic_logarithmic_forms_ii/_index|Yu (1999): p-adic logarithmic forms and group varieties II, the second paper of the series, named only as a series member]] (claims checked; no proof read; journal PDF held).
- [[yu_1998_padic_logarithmic_forms_i/_index|Yu (1998): p-adic logarithmic forms and group varieties I, the first paper of the series; Theorem 1 (page 31) bounds ord_𝔭(α_1^{b_1} ⋯ α_n^{b_n} − 1) by C(n, d, 𝔭) h′(α_1) ⋯ h′(α_n) log B with the explicit constant (1.10) under the hypotheses (1.2), (1.8), (1.9) and Ξ ≠ 0 the card records, and Theorem 2 is the δ-form; named only as a series member]] (claims checked; proofs unread; publisher's PDF read).
- [[chim_2025_jnt/_index|Chim (2025): explicit lower bounds for linear forms in two p-adic logarithms, read by one lead from the abstract as a per-prime cap v_p(2^A − 3^K) ≤ C(p) log max(A, K) and named as the log B sharpening of Bugeaud–Laurent's constants]] (claims checked: Theorem 2.1, pages 298–299; publisher's open-access PDF read; no consumer cites a numbered statement).
- [[pink_ziegler_2018_monatsh/_index|Pink–Ziegler (2018): effective bounds for u_n + u_m = w p_1^{z_1} ⋯ p_s^{z_s} in a binary recurrence; the dlog trichotomy route consumes display (8) and Theorem 2, a quotation of Bugeaud–Laurent's Corollary 1]] (claims checked in the arXiv preprint only; journal numbering unverified; proofs not verified).
- [[bennett_2001_pillai_exponential_equations/_index|bennett_2001_pillai_exponential_equations]]
- [[mignotte_voutier_2022_three_logs_kit/_index|mignotte_voutier_2022_three_logs_kit]]
- [[laurent_2008_two_logs_interpolation_ii/_index|laurent_2008_two_logs_interpolation_ii]]
- [[stewart_1980_two_bases/_index|stewart_1980_two_bases]]
- [[chudnovsky_2026_linear_forms_logarithms_rationals/_index|Chudnovsky (2026): the lower bound C H^(-n-eps) on the absolute value of every nonzero integer linear form h_0 + h_1 log a_1 + ... + h_n log a_n in logarithms of positive rationals without a power relation, the best possible exponent, with C stated not effective; at n = 2 an ineffective counterpart of Rhin's measure]] (unrefereed arXiv v1; claims checked for Theorem 1.1 and Corollary 1.2; the author's Lean proof not built).
