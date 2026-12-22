---
name: collatz
desc: |
  Source interfaces for the 3x+1 problem: map conventions, established
  conclusions, arithmetic bridge questions, and guides to thematic reading.
tags: []
sources: []
created: 2026-07-23T19:53:05Z
updated: 2026-12-21T20:57:18Z
---

# collatz

***

The 3x+1 literature supplies exact encodings, density theorems, arithmetic
restrictions, computational methods, and alternative formulations. This guide
identifies what an import establishes and the additional bridge an attack could
try to build. The [[reading_routes|reading routes]] connect these
interfaces to longer chains of sources. These are research suggestions, not new
theorems or an exhaustive judgment of what the literature can achieve.

## Maps and conventions

The charter map C sends even n to n/2 and odd n to 3n+1. The shortcut map T
sends even n to n/2 and odd n to (3n+1)/2. The Syracuse map Syr sends an odd
positive n to (3n+1)/2^v, with v the exact 2-adic valuation of 3n+1.
Reaching 1 transfers between these conventions; step counts, stopping times,
cycle lengths, and block counts need explicit translation. The corpus records
cycle transport in [[../wiki/theory/g0_cycles/L1_cycle_bijection/_index|L1]] and
parity-word algebra in
[[../wiki/theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]] and
[[../wiki/theory/g0_cycles/L6_cycle_algebra_package/_index|L6]]. Preserve the source's
domain too: positive integers, odd-denominator rationals, and 2-adic integers
support different conclusions.

## Source interfaces and bridge questions

**The largest atoms.**
[[pratiher_2016_residue_automata/conjecture_4_8|Pratiher's Conjecture 4.8]]
in version 9 asks for the unique mode at every depth and a
limiting comparison with the second atom. This concerns the
stationary Syracuse law modulo powers of three. To draw a
conclusion about any given orbit one must also control which
residues it samples.

**Density and stopping.**
[[terras_1976_stopping_time_problem/_index|Terras]],
[[everett_1977_iteration/_index|Everett]],
[[korec_1994_density_estimate/_index|Korec]], and
[[tao_2019_almost_all_orbits/_index|Tao]] give progressively different
almost-all statements; natural density, logarithmic density, finite descent,
and almost-boundedness must remain distinct.
[[mazur_2026_natural_density_log_time/theorem_1_1|Mazur's natural-density theorem]]
(claims checked; proof not verified) strengthens Tao's almost-boundedness to
natural density one with one clock for every threshold tending to infinity,
m <= C_Coll log N raw steps with C_Coll = 1509503/(5000 log 2) < 436; it is
still descent below a growing threshold, not arrival at 1, and is a different
paper from the positive-density theorem below.
[[allikvere_2026_almost_bounded_natural_density/theorem_1_2|Allikvere's
Theorem 1.2]] (claims checked; proof not verified), posted on July 13, 2026,
states the same density-one conclusion with no clock; the preprint's
version 2 adds
[[allikvere_2026_almost_bounded_natural_density/corollary_1_4|Corollary
1.4]], one clock for every threshold, m <= (3/ln(4/3) + 1/ln 2) ln N +
O((ln N)^{0.8}) raw steps, below 12 ln N for large N, and
[[allikvere_2026_almost_bounded_natural_density/theorem_1_3|Theorem 1.3]],
which bounds the odd starts up to x with no Syracuse iterate at most N_0
within ln N/ln(4/3) + C_K (ln(N + 2))^{0.8} steps by
C_0((log N_0)^{−1/29} + x^{−1/2000}) x.
Three later preprints give other natural-density descents (each claims
checked; proof not verified).
[[shaik_2026_polylogarithmic_descent_natural_density/theorem_1_1|Shaik's
Theorem 1.1]] reaches only the polylogarithmic targets (log n)^{A_FP} U(n),
A_FP ≈ 9.9911, U tending to infinity, but with both times two-sided, the
ordinary one (3/log(4/3)) log n + O(√(log n log log n)), a value shared by the
shortcut and ordinary orbits, and a prescribed relative height.
[[al_jammas_kolpakov_luo_2026_ternary_residue_mixing/theorem_1_1|Al-Jammas,
Kolpakov and Luo's Theorem 1.1]] reaches every threshold tending to infinity
with no clock, and for a fixed threshold N_0 bounds the exceptional upper
density by O_A((log N_0)^{−A}) for every A > 0.
[[nashida_2026_fixed_barrier_power_saving/theorem_1_1|Nashida's Theorem
1.1]] bounds the starts up to X whose orbit stays above N_0 by
K N_0^{−c'} X for every X, c' ≈ 3.5 · 10^{−6}: a power of the barrier where
Mazur's timed bound has a power of log N_0, but with no clock and an
ineffective K.
[[mazur_2026_positive_density_log_time/theorem_1_1|Mazur's Theorem 1.1]]
instead gives explicit positive constants c and X0 such that, for every integer
X >= X0, at least cX positive starts n < X reach 1 within (523/50) log n
ordinary C steps. Here log is natural; the conclusion is positive lower natural
density, not density one or existence of the natural density. This imported
statement is claims checked; its
[[mazur_2026_positive_density_log_time/_index|source card]] records the
separate formalization standing.
[[mazur_2026_positive_lower_density_predecessors/theorem_1_1|Mazur's
predecessor-density theorem]] (claims checked; proof not verified) carries
the target 1 to every positive target a with 3 ∤ a: at least c_a X positive
starts below every large X reach a, with c_a and the cutoff depending on a
and not effective, and no clock.
Two later preprints sharpen these constants (each claims checked; proof not
verified). [[lau_2026_explicit_positive_lower_density/corollary_1_2|Lau's
Corollary 1.2]], produced and formalized in Lean with AxiomProver, keeps the
clock 10.46 log n and gives the explicit density 1/D_A,
D_A = 2^(2^(2^163)), and
[[lau_2026_explicit_positive_lower_density/theorem_1_3|its Theorem 1.3]]
makes the predecessor density effective for every target t with 3 ∤ t,
cycle members included, at t^(−25/11)/D_A.
[[shaik_2026_positive_density_every_rate/theorem_i_1|Shaik's Theorem I.1]]
lowers the clock to every c > 3/log(4/3) ≈ 10.428, the typical ordinary
stopping time per log n, with one density constant for all such c.
[[el_jaouhari_2026_applegate_lagarias_conjecture_a/theorem_a|El Jaouhari's
Theorem A]] (claims checked; proof not verified) carries the
predecessor-density theorem to Applegate and Lagarias's signed count and,
through a 3x − 1 analogue, to negative targets, claiming their Conjecture A
with ineffective constants.

These conclusions alone do not exclude a nonempty set of nonconvergent starts,
but by [[mazur_2026_positive_lower_density_predecessors/corollary_1_2|the
predecessor-density corollary]] such a set would have positive lower natural
density.
A useful next question is whether the remaining starts obey an arithmetic
restriction, covering relation, or recurrence principle that combines with
these estimates or reaches the favorable set. Corpus obstructions in
[[../wiki/theory/g2_divergence/_index|g2_divergence]] concern their stated input classes,
not every possible strengthening of probabilistic methods.

**Sufficient sets.**
[[korec_znam_1987_note_3x1/_index|Korec–Znám]] prove that the
residue class a mod p^n is sufficient for every odd prime p with 2 a
primitive root modulo p^2, every a not divisible by p and every n >= 1
(card claims checked);
[[monks_2006_ap_sufficiency/_index|Monks]] proves that every
nonconstant arithmetic progression (printed with A, B nonnegative integers
and B nonzero; the card records the zero-start caveat) is sufficient, with
separate cycle and divergence corollaries (card claims checked), so an
argument may choose any one progression with A >= 1 and B >= 1. These are
orbit-merging theorems: they let an argument choose its domain, and they
say nothing about how the chosen starts behave. A bridge question is which
progression makes a given instrument's carry arithmetic cleanest.

**Cycles and Diophantine analysis.**
[[lagarias_1990_rational_cycles/_index|Rational cycles]] expose the
integrality condition on a parity-word numerator and a difference of powers;
[[bohm_sontacchi_1978_cycles_given_length/proposition_5|Böhm–Sontacchi's criterion]] is the classical integer
form of that condition.
[[brox_2000_cycles_few_descents/_index|Brox]] gives finiteness in a
restricted descent regime, while
[[simons_de_weger_2010_mcycles_bounds/_index|Simons–de Weger]] and
[[hercher_2023_no_mcycles_91/_index|Hercher]] exclude specified block
ranges. They do not supply uniform exclusion of every cycle shape. Promising
bridge questions ask whether divisibility, height, or word structure controls
the growing parameters in these estimates. See
[[diophantine_s_unit|S-unit methods]] and
[[../wiki/theory/g0_cycles/_index|the cycle chapter]] for the respective hypotheses
and corpus targets.

**2-adic and symbolic dynamics.**
[[bernstein_lagarias_1996_conjugacy_map/_index|The conjugacy map]],
[[monks_yazinski_2004_autoconjugacy/_index|autoconjugacy]], and
[[kraft_monks_2010_shift_endomorphisms/_index|shift endomorphisms]]
provide exact transformations that can expose arithmetic origin questions.
[[matthews_watts_1984_generalized_syracuse/_index|Haar-frequency
results]] describe generic behavior in their profinite domain. Integers form a
Haar-null subset, so a measure-one conclusion needs an additional argument to
control them individually. The useful task is to characterize integer origins
under these transformations or construct an invariant with arithmetic content;
Haar theory itself remains a source of tools and comparison models.

**Number rings and lattices.**
[[kionke_2017_higher_dimensional_collatz/_index|Kionke]] develops geometric
regions of divergent orbits for residue-class affine maps on lattices.
His [[kionke_2017_higher_dimensional_collatz/proposition_3|explicit family]]
has density-one finite stopping time and lower divergent density arbitrarily
close to one (claims checked; proofs not verified). This supplies a concrete
comparison when separating typical descent from global orbit behavior.
Transferring a conclusion to ordinary Collatz requires matching the map and
the additional arithmetic hypotheses, including the dimension.

[[siegel_2026_hydra_map_numen_formalisms/_index|Siegel's Hydra preprint]]
allows ideal-indexed affine branches with general rational-linear parts.
Its digest flags a conflict between Definitions 5.3 and 5.4, exposed by
the shortened Collatz example. The paper is retained for context; its
later analytic results remain unverified and are not used by corpus claims.

**Analytic encodings.**
[[bell_lagarias_2014_genfun_natural_boundaries/_index|Generating
functions]] and
[[neklyudov_2021_functional_analysis_collatz/_index|functional analysis]]
translate orbit questions into analytic ones. To use an equivalence, identify
a property of the specific function or operator that can be proved with added
analytic structure. [[reading_routes|The Mahler route]] asks whether
an orbit-related series satisfies a genuine functional equation, with the
necessary coefficient field and regularity; a suggestive resemblance is not
such an equation. Corpus generating-function claims and convention-sensitive
[[berg_meinardus_1994_functional_equations/_index|Berg–Meinardus]] attribution are in
[[../wiki/theory/g2_divergence/_index|g2_divergence]].

**Inverse trees and algebraic relaxations.**
[[krasikov_lagarias_2003_bounds_difference_inequalities/_index|Difference
inequalities]] yield quantitative lower counts; the
[[applegate_lagarias_1995_tree_distribution/_index|tree distribution]]
paper offers averaged information. Ask which extra uniformity or covering
statement would make them constrain a prescribed start.
[[applegate_lagarias_2006_semigroup/_index|The 3x+1 semigroup]] and
[[lagarias_2006_wild_wooley/_index|the wild semigroup]] give algebraic
structure in relaxations of iteration. Recovering legal temporal order from
factorization is an additional bridge, rather than a consequence of semigroup
membership.

**Computation and certificates.**
[[barina_2025_improved_verification_limit/_index|Barina's 2025 paper]]
reports exhaustive coverage below 2^71; this is a dated publication statement,
not a live verification limit or an independently rerun corpus computation.
[[elsenhans_2025_billion_digit_verification/_index|Elsenhans]] studies
huge sampled inputs and affine-block acceleration. These supply different
kinds of information. Finite coverage can close a finite remainder after a
proved reduction; it cannot by itself quantify over all larger starts.
[[collatz_computation|Tag systems and rewriting]] offer exact encodings;
undecidability of a generalized class does not settle the individual Collatz
instance. Existing certificate exclusions such as
[[../wiki/theory/g0_cycles/L167_marf_no_decrease_certificate/_index|L167]] and
[[../wiki/theory/models_computation/L139_tie_forcing_theorem/_index|L139]] retain their
specified classes, leaving richer invariants and different representations
available to investigate.

## Using an import

A source digest's read status records what was checked. A bibliography entry is
an invitation to read; a claims-checked theorem can be used with that limitation
visible. Preserve its map, quantifiers, exceptional sets, effective or
ineffective constants, and dependence on parameters. Published results need not
be rederived automatically. Recheck a pivotal statement or computation when its
uncertainty threatens substantial wasted effort, and keep provisional bridges
explicit in the consuming proof sketch. Source read depth does not assign or
promote a corpus verification tier.

## Subject guides

- [[collatz_surveys|Surveys and historical orientation]]
- [[collatz_stochastic_models|Stopping times and probabilistic models]]
- [[collatz_analytic|Analytic formulations and inverse trees]]
- [[collatz_cycles|Cycle arithmetic]]
- [[collatz_computation|Computation and algebraic encodings]]
- [[collatz_real_dynamics|Real extensions]]
- [[garcia_tal_1999_dossier/_index|García–Tal dossier]]
