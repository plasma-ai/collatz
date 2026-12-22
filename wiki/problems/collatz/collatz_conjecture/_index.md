---
name: problems/collatz/collatz_conjecture
title: "The Collatz conjecture (the 3x+1 problem)"
desc: |
  Every positive integer reaches 1 under C(n) = n/2 for even n and 3n + 1 for
  odd n. No accepted full solution; a pending full-proof preprint is
  unexamined. The Lean-proved reduction L315 separates the cycle and
  divergence problems, alongside established partial results.
tags:
- collatz
- collatz_surveys
- collatz_analytic
status: claimed
claim: proved
created: 2026-10-07T04:31:28Z
updated: 2026-12-20T20:10:44Z
---

# The Collatz conjecture (the 3x+1 problem)

[[problems/collatz/_index|..]]

[[problems/collatz/collatz_conjecture/claims/_index|claims/]]: Claims from outside the project about the Collatz conjecture:
stopping-time and density results, and a pending full-proof preprint.
Each page distinguishes the claimed scope from accepted evidence.

***

**Statement.** Let C(n) = n/2 for even n and C(n) = 3n + 1 for odd n on the
positive integers. For every positive integer n some iterate C^k(n) equals 1.
Equivalently, for the shortcut map T(n) = n/2 for even n and (3n + 1)/2 for odd
n, every positive T-orbit reaches the cycle {1, 2}; the two forms are the same
problem, since T skips the halving that follows every odd step of C.

**Standing.** No accepted full solution. The catalog values `status: claimed`,
`claim: proved` derive from
[[problems/collatz/collatz_conjecture/claims/2025_10_27_cain|Cain's pending
full-proof preprint]], whose primary metadata and abstract have been read but
whose proof is unexamined. These values record a claim, not its acceptance. The
other nineteen claim pages concern partial results. Accepted on refereed
publication:
[[problems/collatz/collatz_conjecture/claims/1976_01_01_terras|Terras 1976, the
natural density of starts whose stopping time is at least k exists for every k
and tends to zero, so almost every start has an iterate below itself]];
[[problems/collatz/collatz_conjecture/claims/1977_07_01_everett|Everett 1977,
the starts with an iterate below themselves have natural density one]];
[[problems/collatz/collatz_conjecture/claims/1988_12_12_krasikov|Krasikov 1989,
at least c x^{3/7} starts up to x reach 1]];
[[problems/collatz/collatz_conjecture/claims/1995_01_01_applegate_lagarias|Applegate–Lagarias
1995, at least c_a x^{0.81} signed starts of size at most x reach each target a
not divisible by 3]];
[[problems/collatz/collatz_conjecture/claims/2002_04_30_krasikov_lagarias|Krasikov–Lagarias
2003, at least x^{0.84} starts up to x reach each positive target not divisible
by 3, for all large x]];
[[problems/collatz/collatz_conjecture/claims/2019_09_08_tao|Tao 2019, almost all
orbits in logarithmic density fall below any threshold tending to infinity]].
Accepted on formalized evidence, the corpus's build and audit of the adapted
Lean proof:
[[problems/collatz/collatz_conjecture/claims/2026_09_05_mazur|Mazur 2026, a
positive natural lower density of starts reach 1 within (523/50) log n ordinary
steps, the theorem the project adapted natively as L715]]. Claimed, unrefereed
preprints, whose Lean developments, where they have one, the corpus has not
built, except Lau's, which it built once outside its own Lean tree:
[[problems/collatz/collatz_conjecture/claims/2026_07_13_allikvere|Allikvere
2026, natural density one of starts fall below any threshold tending to
infinity, within fewer than 12 ln N ordinary steps for large N in its second
version]];
[[problems/collatz/collatz_conjecture/claims/2026_07_21_mazur|Mazur 2026,
natural density one of starts fall below any threshold tending to infinity
within C_Coll log N ordinary steps]];
[[problems/collatz/collatz_conjecture/claims/2026_07_28_muller|Müller 2026,
at least 1.591 · 10^{−6} x^{0.93756} starts up to x reach 1 for every x ≥ 5,
from a feasible point of the Krasikov–Lagarias linear program at level 25]];
[[problems/collatz/collatz_conjecture/claims/2026_08_01_allikvere|Allikvere
2026, at least x^{0.9145} starts up to x reach each positive target not
divisible by 3 for all large x, from the same program at level 20]];
[[problems/collatz/collatz_conjecture/claims/2026_08_14_shaik|Shaik 2026,
natural density one of starts reach a common shortcut and ordinary value below
(log n)^{A_FP} U(n), A_FP ≈ 9.9911, for every U tending to infinity, within
(3/log(4/3)) log n + O(√(log n log log n)) ordinary steps]];
[[problems/collatz/collatz_conjecture/claims/2026_08_29_ni_yang|Ni and Yang
2026, at least x^{0.9294} starts up to x reach each positive target not
divisible by 3 for all large x, from the same program at level 23]];
[[problems/collatz/collatz_conjecture/claims/2026_09_06_mazur|Mazur 2026, the
predecessors of each positive target not divisible by 3 have positive lower
natural density, so the starts that never reach 1 are either none or of positive
lower density]];
[[problems/collatz/collatz_conjecture/claims/2026_09_15_al_jammas_kolpakov_luo|al-Jammas,
Kolpakov and Luo 2026, natural density one of starts fall below any threshold
tending to infinity, with no time bound and, at a fixed threshold N_0, an
exceptional upper density decaying faster than every power of 1/log N_0]];
[[problems/collatz/collatz_conjecture/claims/2026_09_21_shaik|Shaik 2026, a
positive lower density of starts reach 1 within c log x ordinary steps for every
c > 3/log(4/3), with effective constants for every target not divisible by 3]];
[[problems/collatz/collatz_conjecture/claims/2026_09_27_nashida|Nashida 2026, at
most K N_0^{−c'} X starts up to X have an orbit that stays above N_0, for every
X, with c' ≈ 3.5 · 10^{−6} and K ineffective, so natural density one of starts
fall below any threshold tending to infinity]];
[[problems/collatz/collatz_conjecture/claims/2026_09_28_el_jaouhari|El Jaouhari
2026, Applegate–Lagarias Conjecture A: at least c_a x signed starts of size at
most x reach each target a not divisible by 3, for every x at least the absolute
value of a, from Mazur's predecessor density for positive targets and a new
3x − 1 analogue for negative ones]];
[[problems/collatz/collatz_conjecture/claims/2026_10_14_lau|Lau 2026, the starts
reaching 1 within 10.46 log n ordinary steps have lower density at least 1/D_A
with D_A = 2^{2^{2^{163}}}, and every target not divisible by 3 has an effective
constant]]. Applegate–Lagarias 1995 part I, the tree-search paper whose weaker
exponent 0.65 part II supersedes, shares the Applegate–Lagarias page, which
lists both papers. Without a page: the Lagarias surveys and the two annotated
bibliographies, which claim no result; Kurtz–Simon 2007 and Lehtonen 2008,
hardness fences on generalized families that say nothing about the 3x + 1 map
itself; the project's L315 reduction and the kill shells L526, L527, L528 and
L529, its own claim cards named below, none settling the problem. The cycle
exclusions are recorded on the no-nontrivial-cycles problem. A full-proof claim
from outside the project enters as `claimed` or `rejected` only where the corpus
has read it. The conjecture is falsifiable by a single counterexample orbit and
is not known to be decidable; neither note is a claim.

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
divergence shell that the two horns assemble. The kills are open claim cards, never claim pages.
At tier 0, [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]] gives natural density
for the basin of one. By [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]],
an exception would give positive density outside the basin by taking
predecessors of an odd iterate prime to three.
[[theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715
(tier 2) is the project's native adaptation of Mazur's positive-density
logarithmic-time convergence, a kernel proof of its declared statement]]; it
settles a positive-density part of the problem and nothing more.
[[research/g2_divergence/positive_density_constant/_index|The explicit-constant
attack compares bounds for that density constant]]. For every positive
integer $N$, L13795 (tier 0) gives at least $\lfloor N/2^{2^{32}}\rfloor$ odd
starts $x$ in $(N/4,N)$ reaching one in at most $3\ln x/\ln(4/3)$ ordinary
steps. Under its explicit receiver, expansion and counting hypotheses,
[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|L14009]] (tier 0) gives density above $2^{-42608}$ for visits
to one and at least $\lfloor N/2^{42802}\rfloor$ odd starts in
$(N/3,N)$ reaching one within $10.42818\ln x$ ordinary steps and
$3.47606\ln x$ Syracuse steps.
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
positive-density paper]],
[[../library/mazur_2026_positive_lower_density_predecessors/_index|its
predecessor-density companion]] and
[[../library/mazur_2026_natural_density_log_time/_index|the natural-density
paper]], with the refinements of
[[../library/shaik_2026_positive_density_every_rate/_index|Shaik 2026]] and
[[../library/lau_2026_explicit_positive_lower_density/_index|Lau 2026]].
Other natural-density descents:
[[../library/allikvere_2026_almost_bounded_natural_density/_index|Allikvere
2026, below every divergent threshold, with a clock and a fixed-threshold
rate in its second version]],
[[../library/shaik_2026_polylogarithmic_descent_natural_density/_index|Shaik
2026, to polylogarithmic values with centered times]],
[[../library/al_jammas_kolpakov_luo_2026_ternary_residue_mixing/_index|al-Jammas,
Kolpakov and Luo 2026, below every divergent threshold with a fixed-threshold
rate]] and
[[../library/nashida_2026_fixed_barrier_power_saving/_index|Nashida 2026, a
power of the barrier for the natural-density theorem]].
[[../library/el_jaouhari_2026_applegate_lagarias_conjecture_a/_index|El
Jaouhari 2026 carries the predecessor-density theorem to Applegate–Lagarias
Conjecture A]].
Hardness fences on the generalized problem, which say nothing
about the conjecture itself, are recorded on
[[../library/kurtz_simon_2007_generalized_collatz_undecidability/_index|the
Kurtz–Simon card]] and
[[../library/lehtonen_2008_two_undecidable_variants_collatz_problems/_index|the
Lehtonen 2008 card]].
