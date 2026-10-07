---
name: problems/collatz/collatz_conjecture
title: "The Collatz conjecture (the 3x+1 problem)"
desc: |
  Every positive integer reaches 1 under C(n) = n/2 for even n and 3n + 1 for
  odd n. Open; the Lean-proved reduction L315 splits it into the no-cycle and
  no-divergence problems, and the literature's partial results are its claims.
tags:
- collatz
- collatz_surveys
- collatz_analytic
status: open
claim: none
created: 2026-10-07T04:31:28Z
updated: 2026-10-07T02:27:27Z
---

# The Collatz conjecture (the 3x+1 problem)

[[problems/collatz/_index|..]]

***

**Statement.** Let C(n) = n/2 for even n and C(n) = 3n + 1 for odd n on the
positive integers. For every positive integer n some iterate C^k(n) equals 1.
Equivalently, for the shortcut map T(n) = n/2 for even n and (3n + 1)/2 for odd
n, every positive T-orbit reaches the cycle {1, 2}; the two forms are the same
problem, since T skips the halving that follows every odd step of C.

**Standing.** Open. No claim page is recorded, so the frontmatter carries
the provisional values `status: open`, `claim: none`. Claim pages for the literature would record the literature's partial results, each `partial` and `accepted` where
refereed: Terras 1976 and Everett 1977 (almost every start has a finite
stopping time), Applegate–Lagarias 1995 and Krasikov–Lagarias 2003 (lower
bounds on the number of starts below x that reach 1), Tao 2019 (almost all
orbits attain almost bounded values, in logarithmic density), Mazur 2026
(positive natural density of starts reaching 1 within (523/50) log n steps,
the result the project adapted natively as L715), and the cycle exclusions
recorded on the no-nontrivial-cycles problem; a full-proof claim from outside
the project enters as `claimed` or `rejected` only where the corpus has read
it. The conjecture is falsifiable by a single counterexample orbit and is not
known to be decidable; neither note is a claim.

## Project claims and leads

[[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315, the
project's Lean-proved reduction (tier 2): every positive C-orbit reaches 1 if
and only if the three kills hold, no nontrivial T-cycle (L526), no tower-horn
divergence (L527) and no bounded-depth-horn divergence (L528)]]; the two weak
forms it separates are tracked as
[[problems/collatz/no_nontrivial_cycles/_index|the no-nontrivial-cycles
problem]] and
[[problems/collatz/no_divergent_orbit/_index|the no-divergent-orbit problem]],
with [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]] as the
divergence shell that the two horns assemble. The project's only theorem on
the conjecture itself is the reduction; the kills are open claim cards, never
claim pages.
[[theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715
(tier 2) is the project's native adaptation of Mazur's positive-density
logarithmic-time convergence, a kernel proof of its declared statement]]; it
settles a positive-density part of the problem and nothing more.
[[research/frontiers|The research frontiers page maps the three open kills,
their held reductions, approaches and obstructions]], and
[[research/wall/_index|the wall collection records the methods that cannot
decide the conjecture]].

## Sources

Surveys: [[../library/lagarias_1985_generalizations/_index|Lagarias 1985]] and
[[../library/lagarias_2010_overview/_index|Lagarias 2010]], with the annotated
bibliographies [[../library/lagarias_2003_annotated_bibliography_1/_index|part
1]] and [[../library/lagarias_2006_annotated_bibliography_2/_index|part 2]].
Partial results: [[../library/terras_1976_stopping_time_problem/_index|Terras
1976]], [[../library/everett_1977_iteration/_index|Everett 1977]],
[[../library/applegate_lagarias_1995_density_bounds_1/_index|Applegate–Lagarias
1995, part I]] and
[[../library/applegate_lagarias_1995_density_bounds_2/_index|part II]],
[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/_index|Krasikov–Lagarias
2003]], [[../library/tao_2019_almost_all_orbits/_index|Tao 2019]],
[[../library/mazur_2026_positive_density_log_time/_index|Mazur 2026, the
positive-density paper]] and
[[../library/mazur_2026_natural_density_log_time/_index|its natural-density
companion]]. Hardness fences on the generalized problem, which say nothing
about the conjecture itself, are recorded on
[[../library/kurtz_simon_2007_generalized_collatz_undecidability/_index|the
Kurtz–Simon card]] and
[[../library/lehtonen_2008_two_undecidable_variants_collatz_problems/_index|the
Lehtonen 2008 card]].
