---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/evidence
title: "Growing-prefix exact evidence"
desc: "Integer and rational replay of native rows, balanced hard components, periodic defects and arithmetic controls."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T13:35:02Z
---

# Growing-prefix exact evidence

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/evidence/main.py|main.py]]: ...

***

The owner is the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/_index|growing-prefix argument]]. The default entry
checks all retained finite witnesses for L8195-L8199 and L8201 and the failures of
relaxations of L8200. It does not prove L8200, an optimal vector bound,
a cofinal occurrence theorem or L529.

From the repository root, run:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/evidence/main.py
```

The full run uses Python integers and fractions and single-threaded
python-flint from the repository environment. It completes in under a
minute on the development host and fits within 4 GiB. No expensive
integer-kernel discovery is repeated. The default checks the full declared
domain; there is no reduced mode. Checks use `tools.Checker`, remain active
under optimized Python, and produce a nonzero exit on failure. Disposable
numeric diagnostics are written to `output/records.json`.

The retained inputs and their coverage are:

- `assets/two_functionals.json`: fifteen original-source cases, including
  five distinct native prefixes, one long Mersenne prefix, all four actual
  signed/quinary cycles, two L5198 original short chains and three retained
  paired originals. Exact matrix ranks check the joint image. Literal
  source-zero rows or recurrence witnesses are checked directly.
- `assets/source_rows.json`: sixteen source-nonzero integer rows, with every
  digit equation, source divisibility, full affine lift, bill and gcd checked.
- `assets/quotient_rows.json`: five returned quotient representatives. The
  entry verifies their exact source values and bills; it does not reassert
  global quotient primitivity or a minimum-price claim from those witnesses.
- `assets/balanced_rows.json`: five selected hard-component rows, at
  t=12,24,48,96,192. The three unimodular candidates are reconstructed,
  their geometric evaluations checked, and all native paired guards and
  original prices recomputed. Rational base checks t=40,41,42 and decreasing
  factors support the uniform inequalities used in L8198's proof.
- `assets/periodic_defects.json`: the literal periods of lengths 251 and
  2039 and their complete inverse denominators. Polynomial extended gcd
  recomputes the least denominator. The actual positive native realizers,
  height-one useful rows, both original coefficients and full gcd are
  reconstructed; comparisons are exact integers or fractions.
- `assets/normalization.json`: three full ordinary cross-ratio realizers,
  three local nonunit companion recurrences and three primitive-quotient
  cost examples. Invertible Hankel matrices verify local uniqueness; no
  continuation of those local recurrences is assumed.
- `assets/real_control.json`: three rational source-zero kernel witnesses
  and four separately reconstructed positive ordinary finite realizers.
  The first noninteger rational state and the long-odd source charge are
  checked. The infinite failure itself is proved in the limits page.

The entry also checks 20,000 deterministic admissible overlap configurations,
normalized carry injectivity for every binary block through length ten for
3x+1, 3x-1 and 5x+1, and the actual affine period constants of the four
cycle controls. These are finite boundary tests of the proofs, not their
substitute. Floating-point logarithms appear only in output descriptions;
all pass/fail comparisons use exact arithmetic.

The GE_bin leg additionally checks both literal seven-bit offsets and all
126 block words of depths one through six, reconstructed as ordinary
positive native prefixes. It verifies every native parity, the direct
normalization bound, the within-block growth bound and the price lower
bound. Entry to the paired coset is checked only where the next block's
first two odd bits are available, retaining the first original affine
transformation. No infinite concatenation is inferred from these realizers.
