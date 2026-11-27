---
name: research/models_computation/source_arithmetic_tools/mahler/evidence
title: "Exact quadratic-source witnesses and controls"
desc: "Direct replay of complete original forms, zero directions, functional identities and the native application controls."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-30T11:44:23Z
---

# Exact quadratic-source witnesses and controls

[[research/models_computation/source_arithmetic_tools/mahler/_index|..]]

[[research/models_computation/source_arithmetic_tools/mahler/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py
```

The default and `--quick` execute the same full finite domain.
`--part forms`, `images`, `zero_shifts`, `functional`, `fixtures`,
`words`, `reentry`, `common_roots`, `profiles`, `operators`,
`narrow_operators`, `dyadic`, `minor_groups`, `rudin`, `rudin_values` or
`formal_parameter`, `real_separation`, `twist_controls` or
`separation_repairs`, `ternary`, `quadratic_lifts`, `paired_images`,
`source_geometry`, `structural`, `nonlinear_relations`, `odd_saturation`,
`local_image`, `interval_banks`, `carry_invariant`, `half_shift`,
`image_controls`, `continuation_tests`, `polynomial_images`, `newton_pivots`,
`polynomial_local`, `polynomial_metrics`, `polynomial_modules` or
`polynomial_refunds` selects an
explicitly smaller check. Expected full runtime is several minutes
on a typical workstation, in one process. Python integers and
Fractions, the installed python-flint package and the repository's
Checker are required. Obligations remain active under `python -O`.
Disposable diagnostics go only to ignored `output/`.

The `exponent_pade` part checks six complete triangular-exponent contact
rows and 21 fixed-original profile-control endpoints in a few seconds.
It preserves all rational coefficients and full primitive prices; selected
rows supply no minimum norm or uniform source-rate assertion.

The `cone_lifting` part checks two entire odd-constant rounding
certificates, seven full original pairs, three specified constant lifts,
the actual degree-2 constant-ideal witness and 21 complete endpoints of
the exact-denominator control. Its retained input is
`assets/cone_lifting.json`. It reruns no lattice reduction and makes no
full-basis, minimum-height or cofinal acquisition claim.

The `contact_continuation` part checks the first 512 complete support
valuations and their 191 finite Newton edges, eight minimum contact
degrees, three complete integer-lattice continuations with whole rounding
certificates, ten selected elimination rows, four specialized formal
pencils, the crossed-minor/local-exchange witness and 21 complete
fixed-positive-control endpoints. Inputs are in
`assets/contact_continuation/`; no LLL discovery is replayed. Expected
runtime is under a minute. The universal degree and counting conclusions
rest on the written proof of
[[theory/models_computation/L13127_thue_contact_continuation/_index|L13127]],
and neither the proof nor the finite replay supplies useful cofinal
specialization or integer lifting.

## Exact retained inputs

- `assets/odd_cosets.json` holds 33 full kernel vectors, explicit
  binary tape prefixes and primitive original pairs. The checker
  reconstructs all cancellation rows, complete heads, denominator
  clearing, individual gcd and original value modulo one bit beyond
  its claimed valuation. It checks oddness and the exact conductor.
- `assets/positive_forms.json` holds 16 additional complete kernel
  witnesses and same-sign original pairs, including the order-16
  Thue example. The same direct replay charges their whole pairs.
- `assets/image_forms.json` holds six integral rank-two bases and
  24 primitive source forms. The checker verifies basis content,
  determinant factors, local projections and source congruences,
  and evaluates every form directly. It does not prove from these
  bases that the whole saturated kernel image has been reconstructed.
- `assets/zero_directions.json` holds two exact universal zero
  vectors. The checker proves U=V=0, cancellation of the first n
  shifted heads, and the first escape's primitive pair (0,-1).
- `assets/common_root_true.json` and `assets/common_root_control.json`
  hold all 68 joint-zero inputs and their exact quotient outputs,
  with binary prefixes, in the 20-case common-root grid. The checker
  verifies input independence, all old and new rows, the raw integral
  quotient, each mandatory coordinate divisor, the complete gcd,
  strict weighted contraction and the finite original-pair signs.
- `assets/common_root_fixtures.json` holds five exact inputs: a triple
  common root, failure when only U=0, a negative-pair actual-source
  counterexample, the same-source positive-integer control, and a
  same-sign Thue witness with valuation 13333 and height 12708.
  Original valuations use a rigorous omitted-tail bound, not a
  finite approximation without a precision check.
- `assets/banded_image.json` holds one input and a complete integral
  basis of its width-three rational operator image. The checker
  reconstructs all operator constraints, certifies their dimension,
  checks the image span and saturation, and recomputes an exact
  Gram--Schmidt certificate for the strict bound 2^18133. It is a
  bound for this fixed input and operator class only.
- `assets/rudin_value_certificates.json` holds the exact three-row
  order-11 linear calibration and six-row order-48 polynomial certificate for
  [[theory/models_computation/L11190_rudin_value_height/_index|the quadratic Rudin value bound and its source ledger]].
  Their residuals, degrees, determinant constants, coefficient norms
  and strict integer thresholds are reconstructed directly. The
  evidence uses the retained rows and does not rerun lattice reduction.
- `assets/formal_parameter.json` holds a degree-24 integer polynomial
  kernel vector for the complete Thue source at (n,d,J)=(3,5,7),
  with both source coordinates identically zero, and five exact
  bounded-coefficient polynomials with nonzero values p^(-D).
  The formal-parameter leg reconstructs every polynomial identity,
  clears the full specialization denominator and coordinate content,
  and checks the zero original pair. The
  [[theory/models_computation/L11191_formal_parameter_zero_height/_index|uniform structured zero-family theorem]]
  uses its written proof, not this small-order example.
- `assets/separation_witnesses.json` holds 18 independent control
  directions in two nine-vector sets at (n,d,J)=(12,20,28), one
  actual Thue direction at the same parameters, and eight primitive
  separate-component kernel vectors. Every row includes its binary
  prefix; the control multipliers are reconstructed by the specified
  first admissible residue lifts. Complete source pairs and their
  individual content are checked directly. Independence of the supplied
  vectors is checked; minimality and successive minima are not asserted.
- `assets/ternary_manifest.json` names 23 exact case inputs. Each holds
  its literal binary prefix, an ambient kernel vector and a complete
  container basis. The checker reconstructs the saturated ambient
  kernel, proves the container index, and compares exact Gram pivots
  with the ambient norm. Sixteen source cases prove strict minimum
  separation; four n=12 positive controls prove zero balls and failure
  of separation. Three smaller control cases calibrate their prices.
  The same data give the four nonzero backward-row counterexamples.
- `assets/component_manifest.json` names eighteen partial-component
  cases with 90 complete integral vectors at (n,d,J)=(12,20,28).
  Kernel ranks, witness independence, full original image ranks,
  ternary escape, denominators, content and paid margins are checked.
  These witness sets are not asserted to be complete integral bases
  of the full quotient image.
- `assets/quadratic_products.json` specifies 112 product/start/source
  cases and their exact expected prices. The checker constructs the
  recurrence polynomial and all source coefficients anew, then clears
  and divides each entire pair. It checks the Thue contact, least
  denominator and coefficient-size formulas in the retained cases.
  The universal contact formula is proved in L11194.
- `assets/nonlinear_lift_true.json` and
  `assets/nonlinear_lift_smalltwist.json` hold strict Hensel seeds
  and twenty complete direct or isotropic-line witnesses. A modular
  change of variables is recomputed at 1600 bits and checked against
  the actual source matrix, including its odd determinant and spare
  precision. The source pairs are then evaluated directly at enough
  rigorous tail precision to resolve their exact primitive valuations.
- `assets/quadratic_boxes.json` fixes six bounded primitive-vector
  searches, with exact best pairs. The checker enumerates all 1908
  canonical primitive vectors and recomputes those optima.
- `assets/paired_image_manifest.json` names sixteen exact even-kernel
  bases at n=2,4,6,8, for both pivot blocks and the actual/fixed-1895
  sources. Every case retains the full normalized image basis and two
  primitive output pairs with their complete denominators and contents.
  The checker proves saturation of the input bases, recomputes each
  rational correction, uses exact HNF transformations to reconstruct
  all 32 output preimages, and pays their entire vector and pair content.
  It also checks every selected individual correction's unfavorable price.
  No LLL reduction is needed, and this corrected image is not asserted
  equal to the full integral grouped-kernel image.
- `assets/source_geometry_true.json` and
  `assets/source_geometry_profile.json` retain complete saturated
  nine-vector bases at (n,d,J)=(12,20,28), exact normalized image bases,
  rational projected functional norms, transverse distances and a test
  radius. The checker reconstructs those quantities, the evaluation gcd
  at M=1895, outward bounds on the second-largest successive minimum,
  and the control's whole zero ball. Approximate logarithms in the prose
  are descriptive; the certified comparisons use rational squares.
- `assets/branch_selected.json` retains eighteen selected directions:
  narrow and wide two-point twisted approximants at n=1,...,6 and
  complete six-branch approximants at n=1,2,3. Every branch row, full
  head, denominator, individual gcd and infinite-source tail bound is
  reconstructed. These are selected witnesses, not height optima.
- `assets/grouped_selected.json` retains the selected actual/control
  forms at n=4,6,8 with zero, one or two additional odd-half rows,
  including all seven n=8 unsplit control directions and their six
  exact zero values. The checker verifies the actual odd recurrence,
  both local profiles, complete original prices and guarded values.

The structural leg also reconstructs periodic full-source contacts for
periods 1 through 16; all maximal-minor ideals in forty specified
constant/Thue matrices; the shifted tensor and moment counterexamples;
and twelve grouped-kernel boundary cases with exact common denominators
and a nonempty odd coordinate coset. The universal periodic contact and
paired conductor statements use their written proofs.

The nonlinear-relations leg reconstructs all monomials in six complete
source boxes, one isolated twisted box and two theta/odd controls over
the prime field of order 2147483647. The largest matrix has 428 rows
and 140 columns. Full modular rank excludes rational relations only
within that specified degree box. The first forty formal coefficients
are matched to complete original heads, and the odd functional identity
is separately checked. No general nonlinear obstruction is asserted.

The quadratic-lifts leg also reconstructs eighteen real norm matrices
and dyadic source matrices at dimensions 4,8,12,16,24,32. It certifies
positive definiteness by exact principal minors, computes the local
determinant valuation, and checks 2^(N+e)<det(G)*3^(ND) with rational
arithmetic. The resulting limitation applies to the specified volume
certificate, not the actual first minimum or nonlinear root sets.

These exact inputs were generated by rational row clearing, integer
Hermite normal forms with unimodular transformations and weighted
lattice reduction. They are mathematical witnesses, not saved success
logs. Replaying a witness does not require rerunning that search.
The full-image local theorem uses its written determinant proof;
the table's extra-prime factors describe the retained bases.

The profiles leg recomputes 1000 exact square minors in 40 source
and control cases, their flag coordinate ideals, and 120 terms of
each of four fixed-positive-integer controls. The narrow-operator
leg certifies all 48 finite dimensions by modular ranks reaching
proved upper bounds and checks two empty stacked recurrence repairs.
The dyadic leg verifies complete truncations at 4 through 128 terms,
including their full denominator and primitive content. The minor
group leg re-expands Thue minors at n=2,...,6 and independently
matches their exact rational determinants. The Rudin leg checks 512
coefficients of the coupled and scalar equations and independently
computes 128 coefficients of S/R to check the projective equation
with its denominator cleared. The obstruction to a Puiseux gauge
uses the proof in `rudin_lifting.md`.

The Rudin value leg checks those two polynomial certificates, 33
direct modular value inequalities, 15 finite complete rational-chart
endpoint/content cases and 54 primitive affine determinant forms.
All three ratios and each full chart denominator are retained.
These affine tests do not assert the native parity guards. Their
sources vary with the finite horizon; the infinite source exclusion
instead uses the written proof with one fixed ordinary original.

The real-separation leg checks the exact vertical threshold on a
U=0,V nonzero fixture, both joint-zero boundary fixtures, the actual
source form vanishing at the test integer 1895, and all 16 retained
positive forms outside the M-independent real slab. The dyadic original
of the zero-form fixture is not identified with 1895.

The twist-control leg reconstructs 80 deposits for each of four
deterministic tapes and both multiplier choices. It checks the fixed
positive original, the next exact tail valuation, the entire denominator
support, the multiplier bounds and the smooth adjacent ratios. It
then replays all 18 supplied directions; 16 have zero value at 1895.
The infinite control is proved by induction in L11189.

The separation-repair leg compares the exact normalized bottom
coordinates of an actual useful direction and a controlled zero
direction. It checks all eight separate-component kernel fixtures,
the narrow and wide matrix ranks, complete original valuations and
coefficient heights, and 18 exact three-place minor identities.
These finite checks do not prove a uniform impossibility for wider
component constructions or a bound for actual-source useful directions.

## Additional finite coverage

The functional leg checks 128 coefficients of the full three-function
dyadic system, all argument sets through depth eight, the resonant
positive-deposit telescoping control, the exact integer inequalities
used for the paid margins, 12 sparse deposits, 49 coefficients of a
regular nonlinear system, and 32 degree-one theta boundary identities.
It retains 120 reset deposits and their complete endpoint sums.

The native fixture, word and re-entry helpers are adapted from the
repository's source-sensitive nonvanishing evidence. They are author
replays, not independent verification. Required constants and checks
are contained here. They cover the three positive zero forms, the
complete 40-reset endpoint, all four signed/quinary cycle controls,
all 8190 GE words of lengths 1-12 with full inverse roots, and the
fixed re-entry instance through 121 steps. Floating logarithms in
their disposable diagnostics carry no claimed arithmetic bound.

Finite witnesses prove their displayed identities and valuations,
not a tape-uniform odd-coset height bound, infinite ordinary
realization, native occurrence or a general Collatz exclusion.

## Complete image refunds and interval arithmetic

`assets/odd_saturation.json` retains twelve complete corrected-image
cases at n=2,4,6,8: actual left, actual right and fixed-1895 left.
Each holds the two raw Gauss rows, one short ternary combination and
all exact primitive value/height prices. The `odd_saturation` leg
reuses the retained complete even-kernel inputs, recomputes every
rational correction and normalized image HNF, and reconstructs all
36 integral preimages. It checks basis reduction by exact inner-product
inequalities, without a large lattice search. Every vector and pair
denominator and content is recomputed. Its roughly half-minute runtime
is finite evidence for L11203, not a proof of uniform minimum growth.
The universal source-image and consumer proofs are L11201 and L11202.

The `local_image` leg reconstructs 36 fresh cases with actual/profile
sources, n=1,2,3, J=0,1,2 and d=n+1,n+3, checking the full binary
index and source contact. It includes twelve zero-shift cases and
eighteen rank-two boundaries. The `image_controls` leg reconstructs
the exact signed cycles through 5,17 and quinary cycles through 13,17,
then pays the generic binary-lattice forms at precisions 64,128,256.
These checks assume no quadratic-source representation of those cycles.

The `interval_banks` leg checks all 66 intervals 1<=J<K<=12 using
finite positive source residues. It reconstructs every endpoint, exact
whole gcd, primitive height and non-S product bound, and enumerates all
proper subsets for widths at most four. It also checks the exact global
quadratic bound for separated supports, and finite Thue letter counts.
No fixed ordinary original or asymptotic product inequality is inferred
from the changing finite lifts. L11204 and L11206 have written universal
proofs with their conditional input and certificate limitations explicit.

The `carry_invariant` leg checks 64 actual numerator recurrence/gcd
identities and eighteen positive four-coordinate windows at
k=1,2,4,8,16,32, with original shifts 0,1,7 times the stated modulus.
It reconstructs the rank-three quadratic forms and their original
radicals, rather than accepting a stored rank. The unbounded finite-window
counterfamily in L11205 has a separate algebraic proof.

The `half_shift` leg reconstructs the forty-column nonlinear boxes at
s=2/3,3/5,2^20/3^16 and the rank-22 theta control. The first 128
coefficients are computed in the prime field of order 2147483647.
This excludes relations only in that degree box. The `continuation_tests`
leg reconstructs the changed-boundary minor and both condensation
identities, four primitive rational-head prices, 3780 toy binary image
transitions and five binary-expansion benchmarks for broad EVI.
Every new leg runs with exact integers, rational arithmetic or the stated
finite field; no private input path, cached success or bare assert is used.

## Polynomial coefficient and image inputs

`assets/polynomial_manifest.json` names six complete coefficient modules and
twelve selected useful polynomial forms. The `polynomial_images` leg verifies
every coefficient equation, rational kernel dimension and Smith saturation;
least useful binary grades and exact indices by HNF membership; and all 99
zero-evaluation quotient directions. It evaluates each retained polynomial,
reconstructs the primitive actual kernel vector, pays both original
coefficients with their entire denominator and gcd, and recomputes the exact
infinite-source precision from the original deposits. A separate n=4
nonunit Padé control checks that formal order need not specialize with a
constant binary correction. The leg takes about five seconds on a typical
workstation and needs no discovery lattice reduction.

These inputs support
[[theory/models_computation/L11211_finite_polynomial_useful_images/_index|the finite useful-image statement]]
and the
[[research/models_computation/source_arithmetic_tools/mahler/polynomial_selection|specialization and selection analysis]].
The universal algebraic proofs and the open uniform coefficient-coset bound
are not certified by the finite table.

## Newton classes, integral degrees and actual metrics

The `newton_pivots` leg directly solves the complete rational Cramer
systems for n=1,...,5, d=n+1,...,n+4 and J=0,...,9. It checks 700
whole infinite-source valuations and 2100 low-coordinate valuations.
The complete original residue uses a certified omitted-tail bound.
This takes a few seconds; the all-binary-tape theorem is the written
proof of L11212.

`assets/newton_modules.json` names five full integer coefficient bases,
split into `newton_module_*` files for readable input sizes, their selected
Newton vectors and two primitive complete image directions per case.
The `polynomial_modules` leg checks every coefficient equation, full
rational nullity and Smith saturation. It reconstructs the binary flag
intersections and every source image HNF, then lifts each retained source
direction to an integral polynomial tuple. Entire individual denominators
and vector/pair contents are recomputed. No discovery LLL is rerun.
The five bases and selected vectors were obtained by rational kernel
construction, integer saturation and coefficient reduction; their origin
does not replace these explicit checks. This leg takes about two minutes
on a typical workstation.

`assets/newton_duals.json` names six retained bases of the exact graded
coefficient lattices, with integer dual-coset representatives and odd
primal witnesses. The `polynomial_metrics` leg proves inclusion and
index equality against the original six modules, computes the actual
specialization adjoint and its entire zero-evaluation kernel, and checks
all integral quotients by 6561Q-1024. It reconstructs Gram inverses and
both rational squared-distance bounds. The retained dual witnesses came
from nearest-plane rounding, but the verifier only needs their exact
integer coordinates. No cached inverse, decimal logarithm or optimal-CVP
claim is used. This leg takes roughly ten seconds.

The `polynomial_local` leg proves the nine comparison ideals, the five
minimum odd-constant degrees and the five wider-cap tests. Rational
rank is certified by the degree-sum upper bound and matching direct
rank modulo 1000000007. Local row elimination tracks precision, and
its pivot count must reach that exact rank. `assets/newton_degrees.json`
specifies additional finite balanced-profile inputs at orders through 14;
their polynomial approximation bases and every full kernel equation are
reconstructed over the recorded prime. `assets/newton_degree34_lift.json`
retains the original row/column subsystem and free coordinate for one
large witness. The checker solves it over Q, clears its odd denominator,
checks every formal equation, and recomputes the whole primitive pair.
This leg takes about one to two minutes. None of these finite degree
conclusions is an asymptotic coefficient-height theorem.

The `polynomial_refunds` leg constructs the two cofactor tuples in
L11214 from their definition. Its main cases are n=1,...,8,
d=max(ceil(3n/2),n+1), the first favorable shift at or above floor(9n/4),
and D=Dstar. It also checks (n,d,J,D)=(1,2,0,0),(1,5,0,0),(3,7,10,18).
These cover zero shift, a wider rank-two boundary and D>Dstar. Every
tuple's degree, odd free constant, full equations, source value and
image determinant valuation are checked. Gauss reduction of the binary
plane produces two vectors in each case; an explicit odd lift through
the two cofactor images is followed by an independent full pair
normalization. The 22 finite refunds take a few seconds. The uniform
image theorem still relies on its determinant proof, and first-minimum
growth remains open.

These inputs and methods support
[[theory/models_computation/L11215_polynomial_degree_metric_certificates/_index|the finite degree, metric and source-image statement]]
and [[research/models_computation/source_arithmetic_tools/mahler/polynomial_pivots|the useful-selection analysis]].
Every check uses integers, rationals or the stated prime field and stays
active under `python -O`. Only disposable output is written by the driver.

## Even blocks, complete fibers and confluent repairs

The `even_blocks` part reconstructs twenty actual even pivot blocks at
m=2,4,6,8 and J=1,3,5,9,13, their complete normalized contents and
selected Cramer denominators. It also computes all twenty tall-minor
gcds. `assets/even_two_blocks.json` retains five complete two-stage Schur
factorizations. At J=13 an exact sign change on (31/100,32/100) locates
an inside-unit root of the full degree-ten pivot factor. The universal
lifting bound is proved in
[[theory/models_computation/L13106_even_block_polynomial_lifting/_proof|the even-block argument]].

`assets/even_modules.json` names three complete free coefficient bases,
chunked into `even_free21_*`, `even_flag21_*` and `even_whole21_*` files.
The `even_modules` part reconstructs all 132 polynomial lifts at
(n,d,J)=(5,8,13), their complete residual equations, rational dimensions,
Smith indices and first useful binary intersections. It reconstructs
all heads from the retained free coefficients, checks the whole final
degree where imposed, and pays the full polynomial denominator,
polynomial content and individual primitive original pair. It takes
about half a minute and reruns no discovery lattice reduction.

The `even_parameter` part reconstructs the 24 full modular rank boxes
in `even_parameter_ranks.json` and `even_parameter_expanded.json`.
Full column rank certifies a zero rational space; positive modular
nullity is only an upper bound for rational nullity. The exact three-row
basis in `even_parameter_basis.json` and its full binary intersection
in `even_parameter_flag.json` separately certify the complete integral
kernel at (n,d,J,D,S)=(4,6,9,18,2), first useful grade37 and index2^61.
Every specialization denominator, whole polynomial content and source
pair is recomputed. This takes about ten seconds.

`assets/even_pair_fibers.json` retains exact rational dual changes,
image coordinates and continuous-fiber certificates for the complete
28-dimensional whole-degree module. The `even_fibers` part reads its
original basis from `newton_modules.json`, reconstructs all equations,
Smith saturation, the full image HNF, both Gram inverses and both
continuous minima. It checks the nonzero integral coefficient lower
bounds, positive-original witness, full clearing bills and the retained
specialization-zero and pair-zero ranks. The coefficient integrality
gap is not a lower bound on primitive source-pair price. The calculation
takes about ten seconds and uses no cached inverse or optimality search.

The `even_confluent` part reconstructs eight actual-source cofactor
constructions from `even_confluent.json` and
`even_confluent_repaired.json`, complete polynomial gcds, P and Euler-P
images, all original prices and four consecutive exact tail valuations.
It checks eight constant-weight degree-floor controls. Five of the
actual cases certify minimum polynomial degree in the entire rank-one
kernel, not a universal degree law. The universal extra conductor uses
the separate determinant exchange argument in
[[research/models_computation/source_arithmetic_tools/mahler/confluent_contacts|the confluent repair]].

`assets/even_positive_controls.json` retains all seven complete original
zero/cycle forms. The `even_positive` part recomputes their physical
chart pullbacks and entire primitive contents, then applies the
positive-integer nonvanishing predicate. It includes the complete
40-reset endpoint through the native fixture helper. It changes no
native occurrence or infinite-source conclusion. All six parts remain
active under optimized Python and write only disposable output.
