---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/evidence
title: "Evidence for the mixed logarithmic construction"
desc: "Exact source and collision checks plus certified midpoint integrals support the scoped corrector failures and finite mixed-channel identities."
tags: []
sources: []
created: 2026-10-27T09:03:00Z
updated: 2026-10-27T11:55:48Z
---

# Evidence for the mixed logarithmic construction

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/evidence/main.py|main.py]]: ...

***

From the repository root run:

    uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/evidence/main.py

The default and quick invocations have the same coverage and take about a
minute. Dependencies are the standard library, mpmath, python-flint, NumPy,
SciPy and the repository tools. The implementation restricts native
linear-algebra threads to one. The three formal word grammars are read from the
adjacent Hardy evidence module by a path relative to this program.
No private artifact or cached success is consumed. Optional outdir
writes only recomputed data to explicit disposable working storage.

The checked obligations are:

* Exact completed-tail pd at the source-16 cuts 0,1,2,4, at the
  even cycle-1 cuts, and at source-27 cuts 6,7,56,64. The infinite
  comparison is reduced using the maximum depth of the completed
  periodic orbit, not a guessed finite horizon.
* Five exact transient lag-collision counts, and an independent
  sum-pair reconstruction of fourth moments on five controls.
* Twenty-four primitive dyadic cycle and weighted-twist domains,
  for a=3,5 and q=3,...,14; the antipodal half-cycle identity
  is checked for q>=4.
* Twelve original-source and mixed-component controls. Polynomial
  coefficients are compared exactly in Z[z]/(z^(2^(q-1))+1),
  at q=4,5. The original forcing must hold for actual histories
  and must fail for the non-orbit controls. Antipodes are literal
  multiplication by -1, not complex conjugation.
* Exactly 699 whole-word residue/dilation identities, retaining the
  shifted terminal histories for sources 27,837799, signed 33,
  and a finite quinary history from 7.
* Interval-certified signs for the source-16 fixed-point debt,
  the source-27 primitive-cycle mean, and its increment between
  full pd cuts 6 and 7. The midpoint rule has the analytic
  second-derivative error proved in
  [[theory/g2_divergence/L4802_fixed_source_cube_coboundary_failure/_index|L4802]].
  Precision is 35 digits; meshes are 512 for the first two
  tests and 1024 at each shallow cut. All compared thresholds
  are rational, and exhausted or failed obligations exit nonzero,
  including under Python optimization.

The interval run certifies the halving residual between 409/1000
and 413/1000, the primitive residual above 117/1000, and the
consecutive-pd increment above 7/100. The finite checks do not
prove the Fourier continuation, the infinite tangent divergence,
or the desired uniform estimate; their logical roles and proofs
are on the claim pages.

## Controls and exact witnesses

| source/control | terms N | original forcing | first defect if false |
| --- | ---: | --- | --- |
| 1 | 96 | yes | none |
| 27 | 160 | yes | none |
| (4^8-1)/3 | 96 | yes | none |
| 2^14 | 96 | yes | none |
| signed 33 | 110 | yes | none |
| quinary 13 | 96 | yes | none |
| quinary 7 | 120 | yes on this finite history | none |
| quadratic x_t=4(t+5)^2+1 | 96 | no | 0 |
| doubling x_t=2^t | 96 | no | 1 |
| L4901_k1, L4901_k2, L4902 markings | 160 each | no | 0 |

The formal controls use the integer marking 2-parity_bit. They
are not the prescribed rational affine history and not a sequence
of completed seeds. Their initial word is 111, their least seed
residue is 7 modulo 8, and the prescribed trajectory from 3 is
3,5,8,25/2. Thus it ceases to be an integer orbit at time three.
The actual-source constraint cannot be inferred from that tape.

For the collision condition in
[[theory/g2_divergence/L4804_graph_lag_collision_energy/_index|L4804]],
the exact excess over 2N^2-N is:

| source | N | excess | unordered equal-lag pairs |
| --- | ---: | ---: | ---: |
| 27 | 70 | 144 | 36 |
| 837799 | 329 | 204 | 51 |
| 63728127 | 592 | 16 | 4 |
| 21845 | 16 | 0 | 0 |
| 16384 | 14 | 0 | 0 |

Finite scarcity neither contradicts eventual growth nor supplies
an infinite source-dependent estimate. Same-word injectivity
does not forbid the exact shallow pair 61,20 with lag-two
successors 46,5 and difference -15.

Exploratory phase samples of windows and dyadic credits serve only
as construction tests. They retain each original time and spatial
phase and reduce large integer exponents modulo the sampled root
order before forming angles. Their errors are uncertified; no
numerical margin from them supports a retained claim. The exact
polynomial identities and the separately enclosed time integrals
are the executable evidence here. Signed positive cycles are
accepted; no finite quinary history is called divergent or H2.

## Source-phase and coherent-filter certificates

The same entry point runs all helpers in `util/phase_*.py`; no separate
scratch script, cached moment list, or saved coefficient proposal is an
input. The mathematical owner is
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/source_phase_filters|the source-phase filter construction]],
which links claims L4805-L4812 and states the open arithmetic bound.

* Literal parity residue bijections and signed/quinary depth counterexamples;
  exact source lifts and their terminal and prefix identities on nine controls;
  the source-18 primitive degree-thirteen relation and subsequent moment gaps.
* Integer moments recomputed at N=4 through order 48 and N=7,8 through
  order 16. Rational Gauss/Radau resolvents and exact Bernstein coefficients
  prove five signs on the entire interval 0<lambda<=1, not a sampled grid.
* Order-eight logarithmic Gauss/Radau bounds with 256-bit Arb root, weight
  and logarithm enclosures. Rational orthogonality, positive disjoint root
  intervals and positive weights are checked. The Hermite remainder signs
  are proved on L4806. Exhausted or undecided enclosures fail the run.
* Cycle moment formulas compared to independent exact graph products, plus
  rational fixed-order resolvent bounds at N from 16 through 16384. The
  asymptotic failure itself is the mathematical proof of L4809.
* Twenty-four exact rational Gram minimizations and nonlinear window
  identities on full pd windows of sources 1,16,27 at scales r=0,2,4.
  The reference growth, original source cross term and curvature are all
  computed separately. Positive increments refute local monotonicity.
* Two hundred sixteen direct periodic graph-product checks on the eight
  completed controls, at N=16,64,256 and r=0,...,8. Required frequencies
  must occur at two full shallow starts, and the exact finite cost must
  obey the claimed K+2p+1 bound.
* Thirty-seven finite mass budgets, including every control on the
  source-phase page. Floating solves propose coefficients only; coefficients
  rounded to rationals with denominator 2^40 are checked by the exact
  integer autocorrelation quadratic form. The computed value, not a
  numerical optimizer residual, is the variational upper bound. The
  regularization tail N4^(-J) and ball enclosure of log(4) are retained.
  Displayed strict decimal bounds and three complete finite-window debt
  bounds are checked explicitly. The capped proposal support is distinct
  from the uncapped nested support used in the exact window theorem.

All obligations remain active with `python -O`; the shared Checker reports
each completed family and any exception makes the run fail. Optional outdir
holds recomputed moments, trials, exact identities and certified enclosures.
These outputs are disposable and never consumed as proof of a later replay.
The Gaussian lift limit, generic dyadic almost-sure statement, fixed-radial
asymptotics and periodic uniform theorem have written proofs; finite tests
only check their displayed arithmetic. L4812 remains open.
