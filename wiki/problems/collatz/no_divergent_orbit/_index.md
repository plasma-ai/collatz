---
name: problems/collatz/no_divergent_orbit
title: "No divergent orbit of the 3x+1 map"
desc: |
  No positive integer has a shortcut-map orbit tending to infinity. Open; no
  published result settles it, the partial results are claims on the
  conjecture, and L529 with the horns L527 and L528 is the project's shell.
tags:
- collatz
- collatz_stochastic_models
- collatz_analytic
status: open
claim: none
created: 2026-10-07T04:31:28Z
updated: 2026-12-19T21:43:09Z
---

# No divergent orbit of the 3x+1 map

[[problems/collatz/_index|..]]

***

**Statement.** For the shortcut map T(n) = n/2 for even n and (3n + 1)/2 for
odd n, there is no positive integer n with T^k(n) → ∞ as k → ∞. With the
no-nontrivial-cycles problem this is the conjecture: every positive orbit
either enters a cycle or diverges, and the only cycle is to be {1, 2}.

**Standing.** Open. No claim page is recorded, so the frontmatter carries
`status: open`, `claim: none`, the standing zero claims derive. No published
result settles the problem. The stopping-time, density and counting results of
Terras 1976, Everett 1977, Krasikov–Lagarias 2003, Tao 2019 and Mazur 2026
are recorded as partial claims on
[[problems/collatz/collatz_conjecture/_index|the conjecture]]. Only the
counts of starts that reach 1 exclude divergence for the starts they cover:
at least x^{0.84} starts up to x for all sufficiently large x by
Krasikov–Lagarias,
and a positive lower natural density c by Mazur, so the divergent starts have
upper natural density at most 1 − c. Terras's and Everett's iterate below the
start and Tao's orbit minimum below a slowly growing threshold are properties
a divergent orbit can have, so those theorems bound no set of divergent
starts; Tao's Remark 1.4 (p. 3) expects an unbounded orbit to be met by a
positive density of starts.
[[problems/collatz/collatz_conjecture/claims/2026_09_06_mazur|Mazur's
predecessor-density theorem, claimed on the conjecture and unrefereed]],
would make that expectation a theorem: every start that reaches an orbit
value not divisible by 3 shares the orbit's tail, so if one orbit diverged,
the starts whose orbits diverge would have positive lower natural density,
with a constant that is not effective. The stochastic models of
Lagarias–Weiss and Kontorovich–Lagarias predict that no orbit diverges, a
heuristic and not a claim.
[[../library/verger_gaugry_2026_divergent_trajectories_sunits/theorem_1_2|Verger-Gaugry's
2026 note, whose refereeing the corpus has not confirmed]], describes a
divergent orbit without excluding one: if one bound holds for the length of
every run of two or more consecutive odd values in a divergent orbit, then
the primes dividing the value just above each such run's first entry, a
later value of the run or the even value that follows it are infinite in
number. It has no claim page.

## Project claims and leads

The set of divergent starts is invariant, so
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]] gives its natural density.
If one start diverges, take an odd iterate $z$ prime to three.
Such an iterate exists since the odd part of $3x+1$ is prime to three.
Every start visiting $z$ diverges. Taking $e=0$ in
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|the first-visit count of L13795]]
therefore gives density at least $1/(2^{3750000000}z)$.
Both results are tier 0. The bound depends on the witness and
does not settle whether one exists.

[[theory/spine_potential/L529_no_divergent_orbit/_index|L529, the project's
kill shell for this problem, open: no positive T-orbit tends to infinity, the
divergence notion the spine shells share]], equivalent, through the
kernel-proved partition of divergence into the two horns
(`Collatz.L527.h1_iff_not_h2`), to their conjunction, the form in which
[[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315]] uses it:
[[theory/spine_potential/L527_g1_tower_kill/_index|L527, the tower horn: no
divergent orbit has its checkpoint depths tending to infinity along
present-dominated times]] and
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528, the
bounded-depth horn: no divergent orbit has a bounded-depth present-dominated
subsequence]]. All three are claim cards, never claim pages.
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980, proved
at tier 0, is a necessary condition on any divergent orbit: at most
9.03 V^{1-eta*} of its values lie at or below V, with
eta* = 1 - H(log_3 2) = 0.0500444..., so its running maximum outgrows
((T+1)/10)^{20/19}]]; it constrains a divergent orbit and excludes none. The
[[research/g2_divergence/occupation_exponent_l980/_index|occupation-exponent
page]] holds the sketch toward a larger exponent.
[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|L13503,
proved at tier 1 conditionally on a published Subspace theorem, is a
necessary condition of the same kind: for large X a divergent orbit does not
spend about sqrt(X) consecutive odd steps almost wholly in separated bands
[L, 4L) below X]]; it too excludes no orbit, and its threshold is not
effective, so it says nothing at any explicit size.
[[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504, proved
at tier 1 on the same theorem and an exact finite count, gives the same
condition for bands [L, 5L)]], with the same limits.
[[research/frontiers|The frontiers page's G1 and G2 prime sections]] map the
approaches and obstructions, and the research areas
[[research/g1_tower/_index|g1_tower]] and
[[research/g2_divergence/_index|g2_divergence]] hold the attacks.

## Sources

[[../library/terras_1976_stopping_time_problem/_index|Terras 1976]],
[[../library/everett_1977_iteration/_index|Everett 1977]],
[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/_index|Krasikov–Lagarias
2003]], [[../library/tao_2019_almost_all_orbits/_index|Tao 2019]],
[[../library/mazur_2026_positive_density_log_time/_index|Mazur 2026]] and
[[../library/mazur_2026_positive_lower_density_predecessors/_index|its
predecessor-density companion]] are the partial results; [[../library/lagarias_weiss_1992_stochastic_models/_index|Lagarias–Weiss
1992]] and
[[../library/kontorovich_lagarias_2009_stochastic_models/_index|Kontorovich–Lagarias
2009]] are the stochastic models, collected on
[[../library/collatz_stochastic_models|the stochastic-models shelf]].
[[../library/verger_gaugry_2026_divergent_trajectories_sunits/_index|Verger-Gaugry
2026]] is a conditional description of a divergent orbit's wave-minima; its
card records why its journal venue's refereeing is unconfirmed.
