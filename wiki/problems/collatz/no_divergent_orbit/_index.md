---
name: problems/collatz/no_divergent_orbit
title: "No divergent orbit of the 3x+1 map"
desc: |
  No positive integer has a shortcut-map orbit tending to infinity. Open; no
  published result settles it, the density results are partial claims on the
  conjecture, and L529 with the horns L527 and L528 is the project's shell.
tags:
- collatz
- collatz_stochastic_models
- collatz_analytic
status: open
claim: none
created: 2026-10-07T04:31:28Z
updated: 2026-10-07T02:27:27Z
---

# No divergent orbit of the 3x+1 map

[[problems/collatz/_index|..]]

***

**Statement.** For the shortcut map T(n) = n/2 for even n and (3n + 1)/2 for
odd n, there is no positive integer n with T^k(n) → ∞ as k → ∞. With the
no-nontrivial-cycles problem this is the conjecture: every positive orbit
either enters a cycle or diverges, and the only cycle is to be {1, 2}.

**Standing.** Open. No claim page is recorded, so the frontmatter carries
the provisional values `status: open`, `claim: none`. No published result
settles the problem or any infinite family of its instances; the stopping-time
and density results of Terras 1976, Everett 1977, Krasikov–Lagarias 2003, Tao
2019 and Mazur 2026 bound how many starts could diverge, in density, and are
recorded as partial claims on
[[problems/collatz/collatz_conjecture/_index|the conjecture]], since each
excludes cycles and divergence together for the starts it covers. The
stochastic models of Lagarias–Weiss and Kontorovich–Lagarias predict that no
orbit diverges, a heuristic and not a claim.

## Project claims and leads

[[theory/spine_potential/L529_no_divergent_orbit/_index|L529, the project's
kill shell for this problem, open: no positive T-orbit tends to infinity, the
divergence notion the spine shells share]], equivalent by
[[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315]] to the
conjunction of the two horns,
[[theory/spine_potential/L527_g1_tower_kill/_index|L527, the tower horn: no
divergent orbit has its checkpoint depths tending to infinity along
present-dominated times]] and
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528, the
bounded-depth horn: no divergent orbit has a bounded-depth present-dominated
subsequence]]. All three are claim cards, never claim pages.
[[research/frontiers|The frontiers page's G1 and G2 prime sections]] map the
approaches and obstructions, and the research areas
[[research/g1_tower/_index|g1_tower]] and
[[research/g2_divergence/_index|g2_divergence]] hold the attacks.

## Sources

[[../library/terras_1976_stopping_time_problem/_index|Terras 1976]],
[[../library/everett_1977_iteration/_index|Everett 1977]],
[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/_index|Krasikov–Lagarias
2003]], [[../library/tao_2019_almost_all_orbits/_index|Tao 2019]] and
[[../library/mazur_2026_positive_density_log_time/_index|Mazur 2026]] are the
density results; [[../library/lagarias_weiss_1992_stochastic_models/_index|Lagarias–Weiss
1992]] and
[[../library/kontorovich_lagarias_2009_stochastic_models/_index|Kontorovich–Lagarias
2009]] are the stochastic models, collected on
[[../library/collatz_stochastic_models|the stochastic-models shelf]].
