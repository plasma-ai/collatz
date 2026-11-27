---
name: reading_routes
desc: |
  Thematic reading paths from primary literature to explicit arithmetic,
  probabilistic, symbolic, and analytic bridge questions for Collatz research.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-11-25T08:45:21Z
---

# reading_routes

***

These routes organize reading around a mathematical task. The source cards
record edition and read depth; this page neither verifies their proofs nor
asserts the proposed Collatz applications. An attack can adopt a bridge as an
explicit provisional premise, test it, or replace it. Existing corpus targets
in [[../wiki/research/frontiers|research frontiers]] provide useful destinations without
restricting the choice of strategy.

## From an ensemble theorem to arithmetic exceptional sets

Read [[terras_1976_stopping_time_problem/_index|Terras]] and
[[everett_1977_iteration/_index|Everett]] for finite descent, then
[[korec_1994_density_estimate/theorem_1|Korec's Theorem 1]] for natural-density-one
power descent: for each fixed real theta > log 3 / log 4, a density-one set of
positive starting values y has T^k(y) < y^theta for some k >= 0 under the
shortcut map (endpoint excluded; claims checked; proof not verified).
This is not a pointwise convergence result. Read
[[tao_2019_almost_all_orbits/_index|Tao]] for almost-boundedness. Then read
[[mazur_2026_natural_density_log_time/_index|Mazur's natural-density
logarithmic-time paper]] for the natural-density and uniform-clock
strengthening of Tao's conclusion (claims checked; proof not verified; not
arrival at 1), and set beside it
[[allikvere_2026_almost_bounded_natural_density/_index|Allikvere's
paper]], which keeps every threshold with a shorter clock, below 12 ln N raw
steps for large N, and gives a timed fixed-threshold rate
(log N_0)^{−1/29},
[[shaik_2026_polylogarithmic_descent_natural_density/_index|Shaik's
polylogarithmic-descent paper]], which reaches only polylogarithmic thresholds
but with two-sided times near (3/log(4/3)) log n, and
[[al_jammas_kolpakov_luo_2026_ternary_residue_mixing/_index|al-Jammas,
Kolpakov and Luo's paper]], which keeps every threshold, has no clock and
gives a fixed-threshold rate faster than every power of 1/log N_0 (each claims
checked; proofs not verified). Compare
[[lagarias_weiss_1992_stochastic_models/_index|Lagarias–Weiss]] and
[[kontorovich_lagarias_2009_stochastic_models/_index|Kontorovich–Lagarias]]
to see which assumptions belong to a probabilistic model.

For actual arrival at the fixed target 1, read
[[mazur_2026_positive_density_log_time/theorem_1_1|Mazur's positive-density
logarithmic-time theorem]]. The claims-checked source gives a positive lower
natural-density set reaching 1 within 10.46 log n ordinary steps, rather than
almost-boundedness on a density-one set. Its
[[mazur_2026_positive_density_log_time/_index|weighted inverse-history
construction]] combines finite ternary mixing with one convergent seed and
preserves restricted histories through the conversion to counts. A potential
bridge would establish arithmetic access from arbitrary starts to the favorable
set, or a covering property of those inverse histories. Neither bridge, nor a
positive-density conclusion for every target, is supplied by the source.
Then read the same author's
[[mazur_2026_positive_lower_density_predecessors/_index|predecessor-density
note]] (claims checked; proof not verified), which reruns the construction
from a seed reaching any target a with 3 ∤ a and claims positive lower natural
density for the predecessors of every such target, without a clock or
effective constants. Because failing to reach 1 is invariant along orbits, its
corollary makes the nonconvergent starts empty or of positive lower density.
It gives no access from an arbitrary start either: it counts the starts that
reach a target, not where a given start goes. For the constants of both papers,
read [[lau_2026_explicit_positive_lower_density/_index|Lau's explicit-density
paper]] (claims checked; proof not verified), which keeps Mazur's clock and
claims the density 1/D_A with D_A = 2^(2^(2^163)) and an effective constant for
every target, and [[shaik_2026_positive_density_every_rate/_index|Shaik's
paper]] (claims checked; proof not verified), which claims every clock above
3/log(4/3); neither supplies the access either.

A concrete bridge question is whether non-descending starts can be placed in
arithmetic classes with a uniform conditional estimate, and whether recurrence
or covering then eliminates an exceptional class. The source density statement
alone does not answer this. For test problems,
[[lagarias_soundararajan_2006_benford/theorem_2_1|Benford behavior]]
retains a horizon-dependent ensemble size, while
[[applegate_lagarias_2003_total_stopping_time/theorem_1_1|long stopping
times]] constrain how strong a pointwise bound can be.
[[rozier_terracol_2026_paradoxical_behavior/corollary_3_3|Finiteness of
paradoxical segments]] is a separate sufficient condition: the bridge would
prove this finiteness, not assume coefficient contraction equals actual descent.

## From positive walks to sharp parity-prefix counts

Start with the
[[hikawa_2026_parity_vector_structures/_index|Hikawa parity-vector account]]
for the strict-prefix language, the shortcut-map convention, and the
distinction between length and weight counts. Its selected primary HTML
matches the positive-weight definitions used in the
[[../wiki/research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/_index|sharp-survival argument]];
the exact v2.1 PDF comparison remains open. Existence of a positive cyclic
rotation gives the cycle bound; uniqueness is unnecessary and false in
general. The empty word must be handled separately when forming a
generating identity.

The
[[janssen_van_leeuwaarden_2017_spitzer_identity/_index|Janssen–van Leeuwaarden manuscript]]
provides a related positive-walk transform. The research argument supplies
its own applicability bridge: splitting at the unique minimum, retaining
length and weight as separate markers, and projecting the formal logarithm
onto positive excess. Uniform binomial estimates and a summable convolution
bound then give the $k^{-3/2}$ correction. This proof retains the translated
lattice; irrational slope does not turn a two-point increment law into a
nonlattice law.

The
[[caravenna_2005_positive_local_limit/theorem_2|Caravenna lattice statement]]
does accommodate a translated lattice, but its stated additive error does
not supply the bounded-height estimate needed after tilting. The
[[../wiki/research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/positive_walk_toolkit|direct ballot and renewal toolkit]]
proves that estimate using shifted minima and three independent blocks.
Its
[[../wiki/research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/renewal_profiles|renewal law]]
identifies the complete excess distribution and both phase profiles.
The
[[../wiki/research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/phase_transfer|first-crossing phase transform]]
composes the weight/length dictionary with those profiles, including the
reversed one-sided convention and the exceptional empty-seed mass.

For explicit constants, the
[[robbins_1955_stirling_formula/_index|Robbins factorial remainder bounds]]
feed the
[[../wiki/research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/effective_bounds|finite-to-infinite coefficient estimate]].
Exact finite checks then yield all-length upper constants, a uniform
endpoint tail, and boundary mass. The lower binomial argument separately
gives the rational floor $(193/100)^{k-23}$.

The
[[../wiki/research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/fluctuations|phase refinement]]
and
[[../wiki/research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/arithmetic|affine arithmetic connection]]
show what the count preserves and what additional input descent needs.
They remain author-recorded derivations. Source attribution, a matched
application, and independent verification are distinct forms of support.

## From rational cycles to height and divisibility restrictions

Start with [[lagarias_1990_rational_cycles/theorem_2_1|the rational
point attached to a parity word]]. Compare
[[halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds/_index|rational
cycle bounds]], [[brox_2000_cycles_few_descents/_index|few-descents
finiteness]], [[simons_2005_no_two_cycles/_index|two-block exclusion]],
and [[hercher_2023_no_mcycles_91/_index|Hercher]] through
[[simons_de_weger_2010_mcycles_bounds/_index|Simons–de Weger]].
[[bohm_sontacchi_1978_cycles_given_length/proposition_5|Böhm–Sontacchi's criterion]] is the integer form of
the rational point; [[monks_2006_ap_sufficiency/_index|Monks's sufficiency theorem]], after
[[korec_znam_1987_note_3x1/_index|Korec–Znám's residue classes]], lets a cycle or divergence argument
restrict itself to one arithmetic progression of its choosing.

The promising interface is the demand that the rational point be an integer:
can the structured numerator and the difference of powers have enough common
factors for an arbitrary positive cycle? Read
[[diophantine_s_unit|S-unit and gcd methods]] for multiplicative
independence and height hypotheses, and
[[diophantine_linear_forms|linear forms]] for effective separation.
Uniform control as the number of terms grows is a bridge obligation, not a
conclusion of a fixed-rank theorem.
[[rozier_2023_abc/_index|The abc-conditional restricted-word bound]]
suggests a complementary finite-word height question; its stated family and
conditionality remain essential.

For a short equation in powers of two and three, compare
[[bajpai_bennett_2024_effective_sunit_equations/theorem_1|effective
five-term S-unit bounds]] and
[[tijdeman_wang_1988_sums_products_prime_powers/theorem_4|prime-power
representations]]. Record normalization, fixed coefficients, and degenerate
subsums in the proposed application. The
[[stewart_1975_greatest_prime_factor/theorem_2|prime-factor route]]
instead asks whether the word forces a prohibited divisor of an identifiable
cyclotomic factor. [[schinzel_1967_two_theorems_gelfond/_index|Schinzel]]
provides a reading map for related logarithmic tools.

## From parity dynamics to arithmetic origins

Read [[bernstein_1994_noniterative_2adic/_index|Bernstein]] and
[[bernstein_lagarias_1996_conjugacy_map/_index|Bernstein–Lagarias]], then
[[monks_yazinski_2004_autoconjugacy/theorem_2_1|autoconjugacy]] and
[[kraft_monks_2010_shift_endomorphisms/theorem_1|endomorphisms of the
shift]]. These offer explicit transformations on the full 2-adic domain.
Ask which algebraic, digit, or order properties characterize positive-integer
origins under those transformations.

[[adamczewski_bugeaud_2007_digit_complexity/theorem_1b|The Hensel-digit
complexity theorem]] can constrain an irrational algebraic p-adic object once
one has constructed it and identified its actual digits. Low complexity of a
parity itinerary does not by itself establish that hypothesis.
[[anashin_2011_van_der_put_automata/_index|Anashin's automata criterion]]
is another interface to test against the actual map. Compare
[[matthews_watts_1984_generalized_syracuse/theorem_3|Haar frequency]]
with [[matthews_1992_borel_measures/_index|profinite invariant measures]]:
measure conclusions need an arithmetic bridge to a prescribed integer.

The ternary side offers an explicit finite model to experiment with:
[[lagarias_2009_ternary_expansions_powers_2/theorem_1_4|digit-omitting
doubling times]] and
[[abram_lagarias_2014_3adic_cantor_intersections/theorem_1_6|finite
automata for Cantor intersections]]. A proposed carry encoding can use these
as design examples while it develops the missing orbit correspondence. Keep
the finite collection of constraints distinct from its infinite limit.

## From an orbit series to a rigid functional equation

First choose a specific series and prove how its rationality, singularities, or
coefficient growth constrains the orbit. The
[[bell_lagarias_2014_genfun_natural_boundaries/_index|Bell–Lagarias]]
and [[neklyudov_2021_functional_analysis_collatz/_index|Neklyudov]]
cards expose different analytic encodings; they are not interchangeable with
an arbitrary series formed from parity bits.

Next test for an actual Mahler equation. If it exists, compare
[[adamczewski_bell_2017_mahler_functions/theorem_1_3|independent-base
rigidity]], [[bell_coons_rowland_2013_mahler_dichotomy/theorem_1|the
D-finite dichotomy]], and
[[adamczewski_bell_smertnig_2023_height_gap/theorems_1_1_1_2|coefficient
height gaps]]. Each has a different extra hypothesis: two independent bases,
a differential equation, or coefficient arithmetic and growth. Height-gap
lower bounds recorded as infinitely often must not become eventual bounds.
[[bell_coons_2017_transcendence_tests/_index|Transcendence tests]] provide
an additional reading lead, with theorem consumption still unread.

Specialization can be explored under explicit provisional function-level
hypotheses; an unconditional application must eventually establish them:
[[bell_bugeaud_coons_2015_mahler_numbers/_index|Mahler-number
approximation]], [[adamczewski_faverjon_2023_nishioka/_index|Nishioka]],
and [[adamczewski_faverjon_2020_multivariate_mahler/_index|multivariate
Mahler theory]] organize the relevant value questions. For p-adic values use
[[bugeaud_yao_2017_padic_irrationality_exponents/_index|Bugeaud–Yao]]
and its cited predecessors with their own convergence assumptions. Producing
an equation with useful arithmetic coefficients is itself a meaningful research
target; no listed theorem establishes it for a Collatz orbit automatically.

## From inverse growth to a covering argument

Read [[applegate_lagarias_1995_tree_distribution/theorem_6_1|averaged
tree growth]], the [[applegate_lagarias_1995_density_bounds_1/_index|first]]
and [[applegate_lagarias_1995_density_bounds_2/_index|second density
papers]], and
[[krasikov_lagarias_2003_bounds_difference_inequalities/theorem_6_1|difference
inequalities]]. The bridge question is whether a structured family of inverse
branches covers every required residue class with bounds compatible across
levels. An average tree count is not yet rootwise coverage.

[[number_theory_exponential_sums|Exponential-sum methods]] suggest ways
to estimate occupancy if the resulting sets have the required group or product
structure. First identify the actual sets and moduli; prime-field subgroup
results and expansion in matrix groups have different hypotheses.
[[applegate_lagarias_2006_semigroup/theorem_1_1|Semigroup structure]]
and [[lagarias_2006_wild_wooley/theorem_2_1|the wild semigroup]] offer a
parallel algebraic relaxation. A successful transfer must restore legal orbit
order, not merely factor an integer into allowed generators.

## From typical growth to a uniform dynamical bound

Read [[jenkinson_2019_ergodic_optimization/_index|ergodic optimization]],
[[morris_2011_mather_sets_jsr/_index|Mather sets]], and
[[damanik_lenz_2004_uniform_ergodic_theorem/_index|uniform ergodic
estimates]] when an orbit problem admits a compact symbolic model and an
additive or subadditive observable. The construction must preserve the
arithmetic constraints and the quantity whose bound would imply descent.
[[hare_morris_sidorov_theys_2011_finiteness_counterexample/_index|The
finiteness counterexample]] explains why testing periodic products need not
identify extremal growth for arbitrary matrix families. It does not exclude
additional structure in a particular family. The bridge question is whether
admissibility gives sufficient uniformity to control all relevant words, and
whether that bound includes the additive remainder in the original map.

## Foundational reading before a bridge proof

For parity cylinders and analytic observables, use
[[robert_2000_padic_analysis/_index|Robert]],
[[serre_1979_local_fields/_index|Local Fields]], and
[[serre_1973_arithmetic/_index|A Course in Arithmetic]]. For cycle
heights and exceptional subspaces, use
[[hindry_silverman_2000_diophantine_geometry/_index|Hindry–Silverman]]
and [[edixhoven_evertse_1993_diophantine_approximation/_index|Edixhoven–Evertse]].
Their maps help choose the exact theorem to read; none certifies an arithmetic
bridge merely by supplying its vocabulary.

For sums over valuation words or residue classes, start with
[[davenport_1980_multiplicative_number_theory/_index|Davenport]] and
[[iwaniec_kowalski_2004_analytic_number_theory/_index|Iwaniec–Kowalski]],
then test structural hypotheses using
[[tao_vu_2006_additive_combinatorics/_index|Tao–Vu]],
[[tao_2012_higher_order_fourier/_index|higher-order Fourier analysis]],
and [[tao_2006_structure_randomness/_index|structure and randomness]].
Name the observable and the norm controlling it before choosing the
pseudorandomness assertion. The [[probability|probability foundations]]
address mixing and rare events, while
[[flajolet_sedgewick_2009_analytic_combinatorics/_index|analytic
combinatorics]] supports generating-function constructions and asymptotics.


## From discrepancy and rigidity to an arithmetic constraint

[[peres_schlag_2010_lacunary_sequences/theorem_1_1|Peres–Schlag]] and
[[dubickas_2006_fractional_parts_lacunary/theorem_1|Dubickas]] construct
avoidance using a freely chosen multiplier; the latter allows real frequencies
and a fixed additive shift. They are useful tests of claims that exponential
spacing alone forces modular mixing. To adapt them, identify whether a
multiplier is free or fixed by an integer origin, and prove the relevant gap
condition for the actual sequence of scales.

[[tao_2016_erdos_discrepancy/_index|Tao's discrepancy theorem]] supplies
unbounded sums on some homogeneous progressions of indices. The bridge
question is whether such a sum controls a weighted valuation sum with the sign
and indexing required for descent. The source conclusion alone gives neither.
For a complementary geometric route,
[[einsiedler_katok_lindenstrauss_2006_littlewood/_index|Einsiedler–Katok–Lindenstrauss]]
connects higher-rank rigidity to very small Diophantine exceptional sets. A
Collatz adaptation would need a suitable homogeneous-space model, the required
invariance and entropy, and a further argument about arithmetic points left in
the exceptional set. These are possible proof-sketch premises and targets, not
interfaces already furnished by powers of two and three in an orbit formula.
