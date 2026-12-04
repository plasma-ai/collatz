---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence
title: Exact checks for seed residues and carry forms
desc: Exact checks for carry forms, projected image minima, return-word moments, least finite seeds and priced rank-two polygons, with literal inputs and complete actual-source controls.
tags: []
sources: []
created: 2026-10-27T08:58:52Z
updated: 2026-12-04T04:00:12Z
---

# Exact checks for seed residues and carry forms

[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/main.py|main.py]]: ...

***

## Inverse branches and expanding-run bounds

The default entry point also runs `util/run_budget_checks.py`, using
`util/inverse_branches.py` and the exact inputs in
`assets/inverse_path_witnesses.json`. These checks support the
[[theory/g2_divergence/L4719_expanding_run_budget/_index|source-height run bound]],
[[theory/g2_divergence/L4720_inverse_height_envelope/_index|finite inverse envelope]],
and the [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/inverse_branches|branch-phase construction]].
They use integer arithmetic and optimization-safe Checker obligations.

- Complete all-exponent inverse balls through radius 32 establish the
  four displayed minimum odd counts 12,13,22,8. Every returned source
  is replayed with its full original affine prefix and excess costs.
  A minimum source among all accepting sources is not asserted.
- Independent forward enumeration agrees on 3552 finite-radius
  queries: 3<=n<=34, n<y<=3n, radius eight, on 3x+1,3x-1 and 5x+1.
  An explicit node limit is checked; no listed result reaches it.
- Fixed K=4 whole-path queries exhaust at most one genuine branch
  using source-derived radii 2128,841,1750,412,182,1033,36 at the
  sources stated on the construction page. Separate forward and
  inverse implementations agree on 2352 small-source queries for
  n=4,...,24, K=1,2 and both ternary signs.
- Run-height and length bounds are checked for every odd source
  3<=m<2000 through four expanding runs. Complete positive histories
  of 1,3,27,21845,2^30 are retained where the bound applies.
- The local-tail family is replayed at h=3,9,15,63,255,1023; the
  valuation-refill family at h=2,18,34,130,1026. The universal
  statements are proved by their formulas, not finite sampling.
- Exact branch-phase elimination is compared with all canonical
  words through lengths 10,10,12,10,6 at the five specified ternary,
  signed and quinary branch inputs in `independent_words`.
- The valuation functional is checked at every endpoint 1<=y<=100000
  on all three maps, with F echo, the signed cycle and the finite
  2000-step quinary source-7 control. Seven delayed merges replay
  complete positive histories and identical suffixes; no minimum
  entry time or least-ancestor census is claimed by these witnesses.

The data are literal integer sources and words; no discovery output
or private file is needed. These are author checks only. They decide
finite classes and prove no infinite acceptance supplier or L528.

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/main.py
```

The driver uses integer and Fraction arithmetic, SymPy for two small
counterexample matrices, and python-flint for exact integer transforms. The paid-support bounds use complete rational lattice-ball enumeration for
the two four-dimensional fixed-content checks and the declared Z3 dependency
for the fourteen minimum claims.
All are repository dependencies. Logarithms are output labels only;
no failed obligation depends on floating arithmetic. The default checks
the full domain below. It typically completes within a few minutes
and stays below 4 GiB. There are no external inputs or cached success files. Exact inputs are
the deterministic generators in `util/` and the retained witnesses in
`assets/cone_inputs.json`, `assets/image_wedges.json` and
`assets/critical_words.json` and `assets/paid_support.json`.
Disposable result tables go to ignored `output/`.

## Selected-content returns and inverse source phase

The [[theory/g2_divergence/L4715_word_carry_saturation/_index|word-dependent bank theorem]]
and [[theory/g2_divergence/L4716_source_height_acceptance/_index|finite tail acceptance theorem]]
are checked by `util/word_carry.py` and `util/tail_acceptance.py` in the
same default run. Both use the shared Checker and remain active under
Python `-O`; all inputs are literal witnesses or deterministic generators.

The word-carry module regenerates the complete source histories, inverse
paths, original affine costs and finite covers. It checks cap-eight
closure of size 163 and saturation after seven blocks at the three
retained sources, with bank sizes 61,61,52. The source 619468888059
certificate is checked to lie outside the universal finite cover and
to give 580097065727 with extra costs seven odd steps and eleven
divisions by two. The source and endpoint are pinned, not inferred
from a covered fraction. All 25 bounded inverse searches for sources
39 and 16324603 must exhaust; a search cap is failure. The cap-seven
persistent state and its entire finite set equalities are regenerated.

The tail module checks complete all-one acceptance at sources 39,
753147,16324603,1644539,188629308582567 and the exact three-state
backwards closure. For n=16324603 it exhausts all exponent magnitudes
with at most three nonunit exponents: 582473 source cylinders, whose
only candidates are the two unreachable all-one tails. No negative
result is claimed for larger budgets. The successful mixed tail at
188629308582567 retains its full extra costs seven and eleven.

The initial non-F prefix from 31 is replayed through anchor 107 to
endpoint 121. Local predecessor 71 is rejected; original-source
predecessor 27 has extra costs two odd steps and three divisions.
For n=3,7,19,39,101,255, three methods give identical acceptance sets
through two arbitrary nonunit exponents: direct actual histories
(916 prefixes), the integer height envelope and source cylinders.
The height identity is checked on 100 odd inputs for each of 3x+1,
3x-1,5x+1, and the signed fixed point 1 and cycle 5,7,10 survive.

No private scratch or cached result is read. Generated tables go only
to ignored output. The written proofs supply the arbitrary-length
finite-budget and saturation implications; these checks do not supply
infinite acceptance or a general-H2 reduction.

`util/return_content.py` checks
[[theory/g2_divergence/L4713_selected_content_return_lift/_index|the four-column return lift]]
at eight positive ternary returns from sources 1644539 and
188629308582567, plus two returns each for 3x-1 and 5x+1. It reconstructs
the original state rows, raw affine pair, full gcd, selected value,
guaranteed precision, literal price and both normalizations. Adjacent
return forms are checked as identities in the same original source.
Control sources are the least residues plus one modulus for block word
32323: 492377 and 503645. The signed cycle 5,7,10 is retained separately.

The same module checks three positive-prefix counterexamples to the
source-bit deficit bound and the failed ternary-unit return u=1250235.
It replays the twelve-exponent smaller-predecessor certificate at sources
110247 and 188629308582567, including all intermediate integer values.
For the pointwise failure 39 to 76, it follows every smaller positive
source to the exact 1,2 cycle while checking that 76 is never visited.
A step bound is a failure condition, never a successful exhaustion.

`util/inverse_costs.py` tests
[[theory/g2_divergence/L4714_fixed_odd_inverse_minimum/_index|the inverse-cost obstruction]]
on every one of the 149 F words with two through sixteen odd steps.
It enumerates positive inverse exponent compositions through the
largest original total at each odd count and compares exact endpoint
residues modulo 3^k. The written proof, not that finite test, handles
arbitrary length.

`util/inverse_phase_cover.py` constructs finite sufficient relative-carry
banks for all four two-block words. It verifies their affine identities
and full exponent costs, then enumerates all slope-below-one extensions
within the stated caps (S,r)=(2,8),(4,10),(8,12). The exact disjoint
source-class counts, witness paths, positivity thresholds and uncovered
classes are regenerated. The largest domain has 17 common affine states
and 104979 candidate extensions. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/inverse_carry|construction page]]
states the finite scope: no transient carry cap, inverse-depth bound or
infinite exhaustion theorem is inferred. These three modules use exact
integers and rational arithmetic and remain active under Python `-O`.

## Integer-sensitive envelopes and two-circuit lifts

`util/congruence_envelopes.py` checks both inequalities of
[[theory/g2_divergence/L4711_integer_congruence_envelope/_index|L4711's positive envelope]]
for all 510 residues at M=1,...,8. It reconstructs the explicit
integer, negative and even-denominator counterexamples, four positive
noninteger rational mixed-sign forms, and 6389 integer-source square
checks. It also verifies the least-source restrictions through numerator
999 and 10,000 carry steps for each of the five actual positive controls,
four positive rational controls and three formal fixtures. Rational
cycles are explicitly detected before their infinite-tail pd calculation.
The formal anchor counts inspect only 200 additional bits and are
labelled finite-window statistics. Five signed and quinary map controls
check the general carry recurrence through 500 steps. None of these
statistics asserts divergence or nonstabilization of an unknown source.

`assets/integer_direction_witnesses.json` retains 408 distinct literal
coefficient vectors on thirty original banks. `util/integer_directions.py`
recomputes the two kernel equations, first coefficient, full image gcd,
primitive tape precision, rational selected value, original-source
evaluation and complete weighted price. It verifies integer nonvanishing
for oriented primitive forms with B>=0 or A>1 and the fixed-source cap
on actual positive histories. There are 371 selected-content tests
retaining a factor of three. Every earlier positive witness remains
represented with the same direction and precision at no greater price.
The proposed vectors came from finite image-lattice searches; no search
optimality is asserted and no discovery script is needed to replay them.

`util/two_circuits.py` rebuilds
[[theory/g2_divergence/L4712_two_circuit_lifting/_index|L4712's exact inverse]]
and signed constant-forcing numerator. It checks 273 lifts, including
all four original coefficients, both cancellations, original-source
identity, full content, primitive image and guaranteed tape precision.
Seventeen positive ternary cases test the exponential price inequality
by raising it to the twenty-fifth power, with exact rational arithmetic.
The height comparison is tested with integer fifth and eighth powers.
The domain includes the three formal fixtures, complete signed cycles,
positive 3x-1 mirrors, finite quinary 7, rational -5/7 and 1/7,
and the quinary-1993 counterexample to the ternary height estimate.
Sources 1,3,21845,2^30 and rational 1/5 explicitly have no eligible pair
in their complete eventual histories and receive no fabricated lift.

Four additional comparisons keep the best retained input form,
old literal support, original right endpoint and fixed-T normalization.
Every nonzero new column is checked for membership in that old support.
The actual first coefficient is recorded; it is 3 for source 27 and
zero for the formal cases. The extra L4902 comparison explicitly adds
columns to preserve its old precision. These comparisons are generated
from the retained bank vectors, not from cached output tables.

All these obligations use the shared Checker and remain active under
Python `-O`. The written proofs establish the infinite envelope and
price statements. The finite checks supply neither the missing
divergent-H2 direction estimate nor a theorem for the stricter bank
whose first coefficient is fixed to one. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/integer_directions|construction page]]
records those limitations and the exact comparison results.

## Nested supports and positive tape congruences

`util/nested_support.py` reconstructs all equations from the original
source or deterministic formal tape. Its literal witness inputs are
`assets/nested_fixed_values.json`, `assets/nested_integer_columns.json`,
`assets/nested_positive_images.json` and `assets/stage_positive_images.json`.
They retain coefficient vectors and exact claimed quantities, not cached
success records. A fresh run checks those quantities from the vectors.

The checked domain is 36 fixed-selected-value banks, 97 bank/ceiling
quality maxima for C=4,16,64,256, thirteen column-module histories with
385 odd source-zero circuits, 174 positive-congruence lifts on eighteen
bundled banks, and 88 lifts on twelve banks crossing formal stages.
The sources are 1,3,27,2^30,21845, the signed -5 and -17 cycles and
their 3x-1 mirrors, finite quinary 7, and the three formal fixtures.
The fixed-value and positive-image tables use 27, both signed cycles, both mirrors, quinary 7 and all three
formal fixtures; the column tables also include the smaller and
long-halving sources. A fixed-denominator rational-cycle control is
recomputed directly. No future quinary behavior is inferred.

Each fixed-value maximum is independently reconstructed by enumerating
all divisors of its odd selected unit and the adjacent compatible image
coordinates at the convex denominator minimum. The displayed integer
lift is checked against its budget; no least-price assertion is made.
Column modules and the complete source-zero step are recomputed by HNF.
Positive candidates retain the full gcd, guaranteed tape congruence,
reference evaluation, rational selected value and original weighted
coefficient price. Their budget frontier is over the retained candidates,
not over all possible lifts or images. Earlier budget qualities are
checked to persist on nested supports.

The witnesses came from exact integer lattice constructions. A reduced
two-dimensional image basis and a 49-by-49 grid proposed positive
images; reduction in the complete image-zero, anchor-zero kernel proposed
paid lifts. The checker does not depend on replaying those searches.
The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/changing_supports|mathematical construction and limitations]]
state which supports are certified actual anchors and which quinary
checks are finite controls. L4709 and L4710 are proved by their written
arguments, not by these finite checks. The unbounded-quality supplier
for L528 remains open.

## Earlier carry and image checks

The checked clauses are:

- Exact next-bit and endpoint-carry recurrence on all three retained
  formal fixtures through 24 stages; on complete positive histories
  1,3,27,21845,2^30; on positive signed cycles; on their negative
  main-map counterparts; and on finite quinary trajectories.
- The swap difference and boundary valuation for D=9,...,108, both
  preceding middle choices and maps (3,1),(3,-1),(5,1): 600 cases,
  each also with three ordinary finite-history lifts.
- Small macro vectors and binary divisibility for 24 whole
  previous-stage-plus-band realizations: m=1,2,4,8,16,31 and constant,
  Thue--Morse, specified mixed, and period-30 choices. The tests check
  ternary nonvanishing, including Q(1)=0 cases, and the signed 110 cycle.
- The exact period-30 dual and length-11 negative-continuation witnesses;
  the six N=32 diagonal Padé cases described on the failures page.
- Saturated variable kernels with p=floor(3r/5), transformation identity,
  unimodularity, rank, coefficient cancellation, full content and original
  source divisibility. The depth-two/three words, source 27 and quinary
  source 7 are checked at r=32,64,96,128. The seven actual source/map
  controls are checked at r=16,32,64,128, and source 27 also at r=192.
  Every actual case checks the carry quotient, scalar zero-module test,
  and the full forced vanishing interval.

The finite Abel and projected-image extension also checks:

- The strict numerator convention of L4701, finite Abel and endpoint
  identities, original-source prefix pullback, full content, and 75 exact
  transports under changes of normalization.
- The five-by-eleven strict nonnegative-kernel separator and its stretches
  by 2,4,8; full weighted-cone repairs at stretches 1,2,4; and the complete
  four-block rank-one cone obstruction, its NV repair and degree-three repair.
- Entire rank-one source-zero images at p=12,r=20 on the first 200 bits
  of 1,3,27,21845,2^30 and five-map 13. Blocks have length ten; ell=10
  and o is the nearest integer to the average odd count, increased by
  one when 2^ell>=a^o. No assumption alpha<1 is used in these controls.
  Both reflected signed cycles have retained cone witnesses vanishing
  at their negative sources.
- The exact rank-two cone separator for the first 320 bits of ternary
  source 1410123943, p=19, with the same normalization rule. Its full
  history and the specified endpoint and maximum are recomputed.
- The polynomial normalization bound, raised to the ninth power to
  keep decisions exact, on distinct prefixes of the five positive
  controls and sources 1410123943,70141259775,1980976057694848447,
  stopping at the first repeated state or 1600 steps.
- Full-cone forms on all three canonical formal fixtures at r=20,
  with original prefixes of lengths 9,18,42. The canonical words,
  kernel equations, primitive images and original-prefix divisibility
  are recomputed; varying finite residues check only algebra.
- Three exact image-lattice indices and seven odd-grid lifts of six
  retained primitive images. Each lift checks the saturated face,
  image HNF, real preimage, arithmetic preimage, nullspace, cone
  inequalities, full prefix and visible dyadic loss. A bounded failure
  to produce a lift raises an error rather than returning success.

The asset's six lifting inputs are explicit words, initial prefixes, normalization
parameters, integer cone points and primitive target pairs. Two words
are fixed finite exploratory depth-two/three choices, one is the paired
Thue--Morse depth word, one is a canonical square-band prefix starting
after its first 42 bits, and two are actual histories of ternary
1410123943 and quinary 7. The explicit words are authoritative inputs;
no statistical or infinite-realization premise is attached to them.
Those six cone points were obtained by rational image-height minimization
after an odd-content congruence restriction of exponent 64. Two additional
formal controls retain the two L4901 fixtures, with prefixes of nine and
eighteen bits; their cone points came from the same image-height
construction, with the odd restriction in the first case. The checker
recomputes their properties without replaying that search or depending
on any optimization solver. The same asset holds the small polynomial
repairs, signed-cycle witnesses and rational dual coefficients, each
checked against reconstructed equations. Logs are not evidence inputs.

The lift's guaranteed original-source surpluses are approximately 57.699,
94.948,96.135,1175.107,28.874,2.310,2.310 in the declared input order,
with the last input tested on both grids. The square-band individual
valuation yields two further bits. These are finite measurements, not
lower bounds on a cofinal family. Output logarithms are labels; every
certificate decision uses exact arithmetic.

These finite checks support the
[[theory/g2_divergence/L4700_square_band_seed_irrationality/_index|author-recorded square-band proof]]
and the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/variable_forms|variable-block identities and reported experiments]],
[[theory/g2_divergence/L4701_finite_abel_carry_certificate/_index|finite Abel certificate]],
[[theory/g2_divergence/L4702_distinct_orbit_good_windows/_index|distinct-prefix bound]],
and [[theory/g2_divergence/L4703_odd_denominator_cone_lifting/_index|conditional lifting construction]].
They do not prove a cofinal surplus supply, nonvanishing on every
divergent source, quinary divergence, or L528. The written irrationality
proof does not use finite exhaustion. No independent review is claimed.

## Source-phase, return-word and price checks

The same default run also checks these exact finite domains:

- Euclidean floor sums against 1000 direct sums, 300 small wedge counts
  and their minima, and 500 next-bit partition cases. The source-3 loss
  of the sole short image and fixed-source empty wedges are explicit controls.
- Six new globally minimum images in certified inner wedges. Literal words,
  original prefixes, endpoint polynomials, complete image HNFs and lifted
  polynomials are in `assets/image_wedges.json`. Endpoints certify the entire
  wedge by convexity. Counts at H-1 and H certify each minimum. The checker
  recomputes the odd-local phase, relative interior, full image content,
  retained precision, and both actual-source minima's closed formulas.
  These inputs were obtained by rational cone optimization followed by exact
  image minimization and odd-grid lifting; no solver is needed to verify them.
- Two critical depth-one/two inputs of length 2048 and four cone polynomials
  at 20 and 32 paired blocks, in `assets/critical_words.json`. Exact power
  comparisons reconstruct the greedy base depths, and pairwise comparisons
  verify that the held words are permitted swaps. The final integer cone
  polynomials, rather than saved optimizer output, certify their finite gains.
- Same-source pullback and odd-local inverse coordinates on complete positive
  histories 1,3,27,21845,2^30,1410123943; the negative sources -5,-17;
  positive signed source 5; and 2000 quinary source-7 steps. All 7887 sampled
  local pairs retain their original source and full content. Negative cycles
  and the finite quinary history are not assigned positive divergent standing.
- Inverse residue classes for five finite dictionaries through five blocks,
  at height 5000; complete ternary-unit coverage through modulus 3^9 for
  the depth-one four-even-length dictionary; and seven positive unit targets
  through twenty backward steps. These support
  [[theory/g2_divergence/L4704_finite_inverse_dictionary_summability/_index|L4704's counting identity and its stated limitation]].
- Ternary and quinary first-crossing word sums through length 512, including
  the rigorous ternary pressure tail. Additive half-power majorants through
  length 256 are exact radical vectors. Raw forcing with globally bounded
  runs V=2,3 and the pd envelopes V=0,3,10 is computed through length 128.
  For V>0 the envelope is only necessary for a bounded-depth pd start.
  Independent enumeration of all words through length eight checks every
  dynamic program. The infinite moment statements belong to
  [[theory/g2_divergence/L4705_expanding_return_fractional_moments/_index|L4705's proof]], not finite extrapolation.
- Complete first-return determination for sources 1,...,4096. A nonreturn
  requires a repeated-state cycle with multiplier below one; an exhausted
  search raises an error. Exact word grouping verifies the integer phase
  formula at heights 128,512,2048,4096 for 1,2,4,8 returns. The fourteen
  source-27 endpoints and the pressure-only counterexample are replayed.
- The literal source-27 rank-two bank, original prefixes, saturated kernel,
  image HNF, exact genuine class and source-zero line. There are 408 independent
  polygon-count checks, with exact minimum-price searches at extra-bit
  thresholds 0,1,2,3,4,6,8,12,16,24,32,64,128. All 20750 genuine nonzero
  coefficient pairs up to sign at price <=10519 are checked for primitive
  image quality; the positive-image lift pays price 55163. The fixed bank's
  integers are specified directly in `util/priced_bank.py`.
- Both formal context grammars through six symbols, four literal witnesses
  of repeated windows, and exhaustive meet-in-the-middle least paired seeds
  through 36 digits for the ternary grammar and 24 for both controls.
  Independent direct enumeration checks all lengths <=9. Five selected
  ternary minimizers are followed through their literal words and onward to 1.

Output logarithms summarize exact quantities; no inequality, congruence,
minimum or input acceptance depends on them. The new helpers use the same
optimization-safe Checker as the older legs and remain active under Python
`-O`. These tests establish no phase estimate along an infinite original
history, no uniform price theorem over changing banks, and no H2 supplier.

## Occupancy, paid support and complete-history extensions

The default driver also checks:

- Nine complete ternary histories, 549 transient globally pd anchors,
  signed cycles and a finite quinary control; inverse height bounds, the
  nonmonotone source-27 suffix bit counts and the exact smaller-source basin.
- The endpoint phase identity on actual prefixes and five formal control
  families. A formal real trace is never treated as an ordinary integer
  realization. The 110 example has constant real remainder and growing
  modular endpoint origin.
- 133 distinct-prefix shell cases for the lower-arrival charge and the
  complementary parity-word injection. Finite tests use exact thresholds
  appropriate to their sizes; L4706's asymptotic constants follow from its
  written proof. The entropy comparison uses exact integer powers.
- Thirteen full two-constraint image banks. The held rational primal and
  dual vectors have exactly matching norms; HNF recomputes the least image
  multiple and optional-anchor content progression. All integral witnesses
  pay the complete weighted price and full image content.
- Fourteen retained integer minima. For each, the dual bound and affine
  progression give a finite complete content list; a separate integer
  feasibility check excludes every strictly cheaper lift in each stratum.
  The two additional fixed-content bounds at S=8 are checked as well.
  A solver timeout or unknown result fails, never proves a minimum. The
  larger unresolved free-image problems are not assigned optimal standing.
- The two small-price S=6 and S=7 source-27 witnesses with full original
  images and exact primitive precision.
- 347 complete halving-history banks for L4707 and the signed/quinary
  controls, including the support threshold, logarithmic-support lift,
  original source evaluation and the vanishing-quality resultant identity.
- 170 actual delayed boundary circuits, delays through 23, including the
  ternary prefix collapse and its exact two-bit full-content debit.

The paid asset consists of literal source/map/window specifications, exact
rational primal and dual certificates, integer preimages, content
progressions and claimed minima. Rational and integer optimization produced
the candidate certificates; the driver independently reconstructs their
matrices, checks every witness, and challenges each minimum below its price.
No discovery transcript, cached success, timing result or workspace path is
an input. The Z3 paid checks have a per-stratum 20-second failure limit. The
fixed-content enumeration has a million-node failure limit:
it encloses the weighted l1 ball in its l2 ball, uses exact Gram--Schmidt
coordinates and integer square roots for complete intervals, and checks the
original l1 cost at every leaf. Seventeen independent direct-box comparisons
check both feasible and infeasible outcomes. A limit is a failure, never a
certificate. The observed full driver remains below a minute on the
development machine.
All checks use the optimization-safe Checker and remain active under -O.

These inputs support author-recorded finite and parametric results only.
They provide no cofinal H2 image-quality bound and no independent review.

## Selected values and anchored asymptotic prices

The default driver additionally reconstructs:

- Exact potential-to-anchor checks on complete histories of sources
  1,...,128 for V=0,...,4: 47250 implications, together with the x=2
  distinction between an anchor and a potential sublevel.
- Rational Haar intervals through run-start horizon 60, independent
  exhaustive small-cylinder counts, and finite-residue lift dependence
  for V=0,...,4. These are measure and finite-history checks only.
- Four thousand actual next-bit and cycle-center steps on the ten
  signed, positive and quinary controls; twenty positive finite lifts
  of the periodic 110 tape; and the stated complete no-drop lengths.
- 152 selected-value norms, with maximizing kernel circuits and matching
  duals; 24 of these are rational real traces on the three formal fixtures.
  Individual formal denominators are retained in price and precision.
- 738 independent pair lines across 19 banks, including their exact
  convex line minima and primitive-coefficient repairs. These do not
  assert minima over the full bank.
- 51 actual anchored-bank cases and six formal cases. Forty-two actual
  cases and all six formal cases have matching rational tangent norms;
  six actual cases have no native-content anchored lift and three have
  fixed selected value. The formal start 3 does not realize its tape.
- 288 selected-value targets, exact maximal attainable odd content,
  full gcd, primitive precision and original price; and three additional
  tests of the source-27 defect at exponents 16,190,364. All integer
  lifts retain q_0=1. The matching real norm certifies the leading
  asymptotic price, not a global minimum for each finite rounded lift.
- The local forcing decomposition and its support-length price lower
  bound on all 48 rank-two anchored cases, including the signed and
  quinary controls.

The code and literal case domains are in `util/return_structure.py`,
`util/selected_norm.py`, `util/selected_pairs.py` and
`util/anchored_precision.py`. No scratch file is read. Exact integer
transforms and rational primal/dual checks certify the algebra; lattice
rounding supplies witnesses. All obligations use the shared Checker,
including when Python is run with `-O`. Large disposable result tables
stay in `output/` and do not enter the proof.

These checks support
[[theory/g2_divergence/L4708_anchored_precision_price/_index|L4708's fixed-bank construction]],
the [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/selected_values|selected-value price and content controls]],
and the [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/return_conditions|precise return predicates]].
The infinite price asymptotic follows from the written lattice argument,
not finite extrapolation. Neither large precision nor cap-approaching
quality supplies a cofinal H2 exclusion.

`util/README.md` describes the files in `util/`.
