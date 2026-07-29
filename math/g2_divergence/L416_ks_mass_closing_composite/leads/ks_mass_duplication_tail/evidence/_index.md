---
name: g2_divergence/L416_ks_mass_closing_composite/leads/ks_mass_duplication_tail/evidence
desc: |
  Machine evidence for the regular-variation floor and the capacity
  pinch: exact rational/interval certificates for the RV floor
  samples, the smooth normalized counterexample coefficient, the
  lumpy witness, the mod-3 escape on both gates, universal maxitive
  vacuity, the 4/3 level-growth measurement, and the clause-(6)
  feasibility theorem's antichain certificates.
tags: []
sources: []
created: 2026-07-29T15:45:00Z
updated: 2026-07-29T15:44:27Z
---

# g2_divergence/L416_ks_mass_closing_composite/leads/ks_mass_duplication_tail/evidence

[[g2_divergence/L416_ks_mass_closing_composite/leads/ks_mass_duplication_tail/_index|..]]

[[g2_divergence/L416_ks_mass_closing_composite/leads/ks_mass_duplication_tail/evidence/feasibility_check.py|feasibility_check.py]]:
The clause-(6) feasibility theorem's finite certificates -- DP/antichain
cross-validation, the exact construction at three lambda values, three
extracted violating antichains.

[[g2_divergence/L416_ks_mass_closing_composite/leads/ks_mass_duplication_tail/evidence/main.py|main.py]]:
Driver for the three exact suites below — exit 0 = every certificate stands;
writes `output/results.json` (and `output/rv_results.json` from the first
suite).

[[g2_divergence/L416_ks_mass_closing_composite/leads/ks_mass_duplication_tail/evidence/rv_check.py|rv_check.py]]:
The regularly-varying floor samples, the smooth normalized counterexample
coefficient, the lumpy witness, and the level-20 gated-tree toy; writes
`output/rv_results.json`.

[[g2_divergence/L416_ks_mass_closing_composite/leads/ks_mass_duplication_tail/evidence/sharpness_check.py|sharpness_check.py]]:
The mod-3 escape on both gates, its clause-(6) failure, universal maxitive
vacuity, the 4/3 level growth, the lambda < 2^theta arithmetic.

***

Three suites, each standard-library-only with every deciding comparison an
exact `Fraction`/integer comparison (logarithms by range-reduced atanh series
with proved tails, square roots by dyadic brackets, trigonometric
coefficients by rational Taylor remainders):

- `rv_check.py` — the regularly-varying floor: gated factors `R_w > 2` for
  `L = (log x)^{-a}`, `a ∈ {2,3}`, at gated `x = 10^k+1`, `k = 3..12`;
  `R_w < 2` on a non-summable `0 < rho < 1` sample and `R_w → F(rho) > 2` at
  `rho > 1`; the smooth normalized counterexample's coefficient certificate
  `|H|/2 > C` (so the oscillatory-delta weight crosses both sides of 2); the
  lumpy step witness's exact `R_w = 1.9533623761… < 2` at its `n = 8` scale;
  and the level-20 gated-tree toy with its candidate-gauge verdicts.
- `sharpness_check.py` — the mod-3 residue-modulated escape
  `w(n) = h(n mod 3) n^{-41/40}`: the per-class exact certificate at
  `lambda = 9/5` for `n ≥ 9` (sharp — the sweep finds exactly `n ∈ {5, 8}`
  failing), `19/10` for all `n ≥ 2`, and the mirrored twin-gate construction
  with the identical certificate; the witness's clause-(6) failure per level;
  universal maxitive vacuity as an algebraic identity; the root-anchored
  path tree's level growth converging to `4/3` (below every `2^theta` the
  card carries); and the `lambda < 2^theta` arithmetic. The theta convention
  is pinned in the docstring: `Theta_eps(j) ~ 0.6637 j` is the window
  threshold, never a counting exponent.
- `feasibility_check.py` — the clause-(6) feasibility theorem's finite
  certificates: the DP `S(u) = max(1, sum_{Ch_P} S / 2^theta)` equals the
  brute-force antichain supremum on 300/300 random trees (exact equality);
  the sufficiency construction verifies `(SD_lambda)` and `(6)` exactly at
  `lambda ∈ {11/10, 3/2, 19/10}` on feasible families (lambda-irrelevance
  exhibited); and three extracted violating antichains — the full binary
  tree at `theta = log_2(3/2)`, the levels-vs-antichains strictness witness
  (level counts compliant, antichain mass `316/243 > 1`), and the congruence
  proxy `Theta(j) = ceil(0.6637 j)` (46-node antichain of mass
  `5344744/4782969 > 1` at depth 14, while its level counts meet the target
  with room).

Finite checks support only their stated scales; the analytic statements are
proved in the parent card's prose. Deterministic, no floating-point
decisions, minutes at full scale.
