---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/evidence
title: "Exact signed-descent evidence"
desc: "Deterministic finite signed, integral-descent, volume and original-source checks with literal witnesses."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T05:12:07Z
---

# Exact signed-descent evidence

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/evidence/main.py|main.py]]: ...

***

This is author evidence for [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/_index|signed native descent]] and
L8181--L8190. It does not confer independent verification or prove a
statement about an infinite trajectory. The default runs every declared
domain; no quick mode is defined.

From the repository root, with the repository environment and python-flint:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/evidence/main.py
```

The run takes a few minutes on an ordinary workstation, with one FLINT
thread and less than 2 GiB of memory. The driver uses the shared Checker
and evidence_parser. Every failed obligation exits nonzero, including
under optimized Python. Integers, fractions, exact Gram/Hankel determinants,
kernel equations and gcds decide the obligations; floating logarithms are
diagnostics. Output goes only to ignored `output/`.

## Checked clauses and domains

- Six deterministic 56-bit binary words: 180 finite signed identities,
  150 decoder identities, 121 conditional divisions, 26 good-minor image
  checks, and all 672 literal native paired-burst conductors.
- Small finite rigidity/vacuity domains at m=2,3,4; exact prefix cylinder
  enumeration for source bounds 2^20, 2^30 and 2^40. Three finite native
  decoder cancellations at (m,J)=(4,10),(8,18),(12,26).
- Literal near and dominant full-rank bases at m=8,9,10, including all
  rational evaluations and norms. No basis-generation search is required.
- General signed banks for 27, 17*2^40-1, actual signed and quinary cycle
  controls, and full primitive short chains r=4,8. Every complete native
  valuation, full denominator, gcd and original pullback is checked.
- The existing period-10007 one-defect fixture: finite signed identity and
  all 60044 native guards. The fixture is reused from the adjacent retained
  rectangular evidence; its expensive circulant inverse is not required.
- Saturated exact division at (n,t)=(8,3) on five native/control sources;
  primitive chart equality at lambda=1/3 and 1/9. Conservative budget
  comparisons use exact positive rational exponentials, not tolerance tests.
- Whole integer-image volume identities on seven native/control cases,
  and two literal pointwise counterexamples. The image determinant is the
  gcd of all two-square minors.
- Cumulative volume first tests: 448 balanced draws at m=3,4,6,8, of which
  respectively 98,98,101,59 have good final minors; 80 native general
  conductor words at m=6. The positive rational m=8 counterexample is
  recomputed separately and has no native interpretation asserted.
- Forced multiplicity at m=6,t=0,2,4 on three sources, and 18 source-zero
  pair/rebasing banks: six sources at (n,t)=(4,1),(8,3),(12,5).

The native constructor prescribes every complete (k,e) before its final
label and the final k. Its final e is not prescribed. Replay checks retain
that distinction and then use the actual finite trajectory.

## Inputs and implementation

`assets/near_bases.json` retains the exact consecutive good-order rows,
obtained by integer reduction with an additional rational-evaluation
coordinate; the checker tests their mathematical properties directly.
`assets/native_volume.json` retains the noncontracting balanced witness.
`assets/good_volume.json` retains the actual-27 good-order witness.
`assets/positive_volume.json` retains the positive integer formula parameters
and exact rational cumulative ratio, explicitly without a native claim.
No cached success or file digest is a premise.

The helpers reuse `../evidence/util/native.py` relative to the parent
rectangular-images folder, by an explicit retained path in `util/held.py`.
They need no disposable work or private runtime input. Integer kernels are
obtained from a full unimodular augmented lattice reduction; the determinant
of its coefficient block and the full number of independent zero-image rows
are checked. This certifies saturation. The remaining rows have independent
images, so any integer kernel element uses only the zero-image rows.

The complete proofs are on the claim pages. Finite sampling cannot supply
the missing same-source relative-height, occurrence or escaping-direction
estimate; the native zero-loss cumulative bound has an exact counterexample.

## Native cumulative witness and source-relative domains

`assets/native_cumulative.json` retains the binary word, unchanged original,
integer chart, good minor and exact squared cumulative product of L8186.
`util/native_chain.py` replays all 48 complete conductors and 168 literal
steps, then recomputes the product using rational RREF and Gram determinants.
This does not depend on an LLL kernel or an integral-basis assumption.

The additional default checks cover:

- All binary words of lengths 4,6,8: 252 good orders among 336 words,
  168 odd and 84 even; every full affine image is checked at every aspect.
  All 1,024 words of length 10 check the native augmented parity rank,
  with 816 nonzero final minors. Word 0001 pins the even-minor failure.
- All aspects of the native m=12 witness, 27, 17*2^40-1, full primitive
  chains r=4,8 and four actual signed/quinary control cycles. HNF uses
  every kernel row; all two-square minors and unimodular transformations
  are checked. The entire source-zero lattice agrees with its direct
  saturated kernel. Every found lift retains all original coefficients.
- The all-fiber least-evaluation gain bound on the native m=12 witness,
  arbitrary-conductor lift lower bounds, and full-image reduction with
  integer preimages. Comparisons carrying a mathematical inequality use
  integer or rational arithmetic; decimal gains are descriptive only.
- Three native source shifts retaining the full affine bank, and thirty
  critical-price rows across six fixed sources and five precisions. An
  additional shift retains every complete pair while giving final k=1,
  checking the endpoint guard in the balanced precision statement.
- All 1,022 periodic binary words of lengths 1 through 9; 120 two-sided
  kernel identities on twenty native finite words; six fully cleared
  completion products; and 1,500 formal error intervals. These are finite
  algebra checks, not ordinary-integer existence assertions.

The implementation helpers live in `util/native_chain.py`, `relative.py`,
`saturation.py`, `relative_height.py` and `rational_base.py`, reusing the
retained arithmetic helpers in this evidence home. No private scratch path,
search log, cached success or external working copy is required.

## Full weighted kernels and source-boundary checks

`util/weighted.py` reconstructs every input below from its displayed word
or fixed seed. The default entry point includes all of these domains:

- Ten full weighted kernel bases, using seed 8188 at m=8,16,32,48,64
  for random and period-with-defect words. Unimodular transformations and
  HNF equality check the entire integer span. Every row retains its exact
  evaluation, binary divisibility, strict envelope and both original
  coefficients, including the factors 115, 251 and 36.
- The order-96 binary feedback word with its last digit flipped. Exact
  HNF recomputes indices 2^94 and 2^91, and the full kernel has
  last-coordinate ideal 8Z. The determinant, strict weighted inequality,
  unchanged 1339-bit original and all 382 complete conductors are checked.
- Word 0011010: a full terminal integer basis, its four shifts of index
  3, the threefold unit-vector relation, full rational span, and all
  fourteen native conductors of the specified original.
- Eighteen explicit triangular bases: random seed 8192, Fibonacci-extremal
  and all-one tails at m=4,8,16,32,64,128. The free-coordinate identity,
  reciprocal coefficient bounds and exact constant 59049/11561 are
  checked together with the full native source consumer.
- The native floor-row counterexample 100111, its odd good minor, both
  evaluation rows, original and twelve conductors; 400 exact fixed-fiber
  optimizations for odd V in [1,79] and binary certificates 1 through 10.
- The actual 3x-1 cycle 5,7,10,5; low-bit carry failures at precisions
  7,14,28,56; exact Fourier zero factors and empty intervals at J=1,2,3,
  with all frequencies counted for J=1,2.

All comparisons are integer or rational. The finite word constructors fix
one original within each bank; no claim that these varying banks form one
infinite ordinary trajectory is made. The proof of the full-span consumer,
not a finite census, supplies its universal finite conclusion. No uniform
growing weighted-basis bound is inferred from the tests.
