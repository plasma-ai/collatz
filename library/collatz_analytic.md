---
name: collatz_analytic
desc: |
  Analytic reformulations of the 3x+1 problem: inverse-orbit generating
  functions and their natural boundaries (Bell-Lagarias, with the
  Bell-Miles-Ward Polya-Carlson dichotomy shelved beside it), the
  transfer-operator/functional-analysis reading of cycles and divergence
  (Neklyudov), the density-bounds line (Applegate-Lagarias I/II to the
  Krasikov-Lagarias x^0.84), Tao's almost-all-orbits log-density theorem, and
  the Bernstein/Bernstein-Lagarias 2-adic conjugacy pair.
tags: []
sources: []
created: 2026-07-23T19:53:05Z
updated: 2026-12-05T07:11:38Z
---

# collatz_analytic

***

Three interfaces deserve separate treatment: inverse-tree counts,
forward-orbit encodings, and ensemble estimates. Add
[[applegate_lagarias_1995_tree_distribution/_index|tree distributions]]
to the difference-inequality line, retaining the distinction between an average
and a bound for each root.
[[lagarias_soundararajan_2006_benford/_index|Benford's law for iterates]]
illustrates a finite-horizon ensemble conclusion. The
[[reading_routes|reading routes]] connect generating-function questions
to Mahler rigidity: first construct the relevant equation and coefficient
bounds, then ask whether an analytic theorem forces the desired orbit property.

## Source catalog

Sources in this subject are cataloged individually:

- [[bell_lagarias_2014_genfun_natural_boundaries/_index|bell_lagarias_2014_genfun_natural_boundaries]]
- [[neklyudov_2021_functional_analysis_collatz/_index|neklyudov_2021_functional_analysis_collatz]]
- [[berg_meinardus_1994_functional_equations/_index|Berg–Meinardus (1994): forward-orbit generating functions of the shortened map (display (14)) and the linear functional equations equivalent to the Collatz conjecture (Theorems 2–5, Conjectures 1–3); the source L172's generating-function series, L699's operator classification and the L315 and L269 leads name]] (claims checked; no proof read).
- [[berg_meinardus_1995_collatz_functional_equations/_index|Berg–Meinardus (1995): a report on the 1994 paper with new material: every entire solution of the functional equation (18) is constant (Theorem 3), an operator T for its odd-branch term (page 15), and formulas for the iterate series f_m; the paper the L269 Neklyudov audit lead and the L315 lead name as the follow-up]] (read whole, claims checked; the two equivalences with the conjecture are stated there without proof).
- [[krasikov_lagarias_2003_bounds_difference_inequalities/_index|krasikov_lagarias_2003_bounds_difference_inequalities]]
- [[bernstein_1994_noniterative_2adic/_index|bernstein_1994_noniterative_2adic]]
- [[bernstein_lagarias_1996_conjugacy_map/_index|bernstein_lagarias_1996_conjugacy_map]]
- [[lopez_stoll_2021_divergent_rational_orbits/_index|López–Stoll (2021, unrefereed arXiv v1): Theorem 1 asserts that a divergent Q_odd trajectory has liminf h/ℓ = ln 2/ln 3, argued through the real-evaluated conjugacy series Φ_R over Sturmian words]] (claims checked; the corpus audits the proof and consumes nothing; no proof verified).
- [[tao_2019_almost_all_orbits/_index|tao_2019_almost_all_orbits]]
- [[bell_miles_ward_2013_polya_carlson_dichotomy/_index|bell_miles_ward_2013_polya_carlson_dichotomy]]
- [[applegate_lagarias_1995_density_bounds_1/_index|applegate_lagarias_1995_density_bounds_1]]
- [[applegate_lagarias_1995_density_bounds_2/_index|applegate_lagarias_1995_density_bounds_2]]
- [[krasikov_1989_how_many_numbers/_index|Krasikov (1989): the count θ(x) of integers up to x whose shortcut-map trajectory reaches 1 exceeds c_2 x^{3/7} (Theorem 1), from the mod-9 split of the inverse map with U_1–U_4 and the system (2.4)–(2.5) of Lemma 4; the ancestor of the Applegate–Lagarias II and Krasikov–Lagarias 2003 inequalities and the published home of L563's mod-9 trichotomy]] (claims checked; proofs unread).
- [[wirsching_1996_predecessor_sets_combinatorial_structure/_index|Wirsching (1996): the combinatorial structure of 3n + 1 predecessor sets through admissible and small sequences, with a money-changing lower bound for predecessor counts (Theorem 2.4) and an averaging heuristics; the Discrete Math. 148 check L564's walk_prior_art_docket lead owes]] (claims checked; proofs not verified; publisher's PDF read).

## Analytic foundations

[[flajolet_sedgewick_2009_analytic_combinatorics/_index|Flajolet–Sedgewick]]
provides a reading map for combinatorial constructions, generating functions,
and coefficient asymptotics. A transfer theorem becomes useful after proving
the orbit-related series has the required analytic continuation and singular
behavior. The source card is an orientation record, not a checked theorem
import. [[probability|Probability foundations]] connect finite-state
models and deviation estimates to the stochastic literature.
