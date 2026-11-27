---
name: research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence
title: "Exact rational-block evidence"
desc: "Native sources, signed counts, weighted Hankel prices and exact cyclic counterexamples, with exploratory Fourier tests separated."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:14:01Z
---

# Exact rational-block evidence

[[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/_index|..]]

[[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence/main.py|main.py]]: ...

***

From the repository root run

    uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence/main.py

Default and --quick have identical coverage, normally under five minutes
and within a 2 GiB ceiling. Every mathematical check uses an
explicit exception or the shared Checker, so optimized Python removes
none. Inputs are exact formulas and literal witnesses in util/arc_checks.py
and util/polynomial_checks.py, together with util/signed_admission.py,
util/signed_charges.py, util/hankel_paid.py, util/cyclic_lattice.py,
util/window_prices.py and util/orbit_arithmetic.py. Exact admission and counterexample
decisions use arbitrary precision integers or rational fractions.
The additional floating Fourier checks are explicitly exploratory.
The script reads no scratch
output, cached success, Git revision or network data. Output is a
pass/fail report, not an asymptotic certificate.

The arc and transform group retains:

- All 254 binary words of lengths 1 through 7 for each of the three
  native (p,q,r) parameters, and for the additional phases
  (2187,2048,1), (243,128,0), (243,128,114). All 1,524 cases pay
  their own exact positive source, reconstructed phase and source
  interval. Native cases also replay every literal parity guard
  and the actual terminal.
- All 510 words through length 8 for the 9/8 arc and Euler source
  congruences, the finite endpoint exception eta=64/9, and an exact
  one-step arc grid. Zero-error finite shadows are not called infinite
  full arc orbits.
- The live m=31739 ternary-arc counterexample, the K=2 residue-density
  counterexample, and 48 past plus 48 future residue-window checks
  on ten unchanged finite originals. Their complete integers are
  in arc_checks.py, not selected from an unavailable search output.
- The first 80 alternating Euler coefficients and carries, 256
  Thue-Morse functional-equation coefficients, and 64 fully admitted
  words 0^a1^k0^b with a,b from 0 through 3 and k from 1 through 4.
  Every nonempty left subsum in the displayed S-unit equation is
  checked. These tests do not prove the imported source theorems.
- The negative native cycle -7,-10,-5,-7, 256 steps of the positive
  3/2 ceiling control, and the literal five-map affine blocks.

The polynomial group retains:

- Every binary word of lengths 2 through 7 for all three native
  parameters: 192 normalized rational solutions and 60 inconsistent
  systems in each case. Each solution is cleared to integer
  coefficients with all height cost retained, and its full formal
  order, original-endpoint identity and q^N divisibility are checked.
- The common-zero, coprime source-zero, wholly live source-zero,
  normalized opposite-sign, and normalization-inconsistency witnesses.
  The actual wholly live native coefficients are checked, not inferred
  from block endpoints alone.
- All 38 specified degree/delay choices through the ten admitted
  steps of v_0=3952696, with 33 consistent systems and five failures.
  No horizon substitutes another original. This finite path stops
  being admitted at the next residue.
- Delayed degree-48/order-64 tests for alternating, Thue-Morse and
  the explicit six-bit feedback word, at every native parameter.
  Sources, all literal guards, actual terminals, coefficient arrays,
  real signs and conservative sign-error bounds are recomputed.
  The incompatible 63-zero/one word also pays its complete source.
- The 3/2 ceiling certificates at lengths 9,17,33,65,81, the negative
  constant tape, and the exact comparisons q^4 versus p^3.
- Thue-Morse window lattices of dimensions 1 through 5: exact integer
  determinants have gcd one by prefix lengths 2,3,6,7,10. This is a
  qualitative illustration, not a growing-dimension estimate.

The earlier
[[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/new_lows/evidence/_index|native-interface evidence]]
retains the eleven prescribed finite optima, both long originals,
selected original mu0 corrections, and repeated odd-core controls.
No new bound on those optima is asserted by the present block tests.
L11386-L11388 and L11390-L11392 are author-recorded arguments;
L11393 is refuted at author standing. L11389 and L11394 stay open.
L11395, L11396, L11398 and L11400 are author-recorded arguments;
L11397 is refuted at author standing, and L11399 remains open.

The signed-admission group retains:

- The dominant-window equality witness, exact branch overlap and
  complete interval cover through seven blocking lengths for all
  native parameters, and finite ordinary admission of every
  five-letter word. These tests do not replace the all-length proofs.
- Six unchanged positive originals with 14,18,5,8,3,4 admitted
  steps, every literal parity and terminal, and 50 applicable
  positive-source envelope and count checks.
- Exact residue recursions for depths 1 through 6, with 114
  exploratory Fourier comparisons and the low-band nonclosure
  witness. Two-lift identities run through depth 18 in every row,
  with ten direct floating spectral-splitting checks.
- All 9,81,729,6561 centers at four iterated depths for 9/8,
  all 2187 centers at depth one for 2187/2048, and all 243,59049
  centers at two depths for 243/128. These checks use exact modular
  arithmetic and verify that no branch factor vanishes.
- 180 exact full-period discrepancy checks, positive 3/2 and
  5/2 ceiling orbits for 100 steps from 1, and the signed negative
  9/8 fixed atom. The 5/2 ceiling control is not native 5x+1.

The counterexample and endpoint group retains:

- Complete binary residue sets and outward rational kernel bounds
  at depths 4,11,12,15,16. The two-unit charge fails at 12 and
  16. Primitive remainder bounds at 12 and 16 include the wider
  inherited mass; the depth-16 lower bound exceeds the rigorous
  upper bound 238/45 for kappa. No floating sign is used.
- The empty positive interval at depth 11 and all four positive
  admitted sources at depth 12, with every admission replayed.
- All full ordinary and CRT periods in 174 exact endpoint
  transport checks, and 15 complete telescopes at depths
  4,8,12,16,18 across the three rows. Each includes its actual
  boundary indicator and the entire weighted boundary cost.
- The three exact nonunit discrepancies listed in the signed
  counting page, recomputed from their integer endpoints.

The exploratory group reruns the unsigned low-frequency proxy
at 9/8 through depth 16 and all signed masses through depth 20.
It retains zero and negative fixed atoms. Floating trigonometry
is evaluated only after exact modular reduction. The small-depth
Fourier and spatial sums are compared as a numerical diagnostic,
not an exact certificate. Translation-uniform cyclic interval
counts at even depths 4 through 20 use exact integers; their
depth-20 maxima and positive-origin counts are checked separately.
No fitted rate, extrapolation, density average or asymptotic
upper bound is certified by these finite first tests.

The Hankel and arithmetic group retains:

- 3,534 exact normal-index determinant checks and 108 prescribed banks
  from explicitly generated tapes. Their integer right inverses pay
  denominator clearing; exact lattice reduction is only a construction
  choice, not a claim of optimal coefficient size.
- 244 fully admitted polynomial/window identities and their linear
  unweighted price inequalities, plus 244 certificates using the minimal
  positive delay for the weighted right-inverse bound. Every endpoint
  and literal native guard is replayed at its actual positive original.
- Cyclic inverse calculations at lengths 64,128,256,512. The first is
  singular; the others have least clearing factors with 264,655,1576
  bits. The length-512 exact integer comparison refutes the specified
  uniform binary price. Cyclic convolution and coefficient gcd checks
  independently verify the rational inverse and minimal denominator.
- Three cheap repeated cyclic targets with C=1 and three changed targets
  with their exact least clearing factors. The changed length-512 target
  pays positive source admission and already satisfies dominance at
  delay one. These tests distinguish the actual target from an arbitrary
  right inverse.
- 72 actual-target Hermite-lattice tests, including affine-kernel
  reduction and direct source payment whenever dominance holds.
  Missing dominance is recorded, not turned into a nonzero evaluation.
- 570 first-period-departure checks, with full-width source payments and
  explicit unimodular inverses; 630 complementary-factor divisibilities.
  These retain the first-departure width barrier at its stated scope.
- 600 reflected residue checks, 111 anchor/CRT checks on fixed admitted
  prefixes, 121 translated-interval carry checks, admission cardinalities
  through depth ten, and 300 exact periodic-comparator identities.
  Both states in each arithmetic identity belong to the same ordinary
  admitted original.

All these inputs and witnesses are regenerated in memory by the entry
point. No saved matrix, scratch JSON or cached result is a premise of a
successful run. The normal-index and source-price proofs remain necessary;
their asymptotic statements are not inferred from the finite checks.

The kernel group additionally replays the inputs for L11401-L11406:

- All 1,840 nonsingular finite kernel instances at M1 through4,
  J=M+2, for the three native rows and the3/2 control. Every original,
  final endpoint, integer state evaluation and q^M divisibility is exact.
- Full-alphabet sources1 and5 for9/8, and source1 for3/2, at
  M12,20,28. Complete integer spanning sets are checked before the
  forced-zero subspace and projected state direction are measured.
  Their envelopes pay Z_0+7 and Z_0+1 respectively.
- Character-circulant identities at primes13,17,29,41,61,101,149,
  257,389,509, including exact determinants, cyclic denominator orders,
  antiperiodic normality and all distinct column factors. Nine finite
  native realizers pay the whole antiperiodic word and its nonzero state
  sum; six all-even/all-odd shortcut controls retain their actual originals.
- Binary trace-code windows at M56,J112 and M116,J232, with the
  explicit GF(256) polynomial0x11d and doubling-closed frequency sets.
  The exact row ranks support the distance15/31 Vandermonde proof,
  and complete integer spanning sets have heights7/20. Native admission
  and all state sums are recomputed at the original positive9/8 source.
- Five periodic-product windows with normal dimensions39,1479,7475,
  3723,356235. Exact polynomial arithmetic checks the recurrence,
  numerator projection, normality modulo65537, and every private mod-2
  factor used in the no-short-relation proof. The largest satisfies the
  actual cutoff8 condition; the composite-period case tests the general
  pairwise-coprime construction. Explicit finite parameter lists for
  cutoffs8,128,2048 are regenerated, without claiming a dense matrix
  computation at the latter two sizes.
- Six additional finite native realizers of periodic-product words,
  through endpoints113 and4433. Their global annihilator state sums
  are positive and divisible by q^M, and their source-paid smallness
  inequalities fail exactly as required by the moving-original control.
- 4,040 exact sparse-polynomial checks at five rational multipliers,
  including exact-zero clusters and large exponent gaps; 200 quotient
  norm checks; and full-alphabet fixed-source controls at endpoints764,
  89,7922. The latter meet both finite paid hypotheses and have no
  kernel relation of l1 norm at most2.

The helpers are kernel_common.py, kernel_dual.py, kernel_admission.py,
kernel_codes.py, kernel_paley.py, kernel_product.py, kernel_payment.py,
kernel_profile.py and kernel_windows.py under util/. They use explicit
exceptions, so optimized Python retains every obligation. The complete
entry point runs them with the earlier groups. All words, source integers,
matrices and period lists are regenerated from these exact definitions;
no private scratch input or cached PASS is required. The last-direction
asymptotic lower bound and the native logarithmic floor are proved in their
claim pages, not inferred from this finite evidence. L11407 and L11399
remain open upper-price statements.
