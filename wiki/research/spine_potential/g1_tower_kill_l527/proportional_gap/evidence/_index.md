---
name: research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence
desc: Exact phase rectangles, paid rational-parameter polynomial witnesses, joint integral completion and source-quotient evidence.
tags: []
sources: []
created: 2026-10-26T23:01:58Z
updated: 2026-10-30T00:18:45Z
---

# research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py|main.py]]: ...

***

## Real first pairs, separate theta conditions and flat outputs

From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --real-selection-only
```

This exact finite suite supports
[[theory/g1_tower/L10574_proportional_gap_real_first_pair/_index|L10574]],
[[theory/g1_tower/L10575_proportional_gap_two_theta_constraints/_index|L10575]],
[[theory/g1_tower/L10576_proportional_gap_flat_output_consumer/_index|L10576]]
and the source-module diagnostics in
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/real_selection|the real-selection sketch]].
It uses Python integers and exact rational, integer-matrix and finite-field
arithmetic from the repository's python-flint dependency. The test prime is
$1000000007$, coprime to both multipliers. It reads only retained files,
resolves them relative to the implementation, writes no outputs, and fails
with a nonzero exit on any failed obligation, including under `python -O`.
Floating logarithms are not used to decide inequalities or ranks.

The full suite takes approximately ten minutes with a 4 GiB ceiling on the
tested machine. Its optional `--real-selection-part` values select explicit
subdomains; their union is the full suite:

- `analytic`: three actual $h=6,a=3$ direct first pairs, exact rational
  real-tail upper bounds, scalar signs, Rouché discs and principal-part
  flags; the source-node heat counterexample; centered-digit radial
  counterexamples at $N=1,2,6,21,88,200$; both actual $h=12$ grouped-to-direct
  transfer failures, including all five residual polynomials.
- `pade`: the two separate theta necessary systems at the fifteen parameter
  tuples in `pade_cases.json`, including both multipliers at
  $h=18,24,30,60,120$, $d=10h$, $\ell=\lfloor17h^2/10\rfloor$.
  Every polynomial reduction is checked for module membership, determinant
  and predictable shifted degrees; a dense matrix independently checks the
  $h=6$ cases. Integer enumeration checks the numerator-degree bound at
  $h=6,12,18,24,30,60,120$.
- `flat`: both entire $h=6,a=3,d=14,g=36$ input tuples, all five formal
  equations, the scalar coefficient gap, exact real constant dominance,
  both separate rational theta identities, complete original normalizer,
  full scalar content and primitive bank valuations/heights. It also checks
  every row of the full rank-65 integer kernel, certifies primitivity by
  column Hermite reduction and full rational dimension by matching upper
  and good-reduction lower ranks, and recomputes the constant-image gcds for
  gaps $1,18,36,54,72$ through unimodular Hermite reductions. Finally it
  reconstructs the $5189$ by $14520$ affine matrix at $h=12,d=120,g=144$
  and proves its full rational row rank by reduction.
- `profiles`: six-output convolution ranks at $h=6$ and
  $d=20,40,59,60,61,69,70$; at $h=12$ and $d=119,120,180$; the three
  degree-cut ranks at $(h,d)=(6,60),(12,120)$; and the full polynomial
  image at $h=12$ with all six large-degree lifts substituted into the
  defining source matrix. These profiles are finite-field data, not
  rational rank equalities or cheap integral lifts.

`--quick` omits the $h=60,120$ Padé and degree-enumeration cases, the
$h=12$ affine flat matrix, and the $h=12$ profile/image cases. It explicitly
reports reduced coverage and does not certify those omitted statements.

Required new assets in `assets/real_selection/` are:

| Input | Mathematical role |
| --- | --- |
| `full_kernel_h6_d14.json.gz` | Complete 65 by 1200 integral basis, encoded as hexadecimal integers in compressed JSON; every defining equation, rational dimension and saturation obligation is rechecked. Stored with Git LFS because it exceeds 1 MB. |
| `flat_h6_g36.json` | Two exact input tuples and their expected complete scalar prices; defining equations and reported prices are recomputed from the sources. |
| `constant_images.json` | Expected full-lattice constant-image generators and ranks, recomputed by exact integer Hermite reduction. |
| `pade_cases.json` | Exact finite parameter tuples and expected dimensions/degrees, recomputed from the two sparse theta series. |

The analytic part additionally consumes the existing `assets/scalar_fibers/`
polynomial inputs and `assets/taylor_quotient/jets.json` and
`even_polynomials.json`. It reconstructs the pairs and residuals rather than
treating their stored values as certificates. The implementations are
`util/real_selection_checks.py`, `util/selection_pade.py` and
`util/selection_profiles.py`. The internal `util/selection_worker.py`
runs selected subdomains in sequential processes so large finite matrices
release their memory before the next check; it does not change the input
domain or arithmetic obligations.

The uniform tail, avoidance and conditional-consumer arguments are the
proofs on the claim pages, not extrapolations from this suite. Positive
modular nullity does not certify rational or source feasibility; full
modular column rank does certify rational nonexistence in the stated
domain. Full affine row rank supplies rational feasibility, with no useful
integer coefficient-height bound. No fixed-tape exclusion or promotion of
verification tier follows from these finite checks.

## Phase rigidity and rational-parameter polynomial descent

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --phase-polynomial-only
```

This selection supports
[[theory/g1_tower/L10561_proportional_gap_phase_irrationality/_index|L10561's conditional phase equivalence]],
[[theory/g1_tower/L10562_proportional_gap_rational_parameter_price/_index|L10562's complete polynomial price]] and
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/polynomial_descent|the finite tests and failures]].
It is included in the default full entry point. Allow five minutes, one
thread and 4 GiB. Arithmetic is exact Python/python-flint integer, rational,
number-field, polynomial, HNF and prime-field arithmetic. The continued
fraction tests use certified rational real-tail intervals. No decimal log
or floating lattice reduction determines acceptance. Every check remains
active under optimized Python; no files are written and no external input
is needed.

The retained inputs are in `assets/phase_polynomial/`. The two
`phase_h*.json` files contain the exact full HNFs, real intervals and
nearest fractions; the check reconstructs all of these and verifies the
cyclic roots independently. `paid_pair_h12_a3.json` holds two original
integer input vectors, complete output contents and primitive affine
outputs. The two `polynomial_pair_h6_a3_d*.json` files hold explicit
integer coefficient tuples and their actual input vectors; the degree-two
file also retains a pair obtained by integer reduction after evaluation.
`kernel_h6_a3_d2.json` holds the 120 formal kernel rows used to certify
rank 75 after evaluation. The two `adjugate_h6_a*.json` files hold the
degree-104 coefficient tuples and their fully paid original-source inputs.

These witnesses were obtained by exact source construction and integer
lattice reduction, or by polynomial adjugates as specified by their names.
Their discovery basis is not presumed canonical, and its reduction need
not be rerun. The entry point independently reconstructs the sources and
checks the retained coefficients against their defining equations. Cached
success summaries are never acceptance inputs.

| Checked domain | Exact obligations |
| --- | --- |
| Normalization and constants | All safe windows at $(a,h)=(3,6),(3,12),(3,18),(5,6)$; exact normalizer exponents, rational bounds on the useful allowance, the five-equation count countermodel and both cyclic controls. |
| Actual phases | Full scalar HNF at $a=3,h=18,30$, both cyclic root joins, original-bank precision, exact real-tail intervals and exhaustive continued-fraction exclusion of the two finite expanded rectangles. |
| Original-source pair | The $a=3,h=12$ pair: all input coordinates, five descent equations, integral scalar outputs, full coefficient content, independence, original weighted price, ordinary height and two independent bank calculations. |
| Polynomial tuples | All retained degree-one and degree-two pairs, including the evaluated pair; exact coefficientwise descent, specialization and full input/output costs. All 120 retained formal rows satisfy the equations, and their evaluated inputs have certified rank 75. A nonzero multiple of the primitive specialization polynomial supplies the point-zero counterexample. |
| Coefficient matrices | Global integer-entry bound at $(a,h)=(3,6),(3,12),(5,6)$. Ranks modulo the verified prime 1000003 at $(a,h,d)=(3,6,1),(3,12,3),(3,18,6),(5,6,1)$ and their preceding degrees. Saturation of row or column counts certifies the asserted rational ranks. |
| Adjugate sections | Both retained $h=6$ pairs, at $a=3,5$: all five formal polynomial identities, exact source evaluation, full coefficient and input prices, primitive outputs and independence. |
| Paid failures | Every adjacent determinant and individual inverse at $(a,h)=(3,6),(3,12),(5,6)$; vertical-output obstruction, every clearing denominator, complete primitive output and scalar rank. |

`--quick` omits the $h=30$ phase, the $h=12,18$ modular-rank cases, and
the $h=12$ inverse/determinant probes; it retains every saved integer input
witness and both controls. No finite check proves the cofinal source
estimates, the fixed-base gcd premises, irrationality, cofinal scalar
escape, or the target. The conditional and general statements are proved
in the named claim arguments at author standing.

## Actual scalar output, cyclic jets and determinant content

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --scalar-output-only
```

This selection supports L10557-L10559 and tests the instances motivating
the open L10560. It reconstructs every source and integral module from
definitions; it reads no caches, private paths or external inputs and writes
no files. All acceptance equalities and inequalities use exact integer,
rational, field, HNF or Gram arithmetic. Floating Cholesky proposes basis
changes only; exact unimodularity and rational Gram calculations certify
the resulting bounds. Decimal logs are descriptive. Explicit exceptions
remain active under optimized Python. Allow fifteen minutes, one thread
and 4GiB. The default full entry point includes this suite.

| `--scalar-output-part` | exact coverage |
| --- | --- |
| `algebra` | 24 converted-shift identities, 40 squared projected-character identities and 12 projected-cofactor identities, including both multipliers. |
| `content` | Six full scalar determinant-content divisibilities and six multiplier-place unit calculations; 18000 finite cyclic-group root choices and 68 prime-power cases, eleven with nontrivial powers. |
| `cyclic` | Eight valid actual-source jet congruences, including a second-order jet and the bad prime19; the h12 boundary failure; complete h18/h30 scalar HNF phases and the a5 control, including pure-dyadic counterexamples. |
| `profiles` | Complete safe rank35 and rank2 quotient metrics, exact inverse-Gram bounds, original-bank margins and rational real-tail/local escape at (a,h)=(3,6),(3,12),(5,6). |
| `joint` | Complete projected degree4/5 source indices, primitive rank120 kernel and rounding bound, and exact new original-Q35-to-pair and pair-to-triple norm factors. The 2^24 full polynomial real inverse is consumed explicitly from L10554, not independently replayed by this selection. |
| `all` | All domains above, the default for this selector. |

`--quick` omits only the h12 profile/slab case. None of these finite checks
proves the fixed-base gcd theorem, cofinal phase/shape, integral covering,
or the target. General conclusions are carried by the claim proofs and
their explicit premises. The projected lift does not extend the finite
rank55 factor to other orders or metrics.

## Joint completion and output escape

From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --joint-completion-only
```

This suite supports L10551-L10556 and the finite data in
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/joint_completion|the joint construction]] and
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/directional_escape|the directional argument]]. It reconstructs
all inputs from source definitions with exact Python/python-flint integer,
rational, field, HNF and Gram arithmetic. No external inputs, saved success
logs or private paths are read; no files are written. The full selection
is included in the default entry point. Allow roughly fifteen minutes,
one thread and4GiB. Decimal logarithms only describe exact quantities;
every acceptance inequality is checked before logarithms. Explicit
exceptions and Checker checks remain active under optimized Python.

| `--joint-completion-part` | exact checked domain |
| --- | --- |
| `multipliers` | Dimensions15 and14, three rank19 constraint minors and scalar nullspaces, all nineteen two-descent restrictions. |
| `degree` | All ten residual ideals at h6,a3 and5, independent leading rows, and the five exact away-2a indices exceeding2^127 in each control. |
| `real` | Complete normalized grid polynomials at a3 and5,r2,5,10; every node value and evaluation at beta. |
| `joint` | Complete integral coefficient modules at(a,h,D)=(3,6,4),(3,6,5),(5,6,4), all-prime intersection indices, five-equation descended indices, original A image and independently evaluated polynomial witnesses. |
| `kernel` | Exact primitive kernels at a3,h6,D4 andD5, unimodular coefficient reductions, determinant distortion and covering bounds. At D5 verify the real lift normal equations and exact rational inequalities trace(T)<2^24, kappa^2<2^210 and the original quotient-to-source trace<=2^1554. |
| `slab` | Original quotient, integral outputs, raw HNF and saturated dual pencil at(a,h)=(3,6),(3,12),(5,6). Check original-bank dyadic precision, full content, rational real-tail enclosure, every tested uniform slope certificate and multiplier-prime escape. Full-dual basis and kernel lengths are diagnostics, not exhaustive enumeration. |
| `all` | Every subdomain, the default for this selector. |

`--quick` omits only the h12 slab case and reports that reduction. Finite
indices and operator inequalities are regenerated, not inferred from the
rounded tables. The general primitive-kernel and real-inverse conclusions
follow from their written proofs. This suite proves no cofinal containment,
useful integral covering theorem, source-direction estimate, Q55 or tape
exclusion. The a5 case retains its away factor49; its real theta series
converges, but its original value-height surplus is negative.

## Mixed-source gluing and fully paid interpolation

From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --mixed-gluing-only
```

This suite supports [[theory/g1_tower/L10546_proportional_gap_quotient_layers/_index|L10546 the exact quotient layers]],
[[theory/g1_tower/L10547_proportional_gap_source_divisors/_index|L10547 the coordinate divisors and field action]],
[[theory/g1_tower/L10548_proportional_gap_scalar_exponent_barriers/_index|L10548 the indices entering the scoped scalar barriers]],
[[theory/g1_tower/L10549_proportional_gap_mixed_source_interpolation/_index|L10549 the forced boundary and full mixed-product congruences]] and
[[theory/g1_tower/L10550_proportional_gap_integral_interpolation_price/_index|L10550 the complete source and descended-index prices]].
It is included in the default full entry point. Allow roughly twenty minutes,
one thread and4GiB. Inputs are reconstructed from the source definitions;
there are no external inputs, cached certificates or file writes. The helpers
use exact Python and python-flint integer, rational, polynomial, HNF, Smith
and Gram arithmetic. Explicit exceptions and Checker predicates remain
active under optimized Python. Decimal logarithms and elapsed times are
only descriptions of exact quantities; they do not determine acceptance.

`--mixed-gluing-part` selects one explicit finite subdomain:

| selection | exact finite coverage |
| --- | --- |
| `algebra` | At (a,h)=(3,6),(3,12),(5,6), reconstruct128 boundary forcing checks,200 source graph congruences, compressed multiplier and A-correction representatives, original and compressed full-grid interpolation and both compressed parity grids. Every product congruence is tested with its full multiplicity. Recheck offset reflection and both actual cyclic bank charts. |
| `divisors` | At the same three instances, prove the one-source determinant identity numerically, reconstruct n_A,d_h and the full HNF A-null lattice, check every coordinate dividend, the repaired index and Smith exponent, O stability, twenty independent t multiples and their factor2 norm bound. Reconstruct both full coordinate projection ideals. |
| `fibers` | At a3,h6/12, construct an integral rank40/rank15 dual splitting and exact original-metric Gram blocks; check the determinant identity and every specified fiber lower bound. At h6 test1560 signed pairs; at h12 only the forty basis fibers. |
| `lines` | At (a,h)=(3,6),(3,12),(5,6), rebuild complete actual intersections of balanced original/compressed full-grid and compressed parity interpolation lines. Check the parity Vandermonde formula and its agreement with the Gaussian kernel; compute both intrinsic line and additional membership costs. |
| `matrix` | At a3/5,h6, increasing and center-out orderings of the ten-node A-dependent polynomial module; reconstruct all three actual source-line intersections, full indices, five-dimensional image indices, descended indices, local2a orders and joint-saturation volume. |
| `jets` | At a3/5,h6, start joint interpolation from each Taylor shear J=12,24,30; pay the same complete source and descended indices. |
| `bezout` | At a3/5,h6, every one of the ten residual ideals has an exact image basis certified in both directions, an explicit Bezout representation of a short generator, its principal index, displayed coefficient size and combined polynomial degree. The diagnostics do not replace the field pivot or assert an integral matrix completion. |
| `all` | Every subdomain; this is the default for this selector. |

`--quick` omits h12 divisor, fiber and line-cost cases, and prints that
reduction. It retains every algebra, matrix, Taylor-shear and Bezout test.
No finite selector proves the fixed-base gcd theorem, a cofinal lattice
shape bound, a useful integral completion, Q55, or the fixed-tape target.
The cofinal conclusions follow from the written proofs and named premises.

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/mixed_gluing_tests|The finite gluing and divided-lattice tables]]
and [[research/spine_potential/g1_tower_kill_l527/proportional_gap/integral_interpolation|the paid interpolation tests]]
state the mathematical consequences and exact limits.

## Source moments, arithmetic dual lifts and finite theta shears

From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --gluing-only
```

This suite supports
[[theory/g1_tower/L10542_proportional_gap_first_source_ideal/_index|the first-source ideal estimate]],
[[theory/g1_tower/L10543_proportional_gap_first_source_null_cost/_index|the A-null input barrier]],
[[theory/g1_tower/L10544_proportional_gap_arithmetic_dual_lifts/_index|the exact arithmetic-lift formulation and its finite certificates]], and
[[theory/g1_tower/L10545_proportional_gap_taylor_line_cost/_index|the Taylor-line cost barrier]].
It is included in the default full entry point. Allow roughly ten minutes,
one thread and4GiB for this selection. All inputs are reconstructed using
Python integer and python-flint rational, polynomial, HNF and Gram arithmetic.
The checks write no files and read no private paths, saved success logs or
external data. Explicit exceptions and Checker predicates remain active
under optimized Python. Decimal logarithms are descriptive; inequalities
used as finite certificates are checked on exact rational quantities.

The optional `--gluing-part` flag selects one of these explicit subdomains:

| selection | retained finite coverage |
| --- | --- |
| `moments` | 714 local cases modulo p^28 at p=3,5,7,11,13,17,19 and residue order at most12; 581 have positive common valuation and204 test the large-t equality. Five actual common moment ideals, six safe first-source ideals, the rank19 fixed multiplication-stabilizer matrix, offset reflection and the two cyclic bank charts are reconstructed. |
| `fibers` | At (a,h)=(3,6),(3,12),(5,6), two prescribed B pairs have exact integral lifts and certified lower bounds over all their A lifts. The same instances give three saturated rank35 dual cuts with exact positive minimum lower certificates and full directional ideal prices. |
| `shears` | At a=3,5 and h6, cutoffs0 through56 give855 primitive source rows each. Every physical source and both local divisibility bounds are checked; the first21 consecutive shears have rank55 modulo2^61-1. |
| `heights` | At (a,h)=(3,12),(3,24),(5,6), reconstruct the full fractional B ideal, its metric coefficient gain, and three paid projective-height lower bounds. At a3,h12/24 reconstruct pair eliminants with every denominator and the identically zero full-transfer eliminant. |
| `all` | Every subdomain above; this is the default for `--gluing-only`. |

The common moment-ideal instances are (a,h)=(3,6),(3,12),(3,24),(5,6),(5,12).
Safe first-source ideals use a3,h6/12/24/36 and a5,h6/12. Their exact
multiplier exponent is K0 and their scalar two-part is at most2. The
retained a3 residual scalars are95,28405,181713054352765 and
5161559308890289825, respectively. These are finite values, not an
asymptotic estimate. The cyclic chart tuples (a,eta,d,g,M) are
(3,-1,2,1,1) and(5,1,2,3,1); all tested minors of orders2 through5
vanish there.

`--quick` omits h12 fibers and cuts, the a3 projective-height cases and
the h24 transfer test; it retains every moment and shear test and prints
that reduction. Neither full nor quick coverage proves the fixed-base
gcd theorem, Q55, a uniform gluing distance, or a fixed-tape exclusion.
The all-order results follow from their proofs and explicit premises.

## Residual module and covolume

From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --covolume-only
```

This suite supports
[[theory/g1_tower/L3699_proportional_gap_quotient_covolume/_index|L3699]].
It is included in the default full entry point; `--quick` does not reduce
this selection. Arithmetic is exact rational polynomial, number-field,
integer HNF and local-valuation arithmetic through python-flint and Python.
It imports only the retained `util/asymmetric_*` and `util/covolume_*`
constructors, writes no files, and has no cache, private path or external
data dependency. Explicit exceptions and Checker predicates remain active
under optimized Python. Allow several minutes, one thread and4GiB.

The covered clauses and finite domains are:

- Thirty DET, ADJ and LEFT identities for a3 and5, including unequal
  cutoffs and endpoints; three direct field-norm comparisons with the
  factorized determinant norm.
- Twelve scalar-annihilator instances and459 integral collision-removal
  identities, over the exact rational parameter pairs and lengths in
  `covolume_residual.py`; denominator support is checked as well as equality.
- Sixty-two formal mixed collisions at (h,D)=(6,1),(12,2),(24,4),
  q=2 or5/3. Polynomial gcd, coefficient rank and reduced source determinant
  are reconstructed. The h6,n1 rank-two insufficient-degree control is
  retained, so the proof uses h>=12.
- One hundred eighty local prime-power cases at h12,24, q2,
  p=5,7,11,13,17,19,31,37,47,59, three collision indices and perturbation
  orders1,3,7. DVR elimination is compared with all maximal minors on the
  specified h12 subdomain. Thirty-six further deep-period cases use
  q=1+p^3 or-1+p^4 at p5,7 and perturbation orders1,4,9.
- Actual source-image HNF at h12,24,36,48, with exact integrality,
  multiplier order and hybrid-index divisibility; residual indices49
  and1527618936371880625 are checked exactly at h12 and24. Fixed-seven
  determinant costs are reconstructed too.
- The dyadic quadratic coefficient111761/225, checked by exact second
  differences at h60,120,180,240. Displayed ordinary logarithms are
  diagnostics; the asymptotic estimates are proved on the claim pages.
- Eighty-six mixed-factor parameter tests at a3,5 and
  n=-20,...,20,50,100; the a5,p7 next-nearest obstruction; and the actual
  h12 six-window conic counterexample modulo65537.

These finite checks do not prove the external power-gcd theorem, its
weighted asymptotic consequence, Q55 or the fixed-tape exclusion.

## Separate finite quotient and mode tests

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --quotient-h36
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --dual-source-h 12
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --arch-modes-only
```

These are explicit selections, not additional default reduction work.
The h36 check rebuilds the entire source image and exact rank55 Gram
matrix, checks every unimodular reduction, pays integer lifts and both
coefficient heights, and requires complete margin at least2. It permits
at most70 passes and stops as soon as the exact certificate passes.
Allow about ten minutes, one thread and4GiB. A two-bit finite margin
does not imply a cofinal theorem.

The dual selection accepts h12 or24, reconstructs the same quotient
without cache inputs, and verifies minimum-norm and integral ambient
extensions. Their B components agree exactly; all55 tested vectors have
nonzero B components. Approximate reduction only proposes integer basis
changes; the rational metric checks them. Allow several minutes for h12
and longer for h24. This refutes only the proposed finite vanishing rule.

The archimedean selection is explicitly numerical: mpmath at90 decimal
digits computes all twenty embeddings, h12,24,48 and central windows0,1,2.
It uses finite A and convergent tail sums, never the dyadic bank. Its
relative errors and condition numbers are diagnostics with no rigorous
interval enclosure. The regular-frame theorem is proved by the finite
product expansion on the
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/archimedean_source_modes|mode page]],
not certified by numerical agreement. It supplies no Q55 estimate.

## Asymmetric windows and the integral source quotient

From the repository root, the complete selected replay is:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --asymmetric-only
```

The suite is included in the default full entry point. It retains the exact
constructors in `util/asymmetric_*.py` and the two necessary integer inputs
in `assets/asymmetric_h24_pair.json`. It writes no files and does not read
scratch or cached success output. Checks use explicit exceptions and Checker
predicates, so optimized Python retains every obligation. Use one computation
thread and4GiB; the exact quotient matrix and its reduction at h36 dominate.
The full replay is intended to take minutes, while the retained positive pair
is checked directly without rebuilding its200-dimensional ambient basis.

The covered mathematical obligations are:

- [[theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_index|L3693's exact asymmetric construction]]:
  78 value, multiplier-order, complete-scale and ordinary-norm cases at
  h3,4,6,8 with(a,eta)=(3,1),(3,-1),(5,1); ten normal-form families through
  h16 and sixteen local full-source relations through h40; complete transfer
  identities and exact integer images on the macroscopic sequence through h48.
- [[theory/g1_tower/L3694_proportional_gap_sublinear_window_barrier/_index|L3694's finite normalization checks]]:
  seven canonical-kernel covolume constructions through h64 and the separate
  individual-content lcm scan through h60. These do not prove its asymptotic
  source-ideal estimate or remove its stated Subspace-Theorem premise.
- [[theory/g1_tower/L3695_proportional_gap_integral_source_quotient/_index|L3695's quotient and lifting constructions]]:
  local multiplier-ideal HNF, integer source relations and exact-checked
  weighted changes through h36; rational quotient Gram constructions at
  h6,12,36 and the a5,h6 control; the independent exact Gram-determinant and
  image-index equality at h6,12. Returned basis norms are exact upper
  certificates, not computed successive minima. Every integer lift and
  coefficient bound pays all input coordinates.
- [[theory/g1_tower/L3698_proportional_gap_endpoint_minor_ideal/_index|L3698's three failed source-minor shortcuts]]: adjacency at h6 misses
  2^54 times126735288001; adding endpoint triples misses49 at h30; adding
  shifted endpoint triples still misses49 at h36. Full O-ideal HNF is used,
  with all intermediate cases and a5 controls at h6,12 retained.
- [[theory/g1_tower/L3696_proportional_gap_mixed_factor_bezout/_index|L3696's uniform local Bezout identities]]:
  both identities at n=-20,...,20,50,100 for a3 and5, full coefficient
  denominators and both fixed inverses of denominator7. There are172 mixed
  identities; a count is a coverage statement, not an asymptotic warrant.
- The h24,m86,delta=-4,...,5 asset contains two actual integer input vectors.
  Replay recomputes the finite field forms, five descent equations, complete
  primitive gcd, independent original-bank residue, one-norm and triangle
  bound for each row, then checks output independence and margin at least26.
  The saved coefficients are witnesses, not success flags. Missing inputs fail.

The optional `--quick` reduces transfer and quotient-covolume orders to h6,12,
local multiplier ideals to h6,12, and quotient reductions to h6 and its a5
control; it omits the canonical-covolume and individual-content scans.
All78 formula cases, ten normal-form families, sixteen local relations, all
minor counterexamples, all172 Bezout identities and the explicit positive
pair remain included. The exact counterexamples and the live continuation
are explained in
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/quotient_gluing|the quotient-gluing sketch]].
Neither a finite positive margin nor a failed finite reduction proves or
refutes the open cofinal estimate
[[theory/g1_tower/L3697_proportional_gap_macroscopic_quotient_bound/_index|L3697]].

## Exact reverse structure and reciprocal content

The complete selected replay is:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --reverse-structure-only
```

This suite is also included in the default full entry point. It reconstructs
all inputs from integer formulas, writes no files, and needs no scratch or
cached success record. All obligations use explicit exceptions or Checker
predicates and remain active under optimized Python. Allow about three minutes,
one computational thread and 4 GiB; polynomial gcd elimination at order 60
dominates. All complete denominators and coefficient gcds are paid.

Coverage is:

- [[theory/g1_tower/L3692_proportional_gap_hp_cofactor_normal_form/_index|L3692]]:
  90 full polynomial cofactor identities and 30 exact neighbor syzygies;
  24 independently convolved field values, including the m=2h boundary, and integral coordinate norms;
  the zero-projection counterexample and both actual constant-depth cycles.
  The 205-pattern sparse families at h=1,2,3,4,6,8, both controls at h=2,4,
  225-pattern aligned families at h=2,3,4,6,8,12 and all twelve six-window
  families are rebuilt, with every descent equation and final bank value checked.
- [[theory/g1_tower/L3688_proportional_gap_reverse_exact_value/_index|L3688]]
  and [[theory/g1_tower/L3690_proportional_gap_reverse_adjacent_pair/_index|L3690]]:
  500 first-source and 480 combined covariance identities, six standard and
  three nonsingular shared output shifts; 73 contact/cofactor/value/determinant
  identities spanning all ten phases and 24 boundary cases; five reduced
  pairs with actual odd integral lifts and full row two-content adjustment.
  LLL selects finite pairs; no global minimum is certified by that selection.
- [[theory/g1_tower/L3689_proportional_gap_reverse_cofactor_divisor/_index|L3689]]:
  complete modular polynomial gcds at q=4,8,12,16,20,24,32,40,48,60.
  Exact fraction-free elimination reconstructs signed maximal cofactors,
  checks their kernel, divides the forced polynomial and takes their full gcd.
  Nonzero leading coefficients justify the characteristic-zero upper degree.
  Specialized full integer cofactors at q=8,16,24,32,40,48,60 and two
  multiplier-five controls pay all content; complete final outputs at q=32,40
  are evaluated independently in the original compatible bank.
- [[theory/g1_tower/L3691_proportional_gap_reciprocal_barrier/_index|L3691]]:
  22 scalar reconstructions include twelve deliberately exceptional cases,
  the m=53,q=3 counterexample and both controls. Twelve additional q=m
  endpoint cases check exact values and full gcds. A separate field-based
  reconstruction checks 444 cases, including 412 regular exact denominator
  formulas and 32 exceptions, plus two near-reciprocal degree choices.

The quick option explicitly limits sparse/aligned orders to 2,3, windows to
h=3, symbolic and specialized cofactor orders to at most 24, and omits the
q=32,40 final outputs. It retains all contact identities, five paid pairs,
all reciprocal cases and the 444-case scan. The all-order arguments are
mathematical proofs on the claim pages, at author tier 0. Neither a finite
positive margin nor a finite negative margin establishes a cofinal conclusion.

## Fixed-depth windows and reverse contact

The complete selected replay is:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --fixed-window-only
```

This suite is also included in the default full entry point. It checks
the finite obligations for
[[theory/g1_tower/L3684_proportional_gap_full_content_certificate/_index|L3684's full-content criterion]],
[[theory/g1_tower/L3685_proportional_gap_fixed_window_lift/_index|L3685's fixed-window interfaces]],
and [[theory/g1_tower/L3686_proportional_gap_fixed_rational_barrier/_index|L3686's parameter identities and scalar examples]],
and the first tests of
[[theory/g1_tower/L3687_proportional_gap_reverse_pade_supplier/_index|the open reverse Padé supplier]].
The proofs, including the explicitly assumed Subspace Theorem in L3686,
are mathematical arguments; finite checks do not certify their
asymptotic conclusions or supply the open cofinal height bound.

Required assets are four `fixed_lift_h2_m*.json` input witnesses,
`content_directions.json`, and four `reverse_pade_m20_*.json` contact
witnesses. No asset is a cached success flag. Replay reconstructs each
source and checks the retained coefficients and bounds. Missing assets
fail. The fixed-lift field `odd_reduced` names an odd-content quotient;
it is not mislabeled as fully primitive. Common two-content subtracts
equally from the value and height.

Coverage includes:

- Every fixed-lift input at m=12,32,48,80: all five descent equations,
  complete denominator and odd content, the exact rational real guard,
  the proved value K and independently generated original-bank residue.
- The seven-row null matrix, HNF identity and unimodularity, rank53,
  actual zero outputs and complete image index at h=2 and m=12,20,32,48,80,
  with both sign and multiplier controls at m=12. The construction helper
  also exposes optional exact quotient reduction and integer null rounding.
- Both Laurent field identities and their collected boundary cancellation
  at h=2,m=12,22 for (a,eta)=(3,1),(3,-1),(5,1); the top-root window
  identity at h=2,m=16 in all three controls; the restricted graph-functional
  test at canonical h=2,4,6,8 and the exact rank55 cone constant.
- All twelve retained canonical input directions, their field/projected
  multiplier orders, rank-twelve reductions, top-root unit values and
  absence of same-order monomial relations; six consecutive-window
  Casoratians reconstructed from their actual input witnesses.
- Three scalar recipes at each m=12,24,48,80, paying full primitive
  content and replaying their nonzero bank values. Negative margins are
  finite consistency tests, not the proof of the fixed-recipe theorem.
- Four independently replayed Padé coefficient witnesses, checking every
  contact equation without solving the Padé system, the primitive original-bank
  output, the paid dyadic bound and multiplier guard. Fresh diagonal,
  unbalanced, shared-source and singular-normalization repairs include all
  finite margins and complete cofactor contents displayed on
  [[research/spine_potential/g1_tower_kill_l527/proportional_gap/reverse_pade|the reverse Padé page]].

All arithmetic is exact Python and python-flint. The suite writes no files
and uses no external inputs. It has one computational thread and a 4 GiB
allowance; the null-lattice reductions dominate runtime. The `--quick`
option does not reduce this selected suite. All failures remain active
under optimized Python. No lattice minimum is certified merely by LLL.


Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py
```

The default full check reconstructs the formulas and finite witnesses
reported on the owning research pages. It uses exact integer, rational,
and finite-field arithmetic in Python and the installed python-flint.
There are no external inputs. The sampled column sets use Python's
deterministic `Random(1000+n)` and are reconstructed from their stated
domain. Retained pair and input witnesses are checked against newly
constructed sources; no cached success output is consumed. Integer HNF is
constructed by unimodular row updates whose inverse equations are checked,
then compared with the library's canonical HNF. The LLL transformation
equation is checked before its vectors are used.

Full coverage includes normalization and cyclic controls, the thirty
content-operator specializations, the prime and shift counterexamples,
the reported column-grid, extra-column and fractional-gauge tests,
linear compression through order twelve, and sampled odd-coset
vectors at orders four, six, eight, ten and twelve. The last lattice
reduction dominates runtime; allow several minutes and 4 GiB.
`--quick` explicitly reduces the norm experiments to orders at most
six and the grid comparison to order four. It is not the full check.

The code writes no retained or disposable data. All failed obligations,
including precision exhaustion, give a nonzero exit under `python -O`.
The original rectangular checks include the order-twelve primitive
witness with valuation 302799, norm bit length 151986, and margin 150813.
The separate
[[theory/g1_tower/L3652_proportional_gap_values/evidence/_index|kernel certificate exhausts the finite induction underlying the cofinal valuation theorem]].
The present finite successes do not prove L3654 or the tape exclusion.

## Complete source indices, odd saturation and real slopes

Select the evidence for L3678–L3683 with:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --source-index-only
```

This suite is also included in the default run. It reconstructs the
three normalized field sources, their full twenty-coordinate ideal,
pure-constant syzygy outputs, exact dyadic orders, and the all-prime
divisibility from the local multiplicity theorem. Its default orders
are $h=1,2,4,6,8,10,12,20,30,40,64$; the complete actual seven-column
image is compared directly for $h\le12$. The sign and multiplier
controls use $h=2,4,8$. Least-term checks cover $1\le h\le16$ in
all three charts. It uses exact HNF and small multiplication matrices;
allow several minutes and 4 GiB for the largest order.

The local multiplicity check comprises $6000$ cases at
$p=3,5,7,11,13,17,19$, $1\le h\le8$, including resonant and
repeated near roots. It checks the full local bound and equality of
the first-three and all-moment ideals. A separate $1440$-case check
at $p=5,7,13,17,19,31,41$, degrees $2,5,10,16,24$ and
$1\le v(q^L-1)\le4$ verifies preservation of both the weighted
norm and its last attaining degree. These are rational prime-power
specializations, not exhaustive unramified-extension evidence; the
all-order argument is in L3679. The seeds and domains are explicit
in the two utility modules, and all asserted upper valuations must
be below the precision cap.

Wronskian collision-product counterexamples are reconstructed at
$h=1,2,4$. The remaining numerator after removing every prime shared
with the full-source collision norm has respectively $1113,2015,4595$
bits and gcd one with that norm. No integer factorization is required.

The exact inputs in `assets/projective_pairs.json` are two integer
coefficient vectors for each of $(h,a,\eta)=(6,3,1),(10,3,1),
(6,3,-1),(6,5,1)$. The checker reconstructs the actual complete
source image, restores canonical common precision, constructs its
odd saturation, and proves that each retained pair spans it. It
checks actual integral odd lifts and their exact full content, both
successive minima by Gauss inequalities, and both complete primitive
coefficient one-norms. The independent original-bank recurrence is
used only after source construction and pair certification. The
worst pair margins are exactly $537,1187,537,540$ bits. An exact
integer-root countermodel also checks the bounded-excess limitation.

The sixty input coordinates and rational denominator in
`assets/real_slope_h6.json` are the only saved data for the real-slope
witness. Its source equations, exact rational tail majorant, positive
integer root avoidance, full raw norm and value $1082$ are rebuilt;
its conservative raw margin is $52$ bits.

`--source-index-only --quick` reduces the main index orders to
$1,2,4$, controls to $h=2$, least terms to $h\le3$ and the
collision counterexample to $h=1$. It retains all $6000+1440$ local
cases, all four independent pairs and the real-slope witness. The
checks also run under `python -O`: obligations use explicit exceptions,
not removable assertions. The finite witnesses prove neither the
asymptotic index rate nor ordinary escape; their all-order statements
and remaining gaps are distinguished on the owning claim pages.


## Centered construction and geometry

The same entry point also reconstructs the certificates for L3655–L3658
and the finite repairs on the centered-grid and source-module pages:

- Both coset-minimum families, with odd $D=3,5,101$ and
  power-of-two parameters $t=3,4,6,8$, and the Taylor-residue
  counterexample. The universal minima are proved on L3655.
- L3656's exact rational values at $-30\le m\le30$, the ten
  inequalities on each tail, the geometric tail errors, and the
  first-reset exclusions. Together with the proof, these finite
  inequalities certify the bound for all indices.
- 576 exact specializations of the two-factor operator and row
  displacement at $a=3,5$, both signs, including negative centers.
  Both divisors and the full raw norm are checked at
  $n=4,8,12,16,20$, $s=0,-3n$; further sign and multiplier
  controls use $n=8$, $s=-24,0,8$. The real norm constants
  are used only at multiplier three.
- Tropical minima and tie counts at centered orders
  $8,12,16,20,40$, an independent assignment calculation, and
  the order-twelve counterexample to transferring one packet's
  additional cancellation to the full determinant.
- Symbolic rational integrals for the leading tropical and content
  coefficients; all Bernstein coefficients on the 44 quarter
  intervals of $[0,11]$; and exact tail inequalities proving
  $F(c)<-3/2$ beyond eleven. This concerns the lower estimate only.
- Every nonconstant derivative at orders $8,12,16,20$ and
  centers $0,-3n$; first, middle and last partial homogeneous
  borders at orders eight and twelve; and the reported two-spacing
  witnesses at orders four, eight and twelve.
- Complete formal minors at orders two and three for centers
  $0,-3n,-6n$, their value alignment, dyadically integral reduction
  operations, and every resulting evaluation character.
  The unrestricted order-two reduction also reconstructs the
  small linear remainders that lose dyadic precision.

Arithmetic uses exact integers, rational numbers, rational polynomials
and finite modular residues through Python, python-flint and the
installed SymPy. Approximate elapsed times and descriptive ratios
are never acceptance predicates. Every primitive norm removes all
coefficient denominators and full integer content; every reported
finite valuation is below its working precision. The code reads no
external data and writes no files.

For this selected portion alone, run:

    uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --centered-only

This explicitly selects coverage and omits the original rectangular
lattice checks. The default command checks both portions.
In the centered portion, the quick option reduces determinant and
derivative orders to at most eight, borders to order eight, formal
reductions to order two, and omits unrestricted Popov reduction.
It retains the complete all-index rational tail certificate, the full
rational rate sign certificate, and the order-twelve packet
counterexample. The default is the full declared check, with a 4 GiB
allowance; the original large lattice reductions dominate its
several-minute runtime. These author checks award no independent
verification tier and prove no cofinal source-module norm theorem.

## Affine norms, partial Taylor values and derivative modules

The default entry point also runs these exact checks, with no
external inputs or writes. The selected auxiliary portion is:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --auxiliary-only
```

It reconstructs L3659's forty signed sources and finite rational
inequalities at $a=3,5$, affine coefficients, full gcds, complete
norms, original-bank values for both signs, deletion-cofactor bounds
and neighboring-gcd divisors through affine order seven. It also
rebuilds all 578 partial Taylor comparisons at orders $2,3,4,6,8$,
using all column sets for orders at most four and all windows for
the two larger orders. The comparisons outside tail sizes divisible
by twenty remain finite observations.

The mixed-block test exhausts all 441 partitions at $l=20,n=21$
for each of three specified column shapes. The cofactor test checks
72 exact Vandermonde products at $a=3,5$, then recomputes primitive
adjacent-order cancellations, including $n=20,s=0,1$. No saved
order-twenty values are consumed. Degree-four and degree-six
derivative, one-gap, union and center-augmented lattices are built
from their complete generator formulas. Checked integer gcd row
updates are compared with exact library HNF, and each LLL
transformation is checked for equality and determinant $\pm1$.
Every reduced polynomial pays its full coefficient gcd, every
value is evaluated afresh, and odd-character tests use actual
values rather than a coordinatewise Taylor envelope.

Centered degree-twenty base and derivative values are recomputed
at centers $-20,-40,-60$, with 500000-bit precision. The smaller
module tests use 200000 bits. All finite valuations must be strictly
below their working precision, with at least thirty spare bits;
precision exhaustion fails. The negative-center leading/content
counterexample and the sign and multiplier controls are included.
The selected auxiliary replay takes about two minutes with 4 GiB.

The bounded repairs are a separate selectable portion:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --repairs-only
```

This portion reconstructs the full degree-four lattice's actual
Taylor profile and determinant, the elementary translation-radius
countermodel, and all 400 reflected source-class comparisons.
It constructs the two-point degree-twenty field approximants at
orders $1,2,3,4,8$, checks simultaneous coefficient annihilation,
projects the exact inverse and measures the full primitive bank
form. It also reconstructs all $R=0,\ldots,4$ cofactor filters at
$n=2,4,6$, $s=0,1$, with sign and multiplier controls.

The symbolic repair tests use degree two, $r=0,1$, $s=0,1,2$.
They rerun the five terminating monomial reductions, the bounded
120-row critical-pair procedure and the 80-row odd-priority
procedure. Every integral-at-two multiplier, strict reduction of
leading term, evaluation character and complete specialized norm
is checked. The bounds on row count are the finite experimental
domains; the pair procedures must still have pairs remaining.
They are not certified complete bases. Allow about seven minutes
and 4 GiB for this portion; most time goes to the 79931 symbolic
critical-pair reductions, not bank-digit generation.

The quick option omits the two critical-pair replays, limits field
order to two, limits filter orders to two and four, and retains
the exact local-index and monomial-reduction counterexamples.
For the auxiliary portion it limits affine order to five, omits
the order-eight Taylor comparison and order-twenty auxiliary
determinants, and limits module experiments to degree four. These
are visibly reduced ranges. The default runs the full old,
auxiliary and repair portions; the selected commands omit the
old rectangular/centered portion. No finite success proves a
cofinal norm bound, and no finite negative margin refutes one.


## Newton corrections, residue escape and rational images

The selected full replay is:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --escape-only
```

This selection is also included in the default full entry point. It
reconstructs every required input from integer reset generators, with
no scratch files or stored lattice fixtures. It uses exact Python and
python-flint arithmetic, the repository environment, one thread and
less than 4 GiB; allow several minutes. Failures remain active under
optimized Python. No files are written.

The checks cover:

- One-gap Newton minima and confluent frames at orders 2,3,4,6,8;
  exact coordinate reconstruction and local diagonal closure; primitive
  product and three divided-difference tests at orders 2,4,6,8, shifts
  0 and n, difference orders 1,2,3,4,n, and the two controls at order4.
- Centered lower-value alignments and complete primitive residue escape
  at orders 2,4,6,8, with the two multiplier/offset controls at order4.
  HNF uses checked unimodular gcd row updates compared with canonical
  library HNF; LLL transformation equations and unimodularity are checked.
- The exact field projection and original-bank index shift at a=3,5,9,15,
  and the minimal m=N+ell boundary at (h,ell)=(1,0),(1,1),(2,2).
- Rational images at h=1,2,4 and ell=0,1,2, plus controls at h=2,ell=1.
  Both annihilation windows, exact complete denominators, multiplier-adic
  leading terms, HNF/LLL transformations, image preimages, primitive
  content and independent bank lower-value diagnostics are checked.
- Endpoint projectors at h=1,2,4,8 and m/h=5,7,10; source relations and
  every monomial normal form at (h,ell)=(1,6),(2,6),(4,6),(4,24),(8,24);
  the full source determinant and denominator payment; both control maps.
- Unweighted coefficient-kernel reductions at (h,ell)=(2,1),(4,1),(2,2),(4,2),
  checking every output and its complete primitive margin, separately
  from image reduction. The actual constant-depth cycles retain root1
  in all relevant constructions.

`--escape-only --quick` reduces Newton and centered orders to at most
four, rational-image h to at most two, normal-form tests to (1,6),(2,6),
and omits coefficient-kernel LLL. It reports reduced coverage.
Finite positive margins do not establish the cofinal norm gap in
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/rational_normalization|the rational-image sketch]].
The closed all-order implications are proved on L3662–L3666, with
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/newton_frames|Newton qualifications]]
and [[research/spine_potential/g1_tower_kill_l527/proportional_gap/residue_escape|centered residue qualifications]]
stated on their consuming pages.


## Weighted descent, escape and source connection

The default entry point also runs the full weighted portion. Select it with:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --weighted-only
```

This checks the author-recorded constructions L3667–L3671 and the finite
repairs on weighted_escape.md, source_connection.md and weighted_repairs.md.
Arithmetic is exact integer/rational Python and python-flint. Floating
lengths and elapsed times are displays only. Allow about ten minutes and
4 GiB, one thread; the Gram and coupled-input lattice reductions dominate.
There are no external inputs or file writes. Failures remain active with
optimized Python. The same entry point aggregates every required check.

The necessary finite witnesses are the three JSON files
`assets/weighted_witness_h4_3_1.json`,
`assets/weighted_witness_h6_3_1.json`, and
`assets/weighted_witness_h8_3_1.json`.
Each retains sixty integer input coefficients and the resulting primitive
coefficient pair, full content and stated bounds. The inputs were obtained
by LLL in the input-plus-linear-output metric; the constant coefficient
and compatible bank were absent from its objective. The replay rebuilds
the field data, checks all five descent equations, recomputes the actual
projected denominator, divides the entire coefficient gcd, verifies
mod-three escape, and evaluates the rational source-height majorant.
It also checks the bank lower value independently at greater precision.
The stored values are comparison targets, never substituted for a check.
The h=4,6 inputs also test that inverse connection transport preserves the
same primitive affine polynomial; absence of either input fails.

Full coverage additionally reconstructs:

- Both actual constant-depth cycles and their retained bank root one.
- The symbolic source connection and every affine term comparison for
  all-order two-/three-adic minor valuations, including leading units,
  term counts and the common threshold h=1. Evaluations at h=1,2,4,6
  supplement this finite symbolic certificate.
- Raw constraint/output connection identities at h=2,4,6 and both
  control maps at h=2; complete inverse denominator payment.
- Integer Smith forms at h=2,3,4,6,19, localized diagonal factors,
  rational two-/three-adic exponents, the exceptional five-adic
  formula and collisions at h=7,99; multiplier-five control at h=2.
- Exact rank-55 full and bad lattices at h=4,6,8, their index,
  unimodular reduction transformations, all Gram--Schmidt ratios,
  and the rational Minkowski separation. Rounded-radius source bounds
  certify raw margins 39 and 89 at h=6,8. Failure of the sufficient
  comparison at h=4 is checked as such.
- The centered index and Taylor-profile counterexamples at n=2,4,6,8;
  the combined-source interpolation formula, every equation and full
  primitive field norm at N=2,4,6,8,10 and m=2N+4.
- Direct coupled-input kernels at (N,m)=(2,8),(4,12), their exact
  rational ranks, explicit integer preimages and finite margins, with both controls at N=2;
  the rank-53 zero-output sublattices at h=2,4,6,8.

The three additional assets `coupled_preimages_n2_a3.json`,
`coupled_preimages_n4_a3.json` and `coupled_preimages_n2_a5.json` retain
35 independent integer preimages each, discovered by unweighted input
HNF/LLL. The a=3 inputs also serve the sign control. The replay independently
checks the exact rational kernel rank, independence and every source/descent
equation, then recomputes all outputs, full contents and margins. It does
not infer integer saturation or a shortest-vector bound from these inputs.
This replaces the expensive discovery transformation with its explicit
finite witnesses.

Fraction-free elimination of Gram matrices yields successive leading
principal determinants; positivity and independently computed selected
principal determinants, including the full determinant, are checked.
No LLL row is declared shortest. The universal bad-vector lower bound
comes from the Gram--Schmidt argument in L3668.

`--weighted-only --quick` retains all three saved witnesses, the complete
all-order symbolic certificate, source controls and five-adic collision
checks. It reduces Gram testing to h=4, Smith testing to h=3 plus the
multiplier control, centered testing to n=2, coupled interpolation and
input testing to N=2, zero-output testing to h=2, and ordinary source
connection testing to h=2. It visibly reports reduced coverage; in
particular it omits the positive h=6,8 universal separation tests.
No finite success establishes the open cofinal deficit theorem or excludes
the fixed tape.

## Actual source image and odd-place factorials

The full entry point includes the source-image portion. Select its full
coverage from the repository root with:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --image-only
```

This reconstructs the deductions and finite tests for L3672--L3677 and
the image_quotient.md sketch. Arithmetic uses exact Python integers and
rationals and python-flint; floating logarithms are descriptive only.
Allow several minutes and 4 GiB, one thread. There are no external
inputs or writes. Every failure remains active under optimized Python.

The nine files `assets/quotient_h{h}_{a}_{eta}.json` retain primitive
coefficient pairs and comparison values. Their parameters are
$(a,\eta)=(3,1)$ at $h=4,8,10,12,20,40,64$, and the two
controls $(3,-1),(5,1)$ at $h=4$. The pairs were selected by exact
Gauss reduction of the actual source image, with no bank digits used
in the objective. The replay rebuilds the root product, finite source
sums, five descent columns and both output columns. Integer HNF of
this seven-column matrix produces the exact output image. The replay
then recomputes and compares every primitive pair, checking full gcd
division, integer escape and an independently computed bank value at
64 spare bits. A missing or incorrect witness fails.

Both the conservative three-power bad lattice and maximal leading-divisor
bad lattice are reconstructed. Exact determinant preservation and the
Gauss inequalities certify shortest vectors, and their squared lengths
are compared to twice the exact image determinant. Thus the reported
finite separation uses no floating comparison or assumed LLL optimality.
The matrix helpers also compute the exact small Gram determinants and
image indices of L3674 without a long input basis.

The other checks reconstruct:

- The canonical least-term order for every $h=1,\ldots,20$, and the
  inverse construction attaining leading two-order one at $h=1,2,4,6$.
- The $50857$ regularized roots through precision three, block refinement
  and offset reversal; independently, bounded-modulus source matrices
  at $h=8,10,20$ and their exact local image orders.
- The seven-adic source image and independent Newton roots for
  $a=3,\ell=3,h=29,30,209,210,211$, and offset reversal at 210;
  for $a=5,\ell=1$, orders $69,70,71$. Five unit pivots make the
  local kernel saturated, and the least valuation of the two-column
  minors determines the exact local image index below working precision.
- Gaussian-binomial Taylor coefficients at lower indices $1,2,3,7$
  and Taylor orders zero through three, including their finite-difference
  degree check; the first seven-adic factorial gain and 39 consecutive
  product quotients; the exact rational negative supplier-price bound.
- The descent stabilizer's explicit rank-nineteen minor of determinant
  112, and the integer-root countermodels carrying the actual odd-place
  jets at $h=10,20$. Both genuine constant-depth cycles retain their
  correct bank charts.

`--image-only --quick` restricts source-image orders to at most ten
and omits the high-order first-factorial-jump modular tests. It keeps
the full canonical-content range, stabilizer, countermodels and cyclic
controls and reports reduced coverage. No finite check proves either
cofinal hypothesis in L3675; those remain explicitly open.

## Bounded image-height repairs

The full entry point also includes the tests on image_obstructions.md.
Select them with:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --image-repairs-only
```

This reconstructs every specified sparse centered combination at
$n=2,4$, all norm-cofactor values and complete norms at $h=1,2,4,6$
with both controls at two, and the paid near-node kernels at
$(h,k)=(2,2),(4,4),(4,16),(6,6),(6,36)$.
Every kernel equation, reduction transformation, primitive content and
reported finite margin is recomputed. Approximate displays do not
determine acceptance. Allow several minutes and 4 GiB, one thread;
there are no stored inputs or writes. The quick option limits cofactor
and near-node orders to two and retains both sparse centered orders.
These negative finite tests do not refute any unrestricted cofinal
construction.

## Scalar deformation and integral fibers

From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --scalar-fibers-only
```

The selected suite supports L10563–L10566 and the
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/scalar_fibers|scalar-fiber argument]].
It uses Python integers and python-flint exact rational, integer-matrix and
prime-field arithmetic. It needs no network, external source, Lean, private
path or file write. Allow about two minutes and 4 GiB for the full selected
suite; ordinary machine speed affects runtime. All checks remain active under
`python -O`. A failed or inconclusive finite obligation returns nonzero.

The full selected suite has 18 grouped checks:

- Exact normalized-source comparison at $u=1$ and $x_0$, safe precision
  floors at $h=6,12,18$, both offset signs and the cyclic control charts.
- Actual degree-13/14 ranks at $h=6,a=3,5$, including the rational
  row-support upper bound; degree-20 surjectivity; the seven-row leading
  minor and modular determinantal divisor $u^{332}$.
- The explicit primitive zero-scalar counterexample, the contact-432
  obstruction, four Padé normality tests, and the exact contact-518 form
  with its complete negative value-height margin.
- Eight selected degree-14 polynomial witnesses, with all five formal
  identities, complete original-source measurements, content and four
  nonzero pair determinants.
- Eight selected rational-parameter polynomial witnesses: the $h=6$
  degree-two fiber pair and the $h=12$ minimum-multiple, short fixed-input,
  and scalar-preserving pairs. Every input and full scalar content is
  recomputed, as are valuation, height and independence.
- Two degree-21 scalar-deformation sections with their integer coefficient
  prices and unchanged evaluated input lines.
- Both $h=12$ full target-line kernels: rank-580 minors, substitution of
  all 21 rows, all ambient Smith invariant factors equal to one, exact
  Gram–Schmidt lower bounds $H\ge2^{993}$, minimum positive multiples,
  real lift and covering bounds, and changed-input minors for the repair.
- The two 506-column scalar-line spaces, of ranks 466/467, certifying
  the stated 40-dimensional kernels and nonzero scalar directions.

`--quick` omits only the contact/normality matrices and the direct Padé
witness, giving 16 groups. It retains every original-input pair and both
intrinsic lower-bound certificates. The omitted checks are explicitly
announced; a quick replay has no verdict on them.

Required inputs live in `assets/scalar_fibers/`:

| Asset | Mathematical role and provenance |
| --- | --- |
| `selected_witnesses.json` | Eight integer tuples selected from exact degree-14 kernel reductions and partial-contact repairs. |
| `evaluation_witnesses.json` | Eight selected integer polynomial tuples with exact original inputs and scalar pairs; the collection names distinguish the four constructions. |
| `zero_counterexample.json` | Primitive determinant relation among three actual kernel tuples; the checker verifies the tuple itself. |
| `scalar_columns.json` | The two selected coefficient-coordinate sets for the scalar-preserving construction. |
| `target_lattice_0.json.gz`, `target_lattice_1.json.gz` | Complete 21-row integer bases in 601 coordinates, found by exact rational solves, integral congruence kernels and weighted reduction; full saturation is rechecked by ambient Smith form. |
| `lift_section.json.gz` | Two degree-21 integer polynomial sections, with their exact input multiple and coefficient price. |
| `pade_a3_p230_q287.json.gz` | Exact rational Padé polynomials, constructed by a scaled rational solve and checked by all contact coefficients and the bank evaluation. |

The gzip files contain ordinary JSON exact integers or rationals, without
result digests or private paths. Required binary assets over 1 MB have exact
Git LFS entries. The checker also consumes the previously held original
$h=12$ pair in `assets/phase_polynomial/paid_pair_h12_a3.json`; its role is
to identify the two fixed input lines and scalar directions.

`util/scalar_deformation.py` constructs the formal sources independently
of rational-parameter regrouping. `util/scalar_fibers_checks.py` checks
all retained witnesses and finite certificates. It does not accept a saved
success report. Discovery reductions are not treated as proofs of shortestness;
the only global coefficient lower bound here comes from the full-kernel
certificate and the proved Gram–Schmidt inequality.

The modular-to-rational divisor argument and the all-order short-input
argument are proved on the claim pages, not by finite extrapolation. No
cofinal two-output estimate, cofinal content comparison, fixed-bank
exclusion or independent review is asserted by this suite.

## Odd descent classes and affine polynomial repairs

From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --odd-descent-only
```

This suite supports L10567–L10570 and the
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/odd_descent|odd-class sketch]].
It uses exact Python integers, python-flint rational polynomials, integer
matrices and prime fields. Allow about two minutes and 4 GiB, one thread.
It requires no external data, private paths, network, Lean or output writes.
All checks remain active under optimized Python. The full selected suite
has thirteen groups; `--quick` retains the same complete domain.

The groups check the two phase polynomials symbolically; actual source
expansions at h=12,18 and a=3,5; canonical inverse representatives and the
held positive pair; the degree-39 binary obstructions and degree-40
necessary parity tests; the complete h=12 degree-four integer kernel;
its unit-coordinate saturation; the h=6 degree-14 rephased witness;
exact dimension and margin arithmetic and cyclic controls; three selected
polynomial repairs; and the three cofactor point tests at (h,a)=(12,3),
(18,3),(12,5), with signed bank evaluations and full ordinary costs.

Required inputs are under `assets/odd_descent/`:

| Input | Mathematical role and provenance |
| --- | --- |
| `x_kernel_h12.json.gz` | Complete 135-row degree-four rephased integer kernel in 600 coordinates, constructed by rational solving, exact denominator congruences and weighted reduction. |
| `primitive_minors.json` | Four selections of maximal minors with gcd one, certifying that the retained kernel is primitive. The exact defining equations and rational rank are also replayed. |
| `u_obstructions.json` | The 119-row XOR certificates at degree 39 for a=3,5, with exact row labels and binary rank comparisons at degree 40. |
| `selected_polynomials.json` | Three degree-four polynomial tuples, their exact original inputs and fully primitive scalar pairs; these are checked witnesses, not shortest-vector certificates. |
| `u_h6_witness.json` | A direct degree-14 tuple, its integral rephasing and paid original-bank output. |

The large kernel asset is gzip JSON with an exact Git LFS entry. The
checker also reads the held original pair in
`assets/phase_polynomial/paid_pair_h12_a3.json`. It never accepts a saved
success result. `util/odd_descent.py` rebuilds source polynomials and
necessary binary rows; `util/odd_adjugate.py` recomputes the cofactor
point constructions; `util/odd_descent_checks.py` verifies the required
witnesses, maximal minors, index and original-bank evaluations.

The all-order source expansion, adjugate identity and conditional affine
consumer are mathematical arguments on the claim pages. Finite checks
supplement those arguments without extrapolation. No cheap cofinal odd
representative, all-prime output-content comparison, target exclusion or
independent tier is asserted.

The related contiguity and Taylor tests are separately selectable:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --odd-ancillary-only
```

This performs three exact groups: all four components of the complete
contiguity relations at $(h,a)=(12,3),(18,3),(12,5)$; the first Taylor
output of the retained degree-14 zero-scalar tuple with its entire
normalizer, scalar-image membership and price; and the degree-14/60
prime-field Taylor-jet ranks with exact rational base ranks. It reads
`assets/scalar_fibers/zero_counterexample.json` and no new witness asset.
The jet translation is computed polynomially before rank reduction.
Allow a few minutes and 4 GiB, one thread. `--quick` does not reduce
this selected suite. These tests retain the failed affordable-escape
attempt, not a cofinal rank or dual-classification theorem.

## First Taylor coefficients and complete source quotients

From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --taylor-quotient-only
```

This suite supports L10571-L10573 and the finite tests in
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/taylor_quotient|the value-selection sketch]] and
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/quotient_consumers|the quotient consumers]]. It uses Python
integers and python-flint rational polynomials, integer matrices and prime
fields. Allow about six minutes and 2 GiB, one thread. No external inputs,
private paths, output writes or Lean are required. All checks remain
active under optimized Python; `--quick` does not reduce this suite.
The optional `--taylor-quotient-part algebra` and `geometry` select their
explicit domains; both together are the full suite.

The algebra part reconstructs endpoint relations at (h,a)=(12,3),(18,3),
(12,5), checks all four source components there, and checks the local
identity and twentyfold independence at h=312 without a full theta
truncation. It checks the exact rational threshold separation; the
coefficient staircases and complete source normalizers at both endpoints
for (h,a)=(6,3),(6,5),(12,3); three actual first/second Taylor pairs,
all their scalar contents and bank valuations, and the nonzero cross
determinant of two separate first pairs. It regenerates four formal-null
tuples and checks both field polynomial identities and nonzero original
inputs; checks two fully paid degree-four odd polynomial repairs, rebuilds
the full h=12 scalar image from the integer descent kernel and checks an
odd scalar output; and checks both cyclic controls. Necessary binary
odd feasibility at h=18, degrees 59,60, and modular formal-output ranks
at h=6, degrees 15,16,17, are checked for both multipliers. Binary
feasibility is not an integral lift, and modular deficiency is not a
rational deficiency.

The geometry part rebuilds the complete rank-55 quotient and its original
Euclidean Gram matrix at h=12,18. It checks every reduction as an exact
unimodular transformation, imposes the full extra-vanishing lattice of
index 2^T, and derives the rational squared-minimum bound 1/tr(G^-1).
The four tested (h,T,minimum exponent) are (12,0,130), (12,512,140),
(18,0,246), (18,1024,265). Floating logs guide reductions and display
diagnostics only; exact rational inequalities certify the stated powers
of two. No saved minimum number is accepted without rebuilding its metric.

Required inputs under `assets/taylor_quotient/` are:

| File | Mathematical role and provenance |
| --- | --- |
| `endpoint_relations.json` | Exact local recurrence coefficients, reconstructed from the four-window identity; no saved lattice reduction is required. |
| `formal_null.json` | Four integral polynomial tuples and their original inputs, independently re-evaluated as full formal identities. |
| `jets.json` | Exact expected Taylor pairs, contents and radial divisions, recomputed from the held scalar-fiber polynomial inputs. |
| `even_polynomials.json` | Two selected full-even-kernel odd polynomial corrections with every coefficient, original input and output. No optimality is asserted. |
| `scalar_output.json` | An original integer input realizing the displayed odd scalar output and its entire content. |
| `binary_odd.json` | Explicit binary vectors satisfying every normalized row and the odd character. |
| `modular_ranks.json` | Test parameters and expected ranks, recomputed over the stated prime; not rational-rank certificates. |
| `minimum_tests.json` | Orders, congruence depths and claimed lower exponents; the complete quotient construction and rational bound are recomputed. |

The Taylor checker also reads the existing `assets/scalar_fibers/`
inputs `zero_counterexample.json` and `selected_witnesses.json`.
`util/taylor_quotient_checks.py` dispatches the checks, with separate
helpers for source identities, radial arithmetic, finite selections,
complete prices and quotient geometry. The uniform radial proof,
endpoint obstruction and cheap formal-null family live on the claim
pages. No finite result closes FORMAL-FIRST, AFFINE or MULT55, or
promotes any statement beyond author tier 0.


## Integral constant selection and a coordinate chart

From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --integral-selection-only
```

This suite supports
[[theory/g1_tower/L10577_proportional_gap_flat_denominator/_index|the denominator obstruction]],
[[theory/g1_tower/L10578_proportional_gap_coordinate_flatness/_index|the equivalent coordinate supplier]],
and [[theory/g1_tower/L10579_proportional_gap_integral_flat_kernel/_index|the full finite integer-kernel completion]].
It also reconstructs the selected affine-class lower bound in
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/integral_selection|the integral-selection sketch]].
Allow about five to eight minutes, one thread and 3 GiB for the full
check. The exact arithmetic uses Python integers, python-flint rational
polynomials, integer matrices and prime fields. No network, private files,
Lean, cached success results or output writes are required. Every
obligation remains active under `python -O`.

`--integral-selection-part` selects `algebra`, `coordinate`, `affine`,
or `kernel`; their union is the full suite. `--quick` explicitly omits
the affine reconstruction, degree profile and degree-15 completion,
retaining algebra, the paid witness and the coordinate kernel. Requesting
an omitted part with `--quick` fails instead of reporting success.

The algebra part checks the exact triangular coefficient and odd
valuation at $h=6,12,18,30,60,120$ for $a=3,5$; all source coefficient
denominators at $h=6$; the field resultant and integral adjugate;
every coordinate identity on all $80$ source columns for both
multipliers; and both cyclic bank charts. It substitutes a complete
retained degree-15 witness into all five source equations, every gap
coefficient, the exact scalar tail, the entire normalizer and the
original dyadic bank to $4096$ bits.

The coordinate part reconstructs the full degree-14 integer basis from
L10576's retained input, rechecks its source identities, rational rank
and all-prime primitivity, multiplies it by the fixed field chart, and
saturates at $2,224047$. It checks every resulting formal equation and
ranks at $u=2$ modulo $2,3,224047,1000000007$. The all-shift
consequence and the restriction of possible saturation primes are
mathematical deductions in L10578, not finite extrapolations.

The affine part deterministically constructs the selected $100$ shifted
generators and their full rank-$64$ homogeneous jet kernel. It checks
every unimodular extraction, the exact Gram inverse, the rational dual
character bound $H>2^{365}$, and a complete $387$-bit input with
primitive price $(814,1165,-351)$. Floating logarithms only guide the
integer power to test; exact rational comparisons certify it. The
selected class is not the full source domain or all nonzero constants.

The kernel part gives matching rational rank bounds in degrees
$12$ through $21$, checks both finite polynomial-shift defects, and
constructs the full primitive rank-$130$ lattice in the two-shift
rational span. It solves for five omitted directions, completes their
integer quotient, and independently recomputes a second determinant
gcd-one certificate for the resulting rank-$135$ basis. Exact Hermite
images give its constant divisors at gaps $1,36,72$. Here
"independently recomputes" describes a separate algebraic check by the
author, not independent review.

Required inputs under `assets/integral_selection/` are:

| File | Mathematical role and provenance |
| --- | --- |
| `flat_h6_d15.json` | One complete integral input selected from a reduced flat sublattice, with its raw pair; all properties and full content are recomputed. |
| `primitive_shift_minors.json` | Integer column combinations and coordinate minors for the saturated rank-130 basis; each determinant is recomputed and their gcd must be one. |
| `primitive_full_minors.json` | A second exact gcd-one determinant certificate for the reconstructed full rank-135 kernel; all determinants are recomputed. |

The existing input `assets/real_selection/full_kernel_h6_d14.json.gz`
is also required. The degree-15 basis is reconstructed and need not be
stored as a large asset. `util/integral_selection_checks.py` implements
the exact construction and checks; `util/affine_class_checks.py`
reconstructs the bounded affine instance. The uniform denominator proof,
fixed-cost equivalence and precise remaining height gap live on the
claim and research pages. No cofinal useful-height estimate, target
exclusion or tier above author standing is asserted.


## Full flat lattices and scalar-tail obstructions

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --flat-lattice-only
```

This suite supports L10580-L10583. It checks all coefficient shifts at
$(h,a,d)=(6,3,60),(6,5,60),(12,3,120)$; the complete one-tail divisor
search and terminal-contact support equations at $h=6,12,18,30,60,120$;
exact theta denominators for both multipliers; and the full rank-$103$
integer flat lattice at $h=6,d=15,g=36$. Its thirteen groups run in
about two minutes, one thread and 4 GiB. `--quick` retains this full domain.
There are no external inputs, output writes or Lean requirements, and
all obligations remain active under optimized Python.

The required inputs in `assets/flat_lattice/` are
`full_flat_h6_d15_g36.json.gz`, a complete integer coefficient basis found
by quotient reduction and dual-basis reduction, and `primitive_minors.json`,
seven selections of coordinate minors and their exact determinants.
The matrix is an original mathematical witness; its construction is
explained in L10583. The gzip JSON has an exact Git LFS entry. No search
or reduction optimality is assumed by the checker.

`util/flat_lattice_checks.py` substitutes every row into the defining
polynomials, checks full rational rank and recomputes the determinant
certificate with gcd one. A 4096-bit Arb inverse Gram enclosure proves
all squared dual-basis lengths are below $2^{-338}$; exact integer
bounds and the full original normalization certify the upper witness.
A rational solve supplies six exact null vectors for the scalar-image
rank, so neither rank upper bound is inferred from modular deficiency.
All inputs resolve by repository path. Finite arithmetic supplements the
uniform mathematical proofs and certifies no cofinal nonzero-constant
supplier or independent tier.

## Homogeneous covering and the minimum constant class

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --covering-only
```

This suite supports
[[theory/g1_tower/L10585_proportional_gap_homogeneous_covering/_index|the homogeneous spanning and covering result]],
[[theory/g1_tower/L10586_proportional_gap_minimum_class_lift/_index|the finite minimum-class lift]],
and [[theory/g1_tower/L10587_proportional_gap_low_block_derivative/_index|the actual low-block derivative counterexample]].
Its thirteen groups take about two minutes with one thread and 4 GiB.
`--quick` omits only the four $h=12$ coefficient matrices. Every
guard remains active under optimized Python. There are no external
inputs, output writes or Lean requirements.

The required inputs are the complete rank-$103$ matrix and its seven
primitivity certificates in `assets/flat_lattice/`, and the integer
minimum-class tuple in `assets/covering/minimum_class_h6_d15_g36.json`.
The latter was constructed by a unimodular Hermite split of the scalar
constant column, reduction of its homogeneous coefficient kernel, and
rounding a real projection within that complete homogeneous lattice.
The exact witness is retained; no optimality of a reduction is assumed.

`util/covering_checks.py` reconstructs every coefficient row at
$h=6,g=36,d=13,14,15,16,17,18,19,21$ and at
$h=12,g=144,d=38,39,40,41$. Full column or row ranks modulo
$1000000007$ match exact rational upper bounds. It checks the
homogeneous shifted spans, recomputes the integer transformations and
original-norm covering inequalities, and encloses the full Gram inverse
at 4096-bit Arb precision. The minimum-class tuple is checked against
all five source identities, all gap coefficients, its constant, full
normalization and primitive original-bank value. The derivative
counterexample is reconstructed from the first two retained basis rows
and checked for both offset signs. Finite ranks, a negative margin and
a counterexample to one inference do not certify a cofinal supplier or
refute the tape target.
