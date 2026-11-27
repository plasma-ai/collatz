---
name: research/spine_potential/integer_flux/evidence
desc: Exact finite identities, counterfamilies, and controls for the integer-flux argument.
tags: []
sources: []
created: 2026-10-26T06:30:00Z
updated: 2026-10-26T06:31:38Z
---

# research/spine_potential/integer_flux/evidence

[[research/spine_potential/integer_flux/_index|..]]

[[research/spine_potential/integer_flux/evidence/main.py|main.py]]: ...

[[research/spine_potential/integer_flux/evidence/produce.py|produce.py]]: ...

***

`main.py` checks the finite computations used by the integer-flux argument.
It uses integer and `fractions.Fraction` arithmetic throughout, together with
the repository's `tools.Checker` and `evidence_parser`. All numerical inputs
are embedded constants or explicitly bounded integer ranges. There are no
external input files, cached success inputs, or required generated products.
The program reads and writes no files; its results go to standard output.

From the repository root, run the complete default check with:

```sh
uv run --no-sync python wiki/research/spine_potential/integer_flux/evidence/main.py
uv run --no-sync python -O wiki/research/spine_potential/integer_flux/evidence/main.py
```

There is no reduced `--quick` mode. The calculation takes about a second
and fits within 1 GiB. The output reports domain coverage and individual
checks, including repeated input and search guards; the count is not a
measure of independent mathematical obligations.

## Checked domains

| Computation | Exact coverage and obligations |
| --- | --- |
| Initial one-pole candidate | Four exponents 3, 5, 7, 9; exact candidate-weight ratios exceed one, with the stated target and numerator valuations. |
| Rational entrances | Exponents 1 through 200; denominator reduction, affine word numerator, and first-integer identity. The path-length guard is strictly less than 100000 steps. |
| Pole enumeration | All 511 binary words of lengths 0 through 8, retaining multiplicities; total weight and direct pole sums agree with the separate inverse-gate recurrence at positive targets 1 through 64. Multiples of three have the predicted constant value. |
| One-zero formula | Targets 1 through 128, indices 0 through 20; valuation splitting and equality of the finite sum plus its exact geometric tail with the closed expression. The tail starts beyond every checked resonance. |
| Exact control constants | The 3x−1 control-cycle product exceeds one; the actual 1,2 cycle product is below one; the one-zero constant is `182171/63529`. |
| Strict coefficient surplus | Exact rational comparisons for the factor (201/200) at even inputs and odd inputs at least 100. All shortcut starts 1 through 99 reach 1 within 10000 steps; the maximum is 75 steps at 97. |
| Resonance-map census | Starts 1 through 10000 with a 500-iteration cap; every computed inverse branch has its prescribed parity and returns to its target. The census has 9998 multiples-of-three terminals, two terminals at 2, no other cycle, and no exhausted cap. Its maximum is 14 iterations from 6922 to 51138. |
| Two-zero resonance | Targets 1 through 100 and inner indices 1 through 11, totaling 1100 identities; also the last-zero residue, depth-one, and exceptional-pair relations at all applicable outer indices. |
| Pair collapse | Targets 1 through 200 of depth one, Green lengths 2 through 7: 270 finite pair identities. |
| Complete depth-one reduction | Targets 1 through 200 with positive depth `t`, Green lengths `t+1,t+2`: 134 identities, with every retained child and terminal checked to have depth one. |
| Actual-source counterfamily | All `j=1,...,40` for `n=(3^(2j)-1)/4`; target depth, exceptional child, pair weight, and two-step Green value. |
| Long depth-one family | Lengths 1 through 64; 2080 individual edges, their exact values and depths, terminal divisibility, and the strict normalized factor. |
| Real-denominator affine kernel | Starts 1 through 64 and lengths 0 through 12: 832 exact distance and squared-kernel identities. Squaring removes the exponent `3/2` radicals without introducing floating arithmetic. |
| Rational-entrance kernel | Exponents 2 through 64: 63 positive first-integer, exact distance, failed-gate, and squared-kernel checks. Exponent 42 explicitly reaches 412 and gives a squared kernel term greater than `63^2`. |

These are finite algebraic and computational checks. In particular, the
resonance census does not establish universal termination of that map, and
none of these checks establishes finiteness, physical summability, a uniform
bound for an infinite potential, or the Collatz conjecture. Their connection
to any universal statement is the separately written mathematical argument.
These author checks do not constitute independent mathematical review.

## Failure behavior

Every obligation and input guard passes through `Checker`; a failed check
raises an explicit exception and exits nonzero. No obligation uses a bare
Python assertion. Search exhaustion fails instead of returning an approximate
or partial result. Missing required Python dependencies fail at import; no
missing file can be replaced by a cached result because no file is consumed.

For a connected negative control under optimized Python, import
`rational_entrance` from `main.py` and call it with exponent 2 and
`max_steps=1`. Its path-length guard must raise `CheckFailure` and the
process must exit nonzero. This exercises the guard used by the calculation.

## Optional floating residue diagnostic

`produce.py` preserves the separate capped-residue experiment. It is not
called by `main.py`. It requires NumPy in addition to the repository tools.
It reads and writes no files and emits its diagnostic values to standard
output:

```sh
uv run --no-sync python wiki/research/spine_potential/integer_flux/evidence/produce.py
uv run --no-sync python wiki/research/spine_potential/integer_flux/evidence/produce.py --levels 3
```

The default covers capped levels 1 through 12, with exactly 52 fixed-point
iterations at each level. `--levels` accepts integers 1 through 12; smaller
values explicitly reduce this optional diagnostic's coverage. The largest
default array has `3^12=531441` entries. The preliminary exact calculation
checks the growth constants and shortcut starts 1 through 100, with a strict
10000-step cap. The residue values use NumPy floating arithmetic; comparisons
test the displayed Haar mean, multiples-of-three values, and monotonicity
between consecutive capped levels using the recorded tolerances.

The separate iteration-tail quantity excludes floating roundoff. It is not a
rigorous error enclosure for the displayed values. Neither the capped values
nor that tail quantity certifies the uncapped potential or an infinite sum.
The optional diagnostic supplies no premise to the exact proofs.
