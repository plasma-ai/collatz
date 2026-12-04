---
name: research/models_computation/moving_scale_hubs/evidence
title: "Finite evidence for moving-scale predecessor hubs"
desc: "Exact first-exit graphs, preserved counterexamples, and finite cohort tests with declared domains."
created: 2026-10-26T17:05:24Z
updated: 2026-10-28T03:23:11Z
---

# Finite evidence for moving-scale predecessor hubs

[[research/models_computation/moving_scale_hubs/_index|..]]

[[research/models_computation/moving_scale_hubs/evidence/main.py|main.py]]: ...

***

From the repository root, run:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

Allow several minutes for the full check on a contemporary workstation, using
one Python process and exact arithmetic with the repository `Checker`
harness. The residue portion also uses the installed SymPy package for
exact rational matrices; no external data or network is needed. Integer
comparisons and rational arithmetic decide every checked obligation;
floating ratios returned by helpers are diagnostics only. Failure is
nonzero, including under `python -O`.

The entry point checks:

- Exact shell and boundary-root identities, interval refinement forcing,
  finite rational residue operators, full-box Poisson equations and
  first-dip root partitions on the existing source set below 4096, with
  comparisons at A=512. The `--residue-only` option runs this portion
  alone, including the same checks in quick mode. Allow about one minute.
  It verifies the actual omitted-root and omitted-forcing witnesses,
  complete ternary landing and cross prices, the weighted-landing bound,
  explicit unresolved quinary roots and their geometric future-price
  bound. The general coupling proof and uniform estimates are not
  conclusions of these finite computations. Helpers under `util/residue_*`,
  `util/root_dip.py` and `util/fractional_return_bank.py` reconstruct
  disposable output under `output/residue/`; no cached output is evidence.

- Complete discounted and finite-height source-pair potentials, the
  heavy/light and root-corrected identities, and their exact finite
  counterexamples. The pairs-only domain is specified below; full and
  quick mode retain it unchanged.

- The actual-path and complete first-dip domains described under
  "Historical paths and original-source matching" below. This portion
  retains every original sign, actual cycle certificates and explicit
  unresolved cases; it is included in both full and quick mode.

- Complete first-boundary labels against direct walks for all three maps,
  upper heights 3 through 89, and lower heights 1, the integer square root,
  and half the upper height (duplicates omitted).
- Boundary-or-first-repeat times against direct walks at upper heights
  3 through 99 and lower heights 1, 2 and the integer third (at least 2).
- The first-dip, forest energy, two-scale energy, minimum-weight energy,
  halving-ray and primitive-vector identities on all three maps at dyadic
  heights \(2^6\) through \(2^{17}\).
- The literal \(3x+1\) short-excursion graph and selected-leaf pairing
  at those heights and all integer heights 4 through 99; the pairing
  assertion uses the heights divisible by four.
- The actual odd-cohort (P_o) inequality on the twelve stated dyadic heights.
  No eventual threshold is inferred.
- Finite-horizon diagnostics with horizon multipliers 1, 2, 4, 8 and 16
  at heights \(2^6,2^9,2^{12},2^{15},2^{18}\), including exact cycle
  detection. This does not prove (FH) for infinitely many heights.
- The 2128-height fixed mod-27 full-integer fit, and the eleven failures
  of its mod-9 comparison vector on the specified held-out domain.
- Every named witness in `assets/witnesses.json`, the complete sterile
  target tail, the conditional bootstrap constants, and the analytic
  short-horizon counterexample without a large-height enumeration.
- Eventual hits for starts and targets through 256, with exact repetition
  detection and explicit unresolved cases at the stated step/bit limits.
- The finite inverse construction of
  [[theory/models_computation/moving_scale_hubs/L5412_selected_leaf_floor/_index|the selected-leaf floor]]
  at inputs 1 through 20000 and at 84 specified integers near powers of two
  through exponent 240. It checks exact paths, box ceilings, mantissas,
  adjacent-height selection and return endpoints. The multiplicity bound
  and asymptotic floor are proved in prose, not inferred from this sample.
- The exact selected-leaf two-band identity at integer heights 4 through
  128 and the stated dyadic graph heights, including the full exit mask.
- The complete annular chain bound of
  [[theory/models_computation/moving_scale_hubs/L5413_annular_first_dip_energy/_index|L5413]]
  for all three maps at every multiple of four from 4 through 128 and
  at the stated dyadic heights. It reconstructs odd predecessors,
  counts inverse cores, includes internal cycles, and checks the exact
  first-dip diagonal and cross decomposition on 3x+1.
- The exact A=128 partition and supported-operator witnesses, and the
  finite Mersenne paths used by
  [[theory/models_computation/moving_scale_hubs/L5414_annular_transport_operator_barrier/_index|L5414]].
  The latter use t=200, 240, 300 and 400, with twelve explicit fertile
  predecessors at each height. The 48 inputs give 20 distinct supported
  entrance outputs in total; collisions are retained. These checks verify
  first-dip support, boxed returns and finite upper exits, not the
  asymptotic predecessor cardinality supplied by L5400.
- The finite first test of
  [[theory/models_computation/moving_scale_hubs/L5415_actual_weighted_entrance_tail/_index|the actual weighted entrance-tail bound]]
  with C=1 at the stated dyadic heights. Every distinct common-exit
  group size is a checked threshold; its budget is compared by exact
  integer arithmetic after clearing the ternary denominator.
- The unit cap at depths \(1,2,3,\lfloor\log_q(3A/4)\rfloor\),
  including nonzero excess, complete future transport, direct-class removal,
  and exact secondary first-dip partitions. These use 72 complete graph
  cases: the twelve dyadic heights, three maps, and selected versus
  all-annular-odd sources. The selected \(3x+1\) probe
  \(J(A)^{64}\le A^{81}\) is checked at every stated height.
- The complete ordered-pair distance of
  [[theory/models_computation/moving_scale_hubs/L5418_exit_pair_distance/_index|L5418]]
  on the same 72 cases. Direct pair enumeration, the cut sum and the local
  first-meeting sum are recomputed separately and compared. Ancestry pairs
  and all incoming depths are retained. Rational spacing thresholds
  \(\eta=2^t/(4A)\), \(t=0,1,2,3,4,6,8\), are checked whenever
  \(\eta\le1/4\), as are the cubed optimized bound and total-path bound.
- The selected \(3x+1\) finite probes
  \(Z^{128}\le A^{163}\), \(Z\le A\), and
  \(C_A(r)^{64}\le A^{81}2^{64r}\). These are finite first tests of
  [[theory/models_computation/moving_scale_hubs/L5420_masked_cut_bound/_index|an open estimate]].
  The checker also retains the failures of the constant-one exponent
  \(3/8\) at \(A=512,2048\), and the exact ancestry and long-arm counts
  at \(A=2048\).
- The floor perturbation of
  [[theory/models_computation/moving_scale_hubs/L5417_boxed_floor_slack/_index|L5417]].
  It imports the exact class vector and table definitions from
  L149's retained evidence by repository path, regenerates all 54 rows and
  denominator-\(2^{48}\) weights at \(41/64\), checks their integer
  soundness inequalities, and verifies all row margins after scaling by
  \(511/512\). The exact factor inequality certifies soundness at
  \(20993/32768\). This is a new finite certificate check, not a
  re-verification of L149's infinite box construction.
- The root-transfer exponent comparisons, the actual \(41,55\) merger,
  the \(97\) bypass of component minimum \(27\), and the complete
  \(5x+1\) minimum-event cycle. The eventual-orbit control through
  start 256 retains explicit unresolved cases; no finite trace is called
  divergent.
- The common-root family \(v=54t+47\), \(0\le t<50\), and its
  exact joint residue condition. Three-branch witnesses use Mersenne
  parameters \(t=128,160,200,240,300,400\), each with an explicit
  finite upper crossing. The bounded-basin mask witnesses use roots
  \(5,341,21845\) at \(A=2^{80},2^{96},2^{128},2^{160}\).
  Paths, selected sources, first dips, disjoint odd arms and positive
  incoming costs are checked. These samples test the construction of
  [[theory/models_computation/moving_scale_hubs/L5419_branched_distance_floor/_index|L5419]],
  not its asymptotic predecessor cardinality.

`--quick` retains every named witness and all small direct checks, reduces
the large dyadic range to \(2^6\) through \(2^{11}\), uses horizon
diagnostics at \(2^6,2^9\), and tests the phase fit only at heights
32 through 99, 512 and 2048. It does not check the full held-out failure count.

## Complete scale returns and exact potentials

From the repository root, isolate this portion with:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --scale-only
~~~

It takes about a second on a contemporary workstation, uses one process and
standard-library integer and rational arithmetic, and is also included in the
full and quick modes. No linear optimizer or floating-point certificate is
needed for replay. The
[[research/models_computation/moving_scale_hubs/exit_returns|scale-return sketch]]
states the exact identities, the open uniform cost, and the scopes of its
finite failures. The
[[theory/models_computation/moving_scale_hubs/L5437_linear_packet_amplification/_schur|packet Gram argument]]
supplies the diagonal bound and the identical-signature lower obstruction.

The checked domains and obligations are:

- Complete first exits for every original source below A, for A=256,512,1024,
  2048,4096 and each of 3x+1, 3x-1, 5x+1. Memoized labels are compared with
  independent per-source walks to an exit or a repeated value. Every source is
  resolved; this is not an eventual-orbit census after an exit.
- Full old-source transport, new-source births, absorption and the quadratic
  diagonal/cross identity on all twelve adjacent scale pairs. The new boundary
  return graph is constructed from the smaller partition and literal band
  arithmetic, then compared to independent classification at the larger scale.
  Low landing multiplicities, direct births and their linear quadratic prices
  are checked separately. Doubling rays reconstruct all source units.
- The rational quadratic candidates on those scales, fitted and held-out
  transitions kept distinct, and the exact false all-integer extension at
  A=1620. Inputs in `assets/exit_scale_potentials.json` are proposed positive
  vectors and exact comparison constants. No fitted inequality is extrapolated.
- Complete first-dip populations through clocks 8 log_2 A at A=1024,4096,
  for all three maps, with Y=floor(A^(3/4)) and sources 1<=n<2A. The checker
  reconstructs actual ages, masses, all annular visits, the Gram matrix and
  Schur row bounds. `assets/packet_schur_vectors.json` contains proposed
  positive integral vectors and named finite invariants, not success output.
- Six continuous-height Farkas certificates at modulus 9: 16 and 32 bins for
  plus and 16 bins for minus, each with all observed rows or only genuinely
  escaping rows. `assets/exit_divergence_certificates.json` retains every
  source, cutoff and rational dual weight. Every selected row is reconstructed;
  weights sum to one, every knot coefficient cancels, and the exact right side
  is negative. Escape status is independently recomputed where required.
- The four-source constant-cell contradiction at A=4096 and the three
  compatible-lift systems at (bins,modulus)=(32,9),(64,9),(64,27). The latter
  input is `assets/exit_cell_duals.json`; every row is checked against the
  explicitly stated superset of compatible child-bin combinations. Its failure
  is not silently asserted to be an actual integer cycle.

The rational proposals originate in finite positive-vector iteration or
linear optimization. The replay reads their exact values and checks the stated
inequalities afresh; it assumes neither optimality nor convergence. A larger
continuous candidate whose rational reconstruction failed is not a retained
certificate and supplies no mathematical infeasibility conclusion. All results
have author scope. No upper estimate at unbounded scales, proof of the target,
or independent tier is certified by this finite computation.

## Historical paths and original-source matching

Run this fixed domain alone with:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --history-only
~~~

Allow about a minute on a contemporary workstation. It needs only the
standard-library helpers in `util/history.py`, `util/history_checks.py`
and `util/dip.py`, the common packet arithmetic, and the explicit input
`assets/history_witnesses.json`. It uses no network or optimization solver.
The asset contains exact expected vectors, source memberships and finite
counts, all recomputed from the literal map; it is not a saved success log.
The domain is unchanged by `--quick`.

The checks cover eight members of the zero-clock family, eight prescribed
long odd-run members, and seven entire guarded-clock vectors at \(x=127\).
Actual-path panels use \(x=39,111,127,511,1023,4095,8191\) on all three
maps for 32 rounds, plus \(x=315,6651,20475\) on plus. They audit every
recorded edge, unique sinks, cycle absorption, monotone positive mass and the
exact credit account. Sixty independent original-source first-exit replays,
33 nonzero, compare the raw and transported vectors at ceilings above every
recorded vertex. A verification walk exceeding 500000 distinct vertices
fails explicitly; it never returns a completed label on timeout.

The six retained plus credit witnesses reconstruct every original member of
each positive component once its mass is at most 3, as well as the entire
remaining vector. They include the one-unit packets at \(x=1023,8191\)
and their three-round zero-credit plateaus. Seven isolated path families
use \(t=3,4,5,8,16,32,64\), including exactly 62 expanding turns and
186 actual edges in the last case. These are checked instances of the
separate all-parameter proofs, not evidence of a divergent orbit.

Disjoint triples are reconstructed at 1028 sign/cutoff combinations:
every \(2\le x\le512\) and \(x=1023,8191,20475\), for both
ternary signs. Ten full-vector first-exit replays are all nonzero. The
quinary path \(9,23,58,29\) checks that weights \(4,-1,-1\) leave
two units. No transported frontier is given fresh negative source weights.

The dip census completes every source through 8191 on both ternary maps.
On the quinary control, sources through 512 are stopped only on a repeated
value, after 2000 steps, or upon reaching \(2^{100}\). All 400 unresolved
starts are retained explicitly; upper counts add only unresolved starts not
already known to hit the target. The exact 4616/28 sterile-entry witness
also reconstructs its eight original sources. Complete eventual counts are
compared with horizon 16 at the same target, without replacing one by the other.

The path search uses certified seeds through 32, whose own exploratory
checks allow 2000 steps and values below \(2^{80}\); only actual repeats
certify a seed. Raw path extension has a \(2^{160}\) cap. On reaching
it, the observed prefix is kept and its endpoint remains unresolved.
These caps are finite experimental limits, not hypotheses in the fair-search
proof. No asymptotic credit, all-state success, hub exponent or height rate
is certified by this command. All results retain author standing.

The cap and root helpers are in evidence/util/root_cap.py, the complete
distance computations in evidence/util/pairs.py, and the three-branch
and shared-residue witnesses in evidence/util/branches.py. Their fixed
integer parameters are retained in the entry point and helpers; no
scratch files or cached logs are inputs.

The asset contains mathematical inputs: the explicit counterexample
parameters, full small component lists and fixed residue vectors. Those
vectors are finite fitting products; the checker recomputes their inequalities
and does not consume a cached success report. All graph labels, cohorts and
paths are recomputed. Helper guards explicitly raise on failure and remain
active under optimization. The batch harness reports a completed batch only
after these guards return normally.

These checks support the
[[research/models_computation/moving_scale_hubs/_index|conditional research sketch]]
and its claim cards. They do not independently verify L149's source construction, prove an
asymptotic estimate, certify the Collatz conjecture or award an independent
verification tier.

## Complete residual and profile evidence

Run `main.py --residual-only` for the fixed domains below. They are unchanged
by `--quick`; all necessary comparisons use integers and rational arithmetic.
`assets/residual_witnesses.json` contains rational expected values and finite
height parameters, which the checker recomputes from actual paths. It contains
no cached success result used as a premise. The helpers are
`util/residual.py`, `util/residual_checks.py` and `util/residual_partners.py`.

- The clipped reciprocal barrier is checked at 16365 integer pairs, with
  dyadic \(Y=2\) through 2048 and \(2\le x\le4Y\).
- Complete dense first-exit labels agree with independent source walks on
  \(3x+1,3x-1,5x+1,7x+1\), at every height 4 through 64 and at
  256, 1024 and 4096. Internal cycles and immediate high sources are explicit.
- Ten complete weighted-residual panels use \(R=8,16,32,64,128\),
  \(H=R^3\), on both ternary signs. Both the positive exit envelope
  and actual positive reward norm are compared as exact fractions. The
  histogram is cross-checked against separate signed source walks at its
  specified small source parameters and heights through 32768.
- Sixty-six finite-prefix checks use \(n=2\) through 34 on both signs.
  Every required state below \(n(n+1)\) has zero residual at the retained
  height, and the complete source maximum is recomputed to an actual repeat.
  Separate ceiling bisections check plus \(x=2,6,27,1023\) and minus
  \(x=86,171,172\). Both signs use the same upper support
  \(\lfloor(3x+1)/2\rfloor\).
- Rational enclosures for \(\sqrt2\) prove
  \(V_{1/2}(512)>V_{1/2}(128)\). The plus \(x=31\) certificate
  plateau is checked from 256 through 4096 in powers of two, followed by
  its zero value at 8192. Seventy-two complete credit identities use the
  canonical multiplier-dependent vectors on both ternary signs and the
  quinary control. The separate \(x=86\) merger pays before the later peak.
- Every whole halving formula and sharp residue-class offset is checked for
  \(1\le x\le1024\). Eight actual odd images are retained at
  \(x=27,86,127,288,511,1023,8191\) for each of the three controls.
  No cycle is removed in these fixed-prefix transports. The upper coefficient
  at 431, the smaller-profile cone obstruction and the odd-image plateau
  are checked exactly.
- The modular one-run counts at \(N=4096,65536,1048576\) are 3, 45,
  and 720. A separate direct enumeration checks the first count. Explicit
  inverse-run paths include twenty consecutive residue-class members and
  \(2^{20+486j}-1\), \(j=0,1,2\). The six-block search below
  \(64x\) uses \(x=2^k-c\), \(2\le k\le80\), on all three
  maps, reproducing 40, 42 and 36 single-source successes. Every remaining
  search is explicitly unresolved; the finite search proves no impossibility.
- Complete first-exit fibre scans for even \(k=2\) through 20 use
  \(x=2^k-1\), \(H=3^k-1\), and every original source at most
  \(b(x)\). At \(k=20\) the fibre has 10 positive and 16 negative
  sources; the earlier even cases have one of each. No infinite-family
  positivity statement is inferred.

`main.py --residual-only --residual-extended` also reproduces the larger
exploratory scopes: the complete spine fibres at \(k=22,24,26\), the
complete \(7x+1\) first-exit graph at \(A=2^{24}\) with
\(\Phi=9009\), least climber 3 and 16776632 climbers, and the iid
Syracuse subdistribution through depth 12 with every exponent capped at 40.
The last probe checks the exact mass \((1-2^{-40})^j\) and retains the
omitted mass bound \(j2^{-40}\); its two floating Fourier evaluations are
diagnostics without interval certification. It supplies no random-law
transfer to an actual integer orbit. The extended panel uses compact arrays
and one process; it can take several minutes. It is optional in the default
entry point and requires no compiler, network, solver or external input.

All decisive guards remain active under `python -O`. The finite checks
support the author-recorded consumers and their counterexamples, without
proving an asymptotic supplier or awarding independent verification.


## Branching and finite-arm evidence

The same entry point also checks the following domains, unchanged by `--quick`:

- Eight exhaustively enumerated narrow spine components with 1, 2, 4, 8, 16,
  32, 64 and 128 turns. Every permitted odd predecessor exponent is checked
  against its ordinary shortcut peak, all selected starts are enumerated,
  and the full-group minimum and source injection are checked.
- Nine complete narrow branching components reconstructed from the finished
  congruences in `assets/narrow_components.json`. Each input records a
  denominator bound, congruence depth and residue, and expected finite node,
  source and branch-pair counts. The checker reconstructs the positive integer
  root and dyadic boundary, exhausts every inverse branch, and recomputes those
  counts. The discovery search is not an assumption or a verification step.
- The complete ancestry/branch-distance decomposition, largest-group band
  bound, finite-arm recurrence and direct first-meeting pairs on 48 graph
  cases: \(A=2^6,\ldots,2^{17}\) for selected \(3x+1\), selected
  \(3x-1\), selected \(5x+1\), and all-annular-odd \(5x+1\).
  The finite cutoff equals the unrestricted fork mass on these and the
  17 sparse components; that equality is asserted only on this finite domain.
- Exact short-cutoff losses, the killed basin of 1, and the named values at
  \(A=128,2048,131072\). Large killed-basin sums use the exact local formula;
  direct pair enumeration is restricted to \(A\le4096\), and an unmeasured
  maximum arm is reported as `None` rather than zero.
- 216 constructive floor boxes: all 54 fertile classes modulo 81, with
  \(y=54,55,58,62\). The odd representative is the residue or residue plus
  81, with 163 replacing 1. Each chosen root is checked to reach 1, hence is
  nonperiodic. All recursive budgets, box peaks, leaf distinctness, fertility,
  depths and class-vector count inequalities are checked exactly. An explicit
  two-million-node guard fails rather than silently truncating a construction.
- Three-cone selected-code witnesses at \(w=1,A=2^{114}\) and
  \(w=3\cdot2^{511}-1,A=2^{627}\), with respectively 49,280 and 55,484
  ordered cross pairs and maximum used depths 14 and 20. The former is killed
  by its known cycle; the latter has a proved finite upper exit, not a proved
  divergent orbit.
- 144 exact shell/residue decompositions: depths 0 through 3 at the twelve
  dyadic heights for the two selected ternary maps and all-annular-odd
  \(5x+1\). The complete-mask first-hit polynomial agrees independently
  with direct fork counting. All four stated negative-covariance witnesses
  are recomputed, and the positive and negative remainders are retained.
- Sparse inverse-component controls for each map with 8, 32 and 128 turns;
  complete cross-height tests from \(A\) to \(A^2\) for
  \(A=64,128,256,512\). Only the separate return-below-5 diagnostic is
  capped, at 256 bits or 200000 steps; unresolved cases remain unresolved.
- Complete shortcut records through 65536, including the exact comparison
  \(M(m)^{93}<m^{256}\) for \(2\le m\le65536\). At 27 the logarithmic
  ratio exceeds \(5/2\); every other tested start is below \(5/2\).
- Exact common-root inverse-word residue distributions for 0 through 18 even
  letters and 1 through 12 odd letters, with direct brute-force agreement
  when both counts are at most 4. The counts are of words, not initial integers.

The [[theory/models_computation/moving_scale_hubs/L5428_short_fertile_boxed_floor/_index|infinite short-floor induction]]
and [[theory/models_computation/moving_scale_hubs/L5429_finite_arm_fork_criterion/_index|boundedness consumer]]
are prose arguments from the stated inputs. No finite check proves the
[[theory/models_computation/moving_scale_hubs/L5430_joint_masked_fork_bound/_index|open upper estimate]].
All explicit guards survive optimized Python execution.


## Single-height and complete-return evidence

The entry point additionally calls `util/deep_checks.py`, unchanged by
`--quick`. All inputs below live in this evidence tree or the retained
L149 evidence. There is no dependency on discovery scripts or search logs.

- `assets/boxed_243_21_32.json` retains the 162 positive rational class
  entries. The checker regenerates all rows, derives rational lower weights,
  verifies their integer soundness and the exact positive row surplus.
  `assets/boxed_81_21_32_upper.json` and
  `assets/boxed_243_43_64_upper.json` retain strict supersolutions for the
  two failed finite kernels; their *upper* branch weights are checked by
  integer powers. The all-modulus three-quarter obstruction is proved in
  L5432; finite column-bijection checks at depths 2 through 6 and the exact
  radical inequalities support its arithmetic.
- `util/single_height.py` checks all 162 fertile classes modulo 243 at
  budgets 54, 55 and 58, for 486 constructed boxes. It checks 1349 code
  inputs at four heights each: odd fertile integers through 4000 and
  fertile values \(2^k+d\), \(k=16,32,\ldots,256\),
  \(d=-1,1,17\). Distinct outputs, multiplicities, actual selected starts,
  first-dip paths, ceilings and depths are retained. Two-cone witnesses
  at \(w=1,A=2^{120}\) and
  \(w=3\cdot2^{511}-1,A=2^{633}\) give 115432 and 249528 ordered
  cross pairs, with longest arms 14 and 20. One is killed by a known cycle;
  the other has a proved finite upper exit only.
- `util/spacing.py` checks 15 complete graphs: \(A=2^{12},\ldots,2^{16}\)
  on selected ternary-plus, selected ternary-minus, and all-annular-odd
  quinary sources. Dyadic \(R\) runs from the least power of two at least
  \(4K\) through \(A/4\); an additional \(R=2144\) at ternary-plus
  \(A=32768\) retains the named aggregate packet counterexample.
  The 27 dyadic-cutoff tests and this additional test check fixed-exponent
  source intervals, good/bad fork partitions and complete future labels.
  Direct pair enumeration is also used when \(A\le4096\). Nine complete
  sparse branching components are reconstructed from `narrow_components.json`
  and checked against the same spacing estimate.
- `util/deep_return.py` checks 21 complete graphs, with
  \(\log_2A=7,9,11,13,15,17,18\), on the same three source populations.
  Its 75 ordinary first-dip cutoff tests use
  \(\min(A/4,2^{\lceil(\log_2 A)/2\rceil+j})\),
  \(j=0,1,2,3\), with duplicates removed. Packet counts are compared to
  direct full source paths. The pre-dip clock remainder is recorded
  separately and is zero only on this finite panel. The packet second moment
  and complete fork reduction are checked where their cutoff hypotheses
  apply; complete stopped occupation and signed balance are checked at
  \(R=2^{\lceil5\log_2A/8\rceil}\). Named escape, positive-defect
  and cancellation witnesses are compared exactly.
- `util/saturation.py` checks 27 complete graphs at
  \(A=2^7,\ldots,2^{15}\), with exact capped mass, monotone escape
  mass and the capped majorant. Direct pair checks run through \(A=2048\).
  Separate maximum diagnostics are explicitly unresolved after 400 bits or
  20000 steps for the comparison maps; the finite exit/cycle labels have no
  unresolved cases. The checker also reconstructs the exiting same-residue
  inverse-contraction counterexample \(2591\to3887\to5831\).

The [[theory/models_computation/moving_scale_hubs/L5438_deep_return_first_moment/_index|infinite first-moment implications]]
are proved in prose. These finite checks do not establish the
[[theory/models_computation/moving_scale_hubs/L5439_complete_return_defect_bound/_index|open signed occupation estimate]].
The quinary comparison uses its native nonempty population, and no finite
growth trace is identified with divergence. All helper guards remain active
under `python -O`.

## Complete-climber and arithmetic-cell evidence

The same entry point calls `util/transport_checks.py`. To run just this
portion from the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --transport-only
~~~

Allow about ten seconds for the full transport portion on a contemporary
workstation. Its finite guards and exact comparisons also run under
`python -O`. The helpers use standard-library integer arithmetic, rational
comparisons, and square-root or fourth-root enclosures with denominator
\(2^{40}\); the older square-root comparison uses denominator \(2^{60}\).
Floating displays are diagnostics. Coverage ratios used by checks are exact
ratios of rational root floors, whose errors are at most one root unit per
source. No solver, external data or private path is required.

The retained inputs in `assets/transport_witnesses.json` are explicit paths,
source sets, packet parameters and finite expected counts. They are checked
by reconstructing the objects; no cached success report is read. The scope is:

- Sparse complete upper-exit or cycle-minimum labels against the independent
  dense graph implementation at all upper heights 3 through 59, on all three
  maps, for 171 map-height pairs.
- Exact affine envelopes and finite-horizon counts for the three maps,
  \(k=2,\ldots,9\), and \(H=R,2R,4R,R^2\), giving 96 cases. The ternary
  free-horizon and doubled-horizon bounds and the integer exponent comparison
  are checked. The quinary cases do not assert a ternary inequality.
- Actual clocked first-dip signed witnesses at \(A=128,2048,8192\), reset
  entrance witnesses at \((A,R)=(4096,256),(32768,1024)\), and the quinary
  cycle-terminal witness \(u=5,H=256\). The source populations are rebuilt
  from distinct supported lower exits, not selected starts counted repeatedly.
  The distinct-source level vector \((289,218,192,175,1,1)\) at
  \(A=8192,R=512\) refutes a uniform level coefficient \(53/100\).
- The exact contracting climbing block from 60975, its 18-step path and
  complete future upper hit; all-odd integer image atoms at \(k=2,\ldots,19\).
- Complete counts to \(\lceil R^{8/5}\rceil\) for both ternary signs at
  \(k=14,15,16,17\), and quinary counts to \(R^2\) at \(k=10,11,12,13\).
  The first four packet maxima on and off the climbing frontier at ternary
  \(k=17\) are reconstructed separately.
- The square-root counterexample at \(R=64,H=4096\), including its exact
  eight original starts and first exit 4616. Complete ternary square-root
  variation is checked at \(k=4,\ldots,17\).
- The full initial cohort of the quarter-power monotonicity counterexample
  at \(R=32,H=32768\), including the two live endpoint arrays and exact
  fourth-power separation. Complete own-length quarter-power transport and
  low-endpoint payments at \(k=4,\ldots,17\) for ternary-plus,
  \(k=4,\ldots,15\) for ternary-minus, and \(k=8,\ldots,13\) for quinary.
  The fixed arithmetic-cell coverage profile is also checked at ternary \(k=17\).
- The full 2940-cell panel for each ternary sign: \(a=2,9,\ldots,1024\),
  \(M=1,3,9,27,81\), \(b=1,2,3,4\). It checks the parity-word bijection,
  capped averaging and the 1631 admissible contractions per sign, and verifies
  the quinary increasing pair \(\{100,101\}\to\{50,253\}\).
- Complete adaptive-cell transport at ternary-plus \(k=8,\ldots,15\), and
  ternary-minus \(k=13\). It verifies original-source conservation, complete
  absorption, stage counts, positive residual charges, the native weight-3
  packet \(175\to334\), and a rational enclosure of the total residual
  budget at \(k=15\).

`--quick --transport-only` keeps all named counterexamples and the full cell
panel. It samples the climber ranges at their endpoints, reduces the
own-length moment ranges to \(k\le10\), and runs adaptive ternary-plus
transport at \(k=8,15\). The fixed-cell \(k=17\) profile is omitted in
that reduced mode. The default entry point, without `--transport-only`, runs
this portion along with all earlier evidence documented above.

The complete future of each tested cohort is resolved without a duration cap;
each path ends at an actual upper hit or actual cycle. This is finite evidence
for the [[research/models_computation/moving_scale_hubs/complete_climbers|climber account]]
and [[research/models_computation/moving_scale_hubs/cell_transport|cell-transport account]],
not an asymptotic bound for
[[theory/models_computation/moving_scale_hubs/L5445_adaptive_residual_bound/_index|the open residual supplier]].
The infinite reductions and cell coupling have prose proofs on their claim
pages, all at author-recorded standing.

## Complete maxima, native peaks and spatial counts

The entry point also calls `util/maximal_checks.py`. To run this portion alone:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --maximal-only
~~~

This portion has the same domain with or without `--quick`. Its integer and
rational guards also run under `python -O`. It constructs every input from
the parameters below; it reads no discovery script, scratch report or cached
success. The new helpers import only the retained evidence utilities and
Python's standard library. These finite checks support
[[theory/models_computation/moving_scale_hubs/L5447_scalar_credit_maximum/_index|the scalar accounting]],
[[theory/models_computation/moving_scale_hubs/L5449_spatial_escape_resolvent/_index|the complete spatial representation]],
and the [[research/models_computation/moving_scale_hubs/peak_recursion|native peak repair]].

- Complete scalar banks for ternary-plus \(R=2^k\),
  \(k=5,8,10,12,15\), and both controls at \(k=10\). Every stage
  checks mass conservation, potential balance, running maximum and terminal
  accounting. Fourth-root enclosures with scale \(2^{40}\) certify zero
  *real* maximum excess on the ternary panel. The quinary control uses no
  ternary cells and has 855 finite upper exits and 168 cycle stops.
- The complete original-source assignment at \(R=32768\), taking the
  smallest identifiers at each extraction. It reconstructs sources
  23558,23563,23595 in the weight-3 packet at 175, the exact six-cell
  removal from mass 76 at 334, the remaining mass 16 reaching 319, and
  all later states of those same original integers through their cycle
  stops. A fractional attribution is never counted as an integer subset.
- Twelve climbing collision constructions: multiplicities 2,4,8,16 on
  \(3x+1\), \(3x-1\), and \(5x+1\). Actual positive sources,
  distinctness, words and first hits are checked. Additional complete
  finite source-window diagnostics at \(R=1024\) retain exact exits and
  cycles on each map. The \((t,o)=(12,8)\) test exhausts starts below
  256 and endpoints through 512, finding 25 nonempty endpoints and the
  exact three sources at endpoint 242. This does not sum all hitting times.
- Sixty-four odd-inverse burst lengths, twelve arbitrary-core regeneration
  witnesses, and five nonperiodic power-of-two-root paths for each of the
  unrestricted 110 and boxed 011 families. The
  [[theory/models_computation/moving_scale_hubs/L5973_boxed_inverse_weight_barrier/_index|infinite weight obstruction]]
  and [[theory/models_computation/moving_scale_hubs/L5974_climbing_residue_multiplicity/_index|unbounded multiplicity construction]]
  are proved in prose, not inferred from these samples.
- The [[theory/models_computation/moving_scale_hubs/L5972_short_cell_maximal_barrier/_index|altered-map control]]
  at \(m=4,5,6\): its explicit spine at parameters 1 through 256,
  401 admissible cells per \(m\), exact quarter-root contraction,
  finite-depth parity agreement and loss of the next-depth bijection.
  Its infinite escape conclusion comes from the proved spine formula.
- Thirteen complete capped source-peak cohorts at \(R=2^k\),
  \(3\le k\le15\), including exact enclosures proving
  \(C(R,R^3)<R^{11/8}\) on that domain. For every
  \(L=2^\ell\), \(1\le\ell<k\), the full native first-dip identity
  is checked. The quarter-transfer inequality is certified at *every*
  ceiling for all 104 pairs by exact breakpoint integration and full
  orbit resolution. Nine ternary-minus pairs at \(R=1024\) are checked
  similarly. The quinary violations at \(L=128,256\), the 37-source
  entry at 61, the 25-versus-6 level witness, and the capped-linear excess
  1840 at cap 1322 are all reconstructed.
- Three complete spatial masks: \(H=4096\) for each ternary sign, and
  \(H=32768\) for ternary-plus. Every interior count recurrence and
  quadratic weight identity is checked. Monotone Bellman iteration at
  scale \(2^{55}\) encloses positive cost, negative cost and boundary
  term at \(R=8,16,32,64,128\) for the smaller height and
  \(R=16,32,64,128\) for the larger. The final residual and proved
  expected-duration bound certify the entire auxiliary future. A finite
  iteration count is never treated as a zero remainder. Both signs of
  discrepancy and positive Green cost with zero actual exits are checked,
  as is the quinary quadratic-mass ratio \(151/101\).

The helpers are `credit_maximum.py`, `peak_transfer.py`,
`spatial_resolvent.py` and `local_control.py`. Root sums and Bellman costs
use exact enclosing integers; decimal displays in returned diagnostics
are not decision criteria. No finite check proves
[[theory/models_computation/moving_scale_hubs/L5971_native_quarter_transfer/_index|the native all-input inequality]],
[[theory/models_computation/moving_scale_hubs/L5975_complete_maximal_bound/_index|the maximal asymptotic supplier]],
or [[theory/models_computation/moving_scale_hubs/L5976_positive_spatial_cost_bound/_index|the spatial asymptotic supplier]].
The record-transfer quantifiers of L5448 are a prose argument. None of
this evidence awards independent verification or proves boundedness.

## Density and signed-exit construction

From the repository root, the isolated portion is:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --density-only
~~~

The helpers `density_construction.py` and `density_checks.py` use the same
standard-library arithmetic and `Checker` entry point. Allow about a minute
in one process with less than 4 GiB. This portion is included by the default
entry point and is unchanged by `--quick`. It has no saved-output inputs.

- Each ternary sign uses a complete functional graph generated by all starts
  through \(2^{18}\). A path not resolved within 100000 newly visited
  states or below 256 bits fails the complete-census check; neither guard
  fires. The cycles are collapsed for ancestor queries, with each original
  source retained once. Direct walks from starts through 256 check all
  targets through 8191 and the diagonal counts through 256.
- Exact finite densities at \(N=2^{16},2^{18}\) and exact \(E(a)\)
  use those same graphs. Windows are \([2^j,2^{j+1})\),
  \(6\le j\le12\), restricted to targets not divisible by 3.
  Squared moments and tail counts use integers or rationals; moments of
  orders 1.2 and 1.5 and logarithmic slopes are diagnostic floating values.
- Root, parity and affine flux identities are checked for targets
  \(1,2,3,5,7,27,31,41,127,703\), at every integer cutoff through
  \(2\max(128,T_ca+1)\). These are 4544 plus and 4540 minus
  cutoffs, including both periodic and nonperiodic targets. The incorrect
  constant root term has the retained witness \(a=X=3\).
- The same complete graphs check two pointwise spatial shortcuts. For the
  plus-map target 703 at \(x=16384\), the counts at
  \(x,x/2,\lfloor(3x+1)/2\rfloor,2x\) are \(100,45,151,200\),
  while the residue-2 count at the third cutoff is 54. Thus an exact local
  doubling exponent of 1 does not force a residue fraction of \(1/3\).
  At escape height 65536, the plus-map states 1161 and 1263 have
  \((F(b),\Delta(b))=(14,1),(19,2)\), and minus-map state 321 has
  \((2,1)\). All have \(F(255)=0\), but violate
  \(\Delta(b)\le F(b)/32\). These refute universal pointwise
  assertions; they do not refute an eventual or averaged estimate.
- Size-boundary rational enclosures at \(X=2048,8192,65536\) use
  targets \(1,3,31,703\). First-entry versus overlapping predecessor
  marginals use \(R=64,256,1024\), \(H=4096\). Fixed-depth
  predecessor lists through depth 32 use the same four targets on both
  ternary signs and the quinary plus map. Every level is checked for
  duplicate sources; repetitions across different levels are separately
  recorded. Reciprocal sums are enclosed at scale \(2^{70}\).
- Summable predecessor mass uses the two complete ternary source cutoffs,
  its exact inverse-root recurrence through target 8191, integer rounding
  enclosures at scale \(2^{70}\), and the omitted mass \(1/(N+1)\).
  The quinary control has 256 starts, a 10000-step guard and a 512-bit
  guard. Its 184 unresolved sources retain their entire omitted weight.
- Signed-exit transport uses \(x=31,127,511\), fixed blocks
  \(m=1,4,8\), and both signs. Starting just above the block support,
  at most nine doubled cutoffs check monotonic positive mass and compare
  regrouped coefficients with direct source transport. All 18 cases reach
  zero. A separate scan at \(K=256,1024,4096\) tests every
  \(x\ge2\) whose block support lies below \(K\), including
  certificates with surviving positive source paths.
- Literal ceilings \(64x,256x,x^2\), raised to the support ceiling
  when necessary, use both signs, \(m=1,4,8\), and
  \(x\in\{127,128,255,511,703,1023,1819,2047,3071,4095,6143,6171,8191\}\).
  The two linear proposals have exact failures. The 78 quadratic samples
  pass, but the complete forest shows that all their positive sources
  already have peaks below \(x^2\); this is not evidence for a new
  asymptotic cancellation mechanism.
- The disjoint affine triples use both signs at
  \(x=32,64,127,288,511,1024,4096\). Every source, coefficient and
  path identity is checked, as is the nonempty residual at 288. The
  fixed-forward-horizon obstruction is checked at \(\ell=1,\ldots,12\),
  \(x=2^{\ell+1}\), with its unique positive source.

The prose arguments of L5284--L5287 and L5979 prove their infinite identities
and conditional implications. These finite checks establish no natural
density, positive lower density, martingale law, uniform cancellation
ceiling, critical Green upper bound, or boundedness theorem.

## Signed packets and variable coalescence

Run this fixed domain alone with:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --packet-only
~~~

This portion also runs in the full entry point; quick mode does not shrink
it. It uses standard-library integers and fractions, with no numerical
optimizer at replay. The packet portion normally takes a few seconds on
a contemporary workstation.
The local implementation is in `util/packet.py` and its checks in
`util/packet_checks.py`. The sole additional input,
`assets/packet_witnesses.json`, contains exact mathematical witnesses:
rational dual vectors discovered by finite optimization, literal source
paths, affine word/congruence certificates, and the displayed packet
vectors and masses. It contains no required success log.

The checker rebuilds the source vectors before checking those certificates.
It compares the prefix formula
\(qF(x)-qF(\lfloor x/2\rfloor)-F(\lfloor(qx+1)/2\rfloor)\)
with a separate direct sum over all original sources, including zero
cycle labels and sources already above the height. It retains every sign.
The checked domain is:

- Four raw signed dictionaries, at \(x=27,31,86,288\), with upper
  indices \(81,93,258,287\). Every column of each rational dual is
  regenerated, including the price of its opposite orientation. Invalid
  numerical primal proposals are not inputs.
- All 567 native increments for \(2\le x\le64\), at
  \(H=128,512,8192\), on \(3x+1\), \(3x-1\), and \(5x+1\).
  The conditional reserve criterion and the \(H=81\), \(x=27,31\)
  contrast are checked. The paths of 107, 89 and 98 verify that the
  first reserve meeting is 20, after the positive peak 4616.
- Complete paths to a repeated integer for every source through 47.
  Opposite core vectors are recomputed at
  \(H=256,512,1024,2048,4096,4616\). The exact core dual checks all
  \(2\le y\le128\) at \(H=512,1024,4096\). The base comparison at
  81 and the three displayed growing/common-exit comparisons are also
  rebuilt from the source definition.
- Eighteen smaller-partner paths for Mersenne sources with
  \(2\le k\le80\), and their affine parity words on whole arithmetic
  classes. Five disjoint exponent classes are checked by modular
  arithmetic and their density by exact fractions. The discovery search
  is not replayed, and no absence statement about other partners is made.
- Every applicable odd \(n\le10000\) for both ternary signs in the
  first-turn switch, all even Mersenne exponents through 256, and
  1000 tests of the quinary candidate's failed integrality and rank.
  The symbolic fixed-template test examines every word of length at most
  14 and every eligible pure-odd prefix, giving 18,440 contracting
  word/prefix pairs.
- Whole signed compression at
  \(x=27,31,39,47,63,86,127,255,288,511,1023,2047,4095,8191,\)
  \(16383,32767,65535\), with basic and expanded plus, expanded minus
  and native quinary dictionaries. Seeds through 32 are absorbed only
  after a repeated integer is found, with limits \(2^{20}\) on
  height and 50000 steps. Unresolved seeds and uncovered roots retain
  their whole future. Both first positive packets and all displayed
  masses are recomputed.
- A separate source-level replay of the compressed identity in 56 boxes,
  at \(x=31,39,63,127,288,511,1023\) and
  \(H=J_x+1,2J_x+1\) for each dictionary. Thirty exit vectors are
  nonzero. Every finite-box path is resolved by exit or internal cycle;
  no finite-box case is omitted.
- Thirty-two exact members of the affine-pair height obstruction,
  \(h=5,11,\ldots,191\), and the distinct minus cycles at 1 and 5.
  Conservative versus absorbing odd transport through 64 steps uses
  \(x=27,31,86,288\) on all three maps, with each absorbed odd-cycle
  union checked for closure. The strict support obstruction uses every
  \(x\equiv3\pmod4\) through 255.
- Adaptive first-exit discounts at \(A=16,32,64,128\) on all three
  maps, with exact rational weights and complete paths. The factor-three
  comparison is checked against the undiscounted largest fibre.

These checks support the
[[theory/models_computation/moving_scale_hubs/L5286_signed_exit_cancellation/_reserve|signed reserve and common-exit lemmas]]
and the
[[theory/models_computation/moving_scale_hubs/L5286_signed_exit_cancellation/_coalescence|variable coalescence and packet identities]].
The infinite proofs and the
[[theory/models_computation/moving_scale_hubs/L5297_complete_weighted_residual/_localization|fixed-state localization implication]]
remain author-recorded arguments. No finite check supplies a uniform
terminal-packet estimate, a prescribed-height tail, a polynomial maximum,
or a boundedness theorem.

## Clocked floors and populations

Run `uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --clocked-only` from the repository root. It rechecks all486 rational time-potential rows, the320-edge slow leaf, all486 boxed samples, exact collision identities, near-critical finite words, and first-dip packets. Ternary population panels use A=1024,4096,8192,32768; quinary panels use256,1024 with unresolved complete futures explicit. All failures raise exceptions even under Python optimization. The certificate and finite input domains are in `assets/clocked_floor_9_4.json` and `assets/clocked_witnesses.json`; no cached success output is evidence.


## Complete source-pair potentials

Run this fixed domain alone with:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --pairs-only
~~~

Allow a few seconds in one process. The helpers use Python integers and
Fraction arithmetic, the existing complete first-exit classifier, and the
shared Checker harness. No solver, network, private file or scratch output
is needed. Every failed guard raises an exception, including under Python
optimization. No generated success output is read as evidence.

The exact input file assets/pair_witnesses.json supplies the original-source
cutoff, five source scales, eighteen-label norm witness, six old light atoms,
seven-source newborn-only component and rational coherent weight witnesses.
The checker reconstructs each path and partition before comparing it with
these inputs. The algorithmic finite domains are also explicit in the helpers:

- All original starts 1 through 4095 are followed. Both ternary maps stop
  at actual repetition; their largest values are 638468 and 417718.
  Quinary paths stop at repetition or first crossing of 4194304, leaving
  exactly 407 completed and 3688 unresolved. An exhausted transition limit
  raises an exception, rather than counting a source as absorbed.
- At source cutoffs 256,512,1024,2048,4096, the record-maximum path labels
  are compared with independently completed first-exit partitions.
  Complete ternary Q values and their coherent weights are exact rational
  sums. Every unresolved quinary future is enclosed by the complete pair
  tail. The signed centered quantities for quinary are only evaluated
  prefixes, explicitly marked as such, not whole-future signed bounds.
- On the four transitions, the complete Q inequalities have constants
  150,9,22 for plus, minus and quinary, respectively. The plus reinforced
  return test has constant 144. Every shared weight is identical in both
  adjacent inequalities.
- The finite potential and complete heavy birth sums use J=ceil(3k/5)
  for A=2^k. Their exact scale identity, light and remote bounds, and
  rational fourth-power certificates are checked. Both finite heavy and
  finite potential inequalities have constants 27,2,3 on these four source
  scales. F at source cutoff 4096 reaches height 1048576.
- The stronger linear-tail truncations are checked through heights
  131072,262144,1048576,4194304 for the four source scales. These are later
  heights of the same original cohort, not an enlarged source census.
- Exact doubling-ray and root-corrected residue flux identities are checked
  on complete destination components at every retained finite potential
  level. Positive merger and covariance witnesses, the false light-parent
  deletion, and the newborn-only heavy component are reconstructed.
- Every interval between the five energies is used in the exact scalar
  envelope. The plus optimum is 500183/5824 and the native control optima
  are zero. The eighteen-label unit vector has quadratic ratio at least
  17/2; the direct-source future cost at source scale 256 and height 1024
  is 6925. These witnesses have the restricted meanings stated in the prose.
- The word controls reconstruct every length-12 parity word on the 4096
  residues, and follow the actual windows [x,2x), x=256,512,1024,2048,
  for lengths 20,24,28 on all three maps. The all-odd family uses exponents
  8 through 12. Exact overshoot and bounded no-dip cycle witnesses are
  retained. The nested-mass countermodel uses A=2^(32j), j=1 through 4.

These computations support the finite clauses of
[[theory/models_computation/moving_scale_hubs/L8713_complete_pair_potential/_index|the complete pair construction]],
[[theory/models_computation/moving_scale_hubs/L8714_finite_pair_consumer/_index|the finite consumer]],
[[theory/models_computation/moving_scale_hubs/L8716_quadratic_interval_envelope/_index|the interval envelope]],
and
[[theory/models_computation/moving_scale_hubs/L8717_uniform_pair_norm_four/_index|the universal norm counterexample]].
The general identities and conditional consumers are proved in prose.
No computation here proves
[[theory/models_computation/moving_scale_hubs/L8715_finite_heavy_pair_bound/_index|the uniform heavy-component supplier]],
L8711, a polynomial record bound, quinary divergence, or an independent tier.

## Complete coalescence and fractional prices

From the repository root, the isolated portion is:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --credit-only
~~~

This portion is also included in full and quick modes, with unchanged finite
scope. Allow a few seconds in one process, within 4 GiB. The standard-library
helpers are `first_coalescence.py`, `vertex_balance.py`, `fractional_price.py`,
`fractional_center.py` and `fractional_checks.py`. The entry point uses
`tools.Checker`; helper obligations raise explicit errors and remain active
under `python -O`. No saved success output is read.

- Original sources are exactly the 4095 positive integers below 4096.
  Complete pair and fractional energies use source cutoffs
  256,512,1024,2048,4096. Two-cohort birth and discrepancy panels stop at
  2048. All ternary futures end at actual repetition. The quinary control
  has 407 completed and 3688 unresolved sources at declared height
  \(2^{22}\); complete geometric price tails are retained.
- First-coalescence banks keep all original birth pairs, merger gains and
  absorption losses. Each finite telescoping identity includes its endpoint
  term. The positive complete plus net charge at 256 and its sign reversal
  at 2048 are reconstructed exactly.
- Integer insertion runs through vertex 4095 and includes self-loops,
  two-cycle closures, annexation and absorption. Its quadratic and
  least-source-weighted energies are independently compared with first-exit
  partitions at all five cutoffs. The mass-order and zero rank credit
  witnesses at insertion 62, and maxima over every exit atom, are checked.
- Fractional powers \(v^{5/3}\) use integer cube-root enclosures of width
  at most \(2^{-32}\), with exact comparisons on both cube and noncube
  masses. Rational interval arithmetic checks the complete scale identity,
  gain/absorption bank, centered decomposition, root correction, Taylor
  remainder and the finite-height \(10A/11\), \(12A\) tail bounds.
- Finite complete return constants 3,0,4 and complete discrepancy constants
  11,5,7 are checked for plus, minus and quinary maps respectively on the
  domains just stated. They are calibrated finite constants. The positive
  corrected plus covariance and the zero-additive-error failures are checked
  by strict rational enclosures. Quinary centered signs concern the evaluated
  part only, while its full price intervals include all unresolved futures.
- The eighteen inhabited labels in `assets/pair_witnesses.json`, field
  `norm`, are resolved again from the integer map. Their common return gives
  a fractional arbitrary-input norm greater than four by an exact cubed
  comparison. No duplicate source or assumed independence enters the test.

These computations reproduce the finite comparisons in
[[research/models_computation/moving_scale_hubs/coalescence_credit|the signed-bank and vertex account]]
and [[research/models_computation/moving_scale_hubs/fractional_potential|the fractional-price account]].
The general theorem and conditional boundedness implication of
[[theory/models_computation/moving_scale_hubs/L8718_fractional_component_consumer/_index|L8718]]
are prose arguments. Neither the tests nor the complete tail bounds prove
[[theory/models_computation/moving_scale_hubs/L8719_fractional_uniform_suppliers/_index|L8719's uniform hypotheses]],
the quadratic supplier, boundedness, a control-map divergence theorem, or
an independent verification tier.
