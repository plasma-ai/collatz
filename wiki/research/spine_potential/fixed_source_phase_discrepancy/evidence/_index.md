---
name: research/spine_potential/fixed_source_phase_discrepancy/evidence
desc: "Exact checks of ordered potentials, paid-source certificates, phase and dual witnesses, bounded binary primitives and arithmetic counterexamples."
tags: []
sources: []
created: 2026-10-27T08:41:12Z
updated: 2026-10-28T01:34:39Z
---

# research/spine_potential/fixed_source_phase_discrepancy/evidence

[[research/spine_potential/fixed_source_phase_discrepancy/_index|..]]

[[research/spine_potential/fixed_source_phase_discrepancy/evidence/main.py|main.py]]: ...

[[research/spine_potential/fixed_source_phase_discrepancy/evidence/produce.py|produce.py]]: ...

***

From the repository root, run:

~~~sh
uv run --no-sync python -O wiki/research/spine_potential/fixed_source_phase_discrepancy/evidence/main.py
~~~

Dependencies are Python's standard library, NumPy, SciPy, and the repository's shared
Checker harness. The default run is the full finite check, expected to take
under five minutes on a contemporary workstation and less than 2 GiB of
memory. It writes no files. All failures return nonzero, including under
Python optimization. No cached output is a certificate.

## Coverage

- [[theory/models_computation/pair_trace/L7780_integrated_residue_sign/_index|The integrated-cone refutation]]
  and [[research/spine_potential/fixed_source_phase_discrepancy/coalesced_transport|coalesced transport]]:
  exact quartic signs at $(n,t)=(16,1245),(50,1500),(44,187)$;
  full-tail Laplace defects at the declared positive scales;
  literal max updates versus fixed cohorts through horizon 120;
  every first-period packing jump through depth eight; and every
  horizon in the complete realizer band $t\le20000$, empty at horizon
  175. Its 229,272 jumps are checked by integer comparisons.
- [[theory/models_computation/pair_trace/L7782_coalesced_period_pressure/_index|The period-pressure constants]]
  and [[research/spine_potential/fixed_source_phase_discrepancy/phase_pressure|phase identities]]:
  full periods through depth seven, all jumps and midpoints through
  depth four and selected boundary jumps thereafter; formal unit
  dilations, positive cycle witnesses, and the integer inequalities
  proving failure of both levelwise Cauchy estimators. Formal inverse
  profiles for additive constants other than one are distinguished
  from positive inverse profiles.
- [[theory/models_computation/pair_trace/L7783_few_even_bit_pressure/_index|The few-even class]]:
  all 10,699 words of lengths one through 39 with at most two even
  letters, their least positive realizers, every actual branch and
  integer bit inequality, plus the analytic-tail constants.
  [[theory/models_computation/pair_trace/L7784_realizer_bit_bound/_index|The open general bit bound]]
  has complete-period tests through depth twelve and the complete
  realizer-band certificate at $\eta\le20000$. The latter proves the
  all-source extension through horizon 34190 by the research reduction.
  All 91,517 retained positive-coefficient atoms pass.
- [[theory/models_computation/pair_trace/L7785_ordered_endpoint_window/_index|The open window bound]]:
  exactly 35 dangerous windows through depth twelve, 2,523 exact
  two-child identities, and the positive signed-correction witness.
  The all-source bit certificate does not extend this window coverage.
  The new checks live in the coalesced and phase-pressure modules and
  are called by the default entry point. They retain full scope
  with the quick flag.

- The [[research/spine_potential/fixed_source_phase_discrepancy/laplace_residue|scale-dependent Laplace argument]]
  and [[theory/models_computation/pair_trace/L7779_laplace_predecessor_domination/_index|positive-predecessor estimate]]:
  exact sourcewise comparisons on the declared horizons and controls;
  full-sum intervals proving $E_{24}(1/4)>E_{23}(1/4)$ with sources through
  256 and the complete omitted tail; the full-period positive defect
  $d_9(2^{-30})$ and its exact zero-scale polynomial. The functions use
  60-digit Decimal intervals with outward elementary-function bounds and
  directed arithmetic. Exact rational hinge comparisons cover every real
  $t\in[0,256]$ for $0\le n\le8$. The coefficient cone in $c-5/4$
  and its normalized period increment are checked exactly for
  $1\le n\le12$ on that threshold interval. Period completion proves
  the cone for all $t\ge0$ only for $n\le6$; higher depths retain an
  unchecked portion of their first period. The cutoff 256 is explicitly
  included as an endpoint. The entry point calls `util/laplace.py` and
  `util/laplace_cone.py`; no all-depth induction is checked.

- [[theory/models_computation/pair_trace/L7778_realizer_harmonic_transport/_index|The realizer and harmonic transport]]:
  exact affine companions and terminals for 27/31 at horizons 22,55,120,
  source 63728127 at 100,375,800, and the declared moving and control sources;
  canonical lifts including the zero tail through depth twelve; exact finite
  residue signs and modular pole identities in $\mathbb Q[3^{1/4}]$ through
  twelve. Rational signed-root intervals for $0\le n\le12$ include the
  proved tail after 32 complete lifts and outward rounding at denominator
  $10^{20}$; every upper endpoint is negative. Fourier-Laplace and harmonic
  hierarchy evaluations are separate floating diagnostics. SciPy supplies
  only a numerical evaluator for the analytically derived harmonic series.
  `util/realizer.py` and `util/harmonic.py` are called by the entry point.
  The [[research/spine_potential/fixed_source_phase_discrepancy/realizer_harmonic|research page states every source, horizon and failure scope]].
  No untested root sign or asymptotic supplier is certified.
- The time-Abel tests in the
  [[research/spine_potential/fixed_source_phase_discrepancy/ordered_sampling|fixed-source sampling argument]]:
  rational fourth-root enclosures for blocks $j=4,5$ and discounts
  $r=1-2^{-k}$, $1\le k\le10$, with cutoffs $2^k$ and complete tails
  from their directly detected contracting cycles. The minus-cycle
  series convergence boundary is checked exactly. The five-map samples
  $1,5,7$ are followed through 1024 steps; no infinite survivor is inferred.
- [[theory/models_computation/pair_trace/L7774_fixed_block_moment_consumer/_index|The block consumer's finite ingredients]]:
  rational root enclosures, the 27/31 coefficient dips and first repeats,
  shifted carries on all declared stress prefixes, and the original
  $I_{16}$ surviving states 122 and 46 at horizon 55.
- [[theory/models_computation/pair_trace/L7775_ordered_source_phase_sampling/_index|The ordered phase formulas]]:
  exact inverse source residues and parity lifts through depth ten;
  floating direct-FFT checks on all primitive frequencies through ten;
  sparse diagnostics through depth 192, transported covariances through
  $j=14$, and rescaled first characters through $j=18$.
- [[theory/models_computation/pair_trace/L7776_one_sided_radial_defect/_index|The residue counterexamples and radial repair]]:
  exact two-step source coefficients, the nine-step polynomial in
  $3^{1/4}$, and its positive interval-certified numerator at $999/1000$;
  floating root-filter identities through depth twelve and radial moments
  of the fixed sources below 4096 through horizon 192. The analytic
  omitted-source bound is stated on the research page. Floating roundoff
  is not certified, and no all-horizon norm or supplier is checked.

- [[theory/models_computation/pair_trace/L7750_tight_word_integer_renewal/_index|The renewal]]:
  counts through length 400, independent enumeration of tight words through
  length 15, and actual-source identities at every horizon through
  $\sigma(m)+1$ for $m=27,31,703,10087,63728127$.
- [[theory/models_computation/pair_trace/L7751_negative_carry_potential/_index|The potentials]]:
  complete word sums versus the ball formulas at depths $3,7,12$, sources
  $1,27,31,1087$ and minus-control source 5, at $r=3/2,7/4,2$;
  the tight-kernel formula at depth 10 and $r=3/2,2$;
  longer fixed-source truncations through depth 800 retaining terminal atoms.
- [[theory/models_computation/pair_trace/L7752_tight_record_reduced_payment/_index|The ordered payment refutation]]:
  the four members $k=0,1,10,1000$ of its proved arithmetic progression.
- [[research/spine_potential/fixed_source_phase_discrepancy/phase_corrector|The phase and energy identities]]:
  the original $I_{16}$ selection at $H=22,55,58,100$; exact mass and
  [[theory/models_computation/pair_trace/L7755_selected_quadratic_sign/_index|the exact positive quadratic correction refuting L7755]];
  Walsh transforms on the separately selected
  cubes for 27 and 31 at $H=22$.
- [[research/spine_potential/fixed_source_phase_discrepancy/abel_area|The Abel identity]]:
  exact coefficients of $\log2$ and $\log3$ at $H=22,55,65$ for 27
  and 31, including negative terminal dip heights at $H=65$.
- [[theory/models_computation/pair_trace/L7754_coefficient_area_through_64/_index|The finite area theorem]]:
  the analytic cutoff and all 352,268 remaining sources through $H=64$;
  also every eligible prefix of $m\in(16,32]$ and
  $3,7,703,10087,63728127$ through their coefficient dips.
- The [[research/spine_potential/fixed_source_phase_discrepancy/repairs|control failures]]:
  first area violations for $3x-1$ at $(5,74)$ and $5x+1$ at $(7,11)$;
  rational logarithm enclosures certifying their finite Abel violations;
  moving all-odd sources at horizons $20,40,80,160$; and the relaxed
  negative-center countermeasure through exponent 300.
- The [[research/spine_potential/fixed_source_phase_discrepancy/carry_lift|carry checks]]:
  exact finite dual carries, two real fibers through length 120, their
  integer-realizer mismatches, and the quotient representative example.
- [[theory/models_computation/pair_trace/L7756_logarithmic_abel_consumer/_index|The logarithmic consumer's ingredients]]:
  611 exact rank comparisons for $(m,H)=(27,22),(31,22),(27,55),
  (31,55),(703,81),(63728127,376)$; 24 geometric CDF comparisons at
  $z=1/2,31/32,999/1000,1-10^{-12}$ and
  $k=0,1,2,10,100,1000$; and $60^{40}<2\,59^{40}$.
  This fixed grid does not approximate an expectation near $z=1$.
- The [[research/spine_potential/fixed_source_phase_discrepancy/arithmetic_boundaries|arithmetic boundary checks]]:
  1,000 exact shifted identities on four map/source pairs; 2,646 eventual
  least-residue checks; the 47/143 incoming-coefficient witness; five
  complete past-word incidence comparisons; and the five compressed-carry
  words with 4, 8, 16, 32 and 64 odd-run blocks. The auxiliary collision
  search covers $N=2^k$, $2\le k\le12$, and times at most 149 only.
- [[theory/models_computation/pair_trace/L7757_factorial_area_budget/_index|FACT's finite control failures]]:
  first failures $(3x-1,m,H)=(3x-1,5,317)$ and
  $(5x+1,7,20)$, and the failed odd-child induction at $m=2^{60}-1,H=60$.
- The [[research/spine_potential/fixed_source_phase_discrepancy/valuation_corrector|valuation identities]]:
  19 original-cut and control cases, including the 27/31 dip boundaries,
  long sources through their dip or horizon 1000, and moving all-odd
  sources at $H=20,40,80,160$; exact dyadic masks and adjacent popcounts;
  [[theory/models_computation/pair_trace/L7758_absolute_burst_budget/_index|the absolute-burst counterexample]],
  its stopping time 376 and the exact payment 5126; and
  [[theory/models_computation/pair_trace/L7759_linear_valuation_corrector_obstruction/_index|22 actual integer burst constructions]],
  at all positions $0,\ldots,6$ for time 2 and $0,\ldots,3$ for time 3,
  with multipliers 2 and 3 for each.
- The positive-word odd-core calculation: all coefficient-positive words
  through length 30, 26,708,606 prefix nodes including the empty word and
  1,291,837 candidate quotients, with no return. Any integral quotient is
  reconstructed and checked against the entire ordinary orbit word.
  The descending $3\to1$ and neutral $1\to1$ returns independently test
  the formula outside this positive-word restriction.
- The retained structured source sample, described below: 45,537 ordinary
  sources and all 5,382,361 eligible prefix inequalities through their
  first coefficient dips. This is a finite sample, not an interval theorem.
- [[theory/models_computation/pair_trace/L7760_one_run_histogram_obstruction/_index|The nonlinear histogram obstruction]]
  and [[theory/models_computation/pair_trace/L7761_pointwise_factor_obstruction/_index|the weighted factor obstruction]]:
  actual source-27 transitions, full cross-multiplied polynomial identity,
  and strict integer comparisons, with no solver verdict as a premise.
- [[theory/models_computation/pair_trace/L7762_joint_root_block_abel_bound/_index|The joint-root block construction]]:
  full carry-polynomial identities on 549 distinct actual states,
  including the 27/31 dip terminals; 56 retained rational four-step
  certificates; all their nonzero feature costs, common coefficient
  caps, root disks and dyadic weights; the removed-zero derivative
  budget; and the complete 254-polynomial bank's pairwise coprimality.
  Each block inequality is reduced to an integer-power comparison.
  The minus-control cycle inequality is checked exactly as well.
- [[theory/models_computation/pair_trace/L7764_survivor_scale_density/_index|The scale reduction's finite ingredients]]:
  future-minimum coefficient ladders and full carry identities for
  $27,31,1126015,63728127,2^{55}-1$ through their coefficient dips.
  Finite ladders do not establish infinite survival.
- [[theory/models_computation/pair_trace/L7765_negative_residue_survival/_index|Negative-cycle embeddings]]:
  the complete cycles starting at $1,5,17$, their positive embeddings at
  $H=5,8,22,55,80,160$, and the complete minus-map census
  $1\le m\le2^{22}$ through 400 steps. It finds only $1,5,17$;
  this is not a global classification.
- The full inverse parity phase on every residue through 12 bits, and
  the selected cut-to-terminal telescopes on $I_{16}$ at
  $H=22,55,65,100$.
- [[theory/models_computation/pair_trace/L7767_interval_dual_obstruction/_index|The capped-dual obstruction]]:
  all 91 contiguous interval tests for source 27 at horizon 55 and cap
  three, then its nonconstant integer weighting with certified margin
  greater than $13/25$. The omitted endpoint factor is checked explicitly.
- [[theory/models_computation/pair_trace/L7766_finite_paid_corrector_consumer/_index|Finite paid-cost witnesses]]:
  eight certificates from the retained input below, all source payments,
  all live aligned blocks and both bounded binary features; the two
  exact inequalities excluding $4\delta_{1079}-3\delta_{47}$,
  with its original block weights and old dual feasibility checked first.
- [[theory/models_computation/pair_trace/L7768_binary_odd_run_primitive/_index|The binary primitive]]:
  every odd residue for bits $1,3,\ldots,15$; the rational norm
  majorant below $5/2$; all 1,360 squared Gauss identities for
  moduli $8,16,32,64$, reduced exactly by $z^{Q/2}=-1$;
  ten ordinary cores on 60 declared runs at radius $1/3$ and every
  prefix through 500 multiplications at radius $1/2$; actual odd/even
  transitions on the eight paid-certificate pairs; and the burst family
  with $K=5,11,17,23,47$ (the local failure is required for $K\ge11$).

- [[theory/models_computation/pair_trace/L7770_exact_finite_phase_optimum/_index|The finite phase optimum]]:
  eleven original source/horizon pairs, exact exponentiated primal and dual
  identities, the fixed-source conductor-energy failure, and selected-cut
  corrections on I_16 at H=22,55,65,100. Reflection tests retain both
  negative cycles and the positive I_4 domain exception.
- The exploratory aligned-core scan over m<=200000,u<=800: 289876 live
  aligned states, with no same-source repeated odd core. This is finite
  evidence only, not an odd-core injectivity theorem.
- [[theory/models_computation/pair_trace/L7772_fractional_green_boundary/_index|Fractional Green ingredients]]:
  exact valuation-profile failures at J=1,3,5,9; complete even-resolvent
  failures at J=3,5,9; the divisor-count bound through 65536; complete
  dyadic parity histograms through H=10; fixed-source and all-odd endpoint
  fourth powers; and the minus/five control comparisons. The finite Green
  experiment follows every source through 262144 to the known cycle and
  computes its convergent tail with floating point. Those weighted sums
  are diagnostics, and provide no bound on the open L7773 tail.

Mathematical inequality verdicts use integers, exact fractions, or the
outward Decimal intervals in the Laplace witnesses. The latter use correctly
rounded exp and sqrt widened by one adjacent representable value at each
endpoint, followed by directed arithmetic at 60 digits. Other displayed
decimal margins and potential values are descriptive renderings only. The logarithm enclosure uses the
atanh series after dyadic normalization, with explicit rational remainder
$2t^{2n+1}/((2n+1)(1-t^2))$ for $0\le t\le1/3$.
The code does not assume that a finite orbit prefix diverges.

The optional flag $--quick$ reduces the universal horizon to 32, retains
potential depths 22 and 55 only in the longer-path comparison, and uses
only depth 75 for the finite summed-horizon identity. It does not verify
the full L7754 statement. It also reduces the odd-core enumeration to
length 23 (367,699 nodes, 24,403 candidate quotients); it leaves the
structured source sample unchanged. Default coverage has no such reductions.
The digit-block certificate coverage is unchanged by $--quick$.
The paid-cost, phase, negative-cycle and primitive coverage is also unchanged.
The finite-optimum, aligned-core, fractional Green and Laplace coverage is unchanged.

## Exact paid-cost inputs

The input file [paid_certificates.json](assets/paid_certificates.json)
holds the eight original source/horizon pairs
$(27,22),(27,55),(31,22),(31,55),(63728127,100),(63728127,375),
(2^{22}-1,21),(2^{55}-1,54)$, their rational coefficients and nonzero
polynomial terms. Every polynomial coefficient is nonnegative.
Each term stores its integer polynomial in increasing degree order,
positive logarithm base and whether its multiplicity is divided by the
removed-zero price $e(x)+1$. No root enclosure is needed for these
nonnegative terms. The signed bounded coefficients multiply
$\log B_n(1/2)$ and $\log(n/2^{\operatorname{bit\_length}(n)-1})$.
Every negative bounded coefficient pays its complete $\log2$ range.

The checker reconstructs all ordinary states from the original source,
checks every live aligned four-step inequality and recomputes the full
source payment by rational logarithm enclosures. It checks coverage,
not a cached success flag. No numerical optimizer or discovery script
is needed to replay these witnesses.

## Exact digit-block inputs

`assets/joint_root_certificates.json` contains sparse rational coefficients
and root enclosures, not cached success reports. The polynomial coefficients
are ordered by increasing degree. A row specifies the original positive
source, requested horizon, actual number of live edges, fixed radius,
coefficient denominator, $a,b$, the two logarithmic prices and the common
bound $M$. Absent polynomial coefficients are zero.

The retained triples comprise the nine pairs
$(27,22),(27,55),(27,58),(31,22),(31,55),(63728127,55),
(63728127,100),(63728127,200),(63728127,375)$ at each radius
$9/10,19/20,49/50$; the two all-odd starts $2^{22}-1,2^{55}-1$
at horizons 21 and 54 with radius $9/10$; 26 fixed stress sources
listed in the checker at requested horizon 120 and radius $9/10$;
and source 1008932249296231 at horizon 160 and radius $9/10$.
The coverage check fails if a required triple is missing or repeated.
Each source is reconstructed from time zero. A requested horizon after
its dip does not introduce non-live block constraints.

The root finder and linear program proposed these witnesses; neither is
run by `main.py`. Its `util/digit_blocks.py` uses integer polynomial
division for multiplicities, coefficient convolution for the obstruction,
and modular Euclidean computations over explicitly checked prime fields
for coprimality. Monicity makes a coprimality certificate after reduction
sufficient over the rationals. Rational Taylor bounds certify every used
root disk. A root candidate with no positive weight inside the fixed
radius is treated as an unpriced nonnegative feature. The weight for an
eligible candidate is fixed by its disk and radius, independent of the
horizon; every negative coefficient's stored weight is checked against it.

An optional discovery command is available from the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/fixed_source_phase_discrepancy/evidence/produce.py --source 27 --horizon 55
~~~

This uses the project environment's NumPy, SciPy and SymPy, with one
HiGHS thread. Its two discovery-only helpers are `util/digit_search.py`
and `util/block_search.py`. Small examples take seconds; larger
factorizations can take longer. Proposed data goes to ignored
`output/joint_root_candidate.json`, or an explicit $--output$ path.
A rational candidate is checked on its finite blocks before reporting
success. It becomes retained evidence only after its exact inputs are
filed and replayed by `main.py`. An unsuccessful search says nothing
about feasibility outside that search. Neither entry point proves the
uniform-horizon antecedent of L7762 or the open L7763 statement.

## Exact structured inputs

`assets/structured_sources.txt` contains the sorted, unique positive
integers checked by `util/structured.py`; it is input data, not cached
success output. They were proposed by a deterministic sample with seed
7753202: 3,000 words per profile and length for lengths 40, 50 and 60;
flat odd probabilities 0.7, 0.8 and 0.9; a profile with probability 0.92
for the first third and 0.64 thereafter; and logistic probability
$1/(1+\exp(-(2.5-2j/L)))$. A proposed even letter was changed to odd
when it would cause a coefficient dip. Repeated odd-run blocks of lengths
2 through 19, with terminal flips in the final twelve positions, supplied
additional words of lengths 40, 50, 60, 80 and 120. Six calibration starts
are explicitly checked by the reader. Each word's least positive residue
realizer was then held fixed through its actual coefficient dip.

The source file freezes those ordinary integers; the evidence does not
regenerate floating-point probabilities or treat them as mathematical
premises. At every live prefix it verifies AREA using the sufficient exact
comparison

$$
\Bigl(\sum_{u<H}o_u\Bigr)1098612288669
\le\left(\frac{H(H-1)}2+H\lfloor\log_2(m+1)\rfloor\right)693147180559,
$$

or falls back to the original integer inequality. The two logarithm
constants are certified with the rational series above. All these inputs
use the sufficient comparison, with zero fallbacks; the maximum stopping
time is 886 at source 1008932249296231. An exhausted cap of 5,000 steps
fails loudly. The sample does not prove AREA or FACT for arbitrary sources.

The checks support author-recorded finite evidence. They do not confer
independent verification, prove the written infinite identities by
enumeration, or certify the unbounded area budget or L529.
