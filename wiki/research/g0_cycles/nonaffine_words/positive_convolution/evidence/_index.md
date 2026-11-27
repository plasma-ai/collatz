---
name: research/g0_cycles/nonaffine_words/positive_convolution/evidence
desc: "Deterministic exact replay of convolution rows, integer-spacing guards, primitive periods and finite cone controls."
tags: []
sources: []
created: 2026-10-27T13:22:00Z
updated: 2026-10-27T13:45:18Z
---

# research/g0_cycles/nonaffine_words/positive_convolution/evidence

[[research/g0_cycles/nonaffine_words/positive_convolution/_index|..]]

[[research/g0_cycles/nonaffine_words/positive_convolution/evidence/main.py|main.py]]: ...

[[research/g0_cycles/nonaffine_words/positive_convolution/evidence/produce.py|produce.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/positive_convolution/evidence/main.py
```

The entry point uses the repository's `Checker` and `evidence_parser`,
plus only Python standard-library integer and rational arithmetic.
`util/convolution.py` implements exact prefix matrices, rational
elimination, literal valuation checks, crossing sums and finite carry
enumeration. All exact inputs are in `main.py`; the long coefficient
vectors are reconstructed from the small words and carries. No disposable
output, private path, network access or cached success is required.
Every obligation fails nonzero under optimization as well as normally.
The full run takes under a minute on a typical workstation; its finite
cone enumerations dominate. `--quick` omits every complete cone census
and restricts the family grid to lengths zero through four; it is not
the full result.

The full declared scope is:

- The span-fifteen binary, prime-186793, span-four binary, upward rational,
  and logarithmic-matching witnesses, with all coefficients, forward and
  decorated inverse rows, full-conductor identities, exact valuations,
  reduced denominators, actual primitive periods, maxima and rank guards.
- Every ternary parameter word of length zero through nine, plus the
  specified length-26 word; the general theorem rests on L2789's written
  proof rather than extrapolation from this grid.
- Exact nonsingular elimination of the synchronous mixture for B=(1),
  including row substitution of its uniquely negative coefficients.
- The period-58 proposed target, its whole literal rational cycles, full
  conductor factors and the uniform guard-rejection bound.
- Native minus cycles through 5 and 17, their negative-unit reflections,
  multiplier-five cycles through 13 and 17, and both changed-forcing
  period-17 integer cycles. The legitimate multiplier-five descent,
  nonmonomial synchronous transport and period-17 dyadic state dictionary
  are replayed separately.
- All stated bounded cone tests: all 784 nonrotation targets for the
  eight-letter binary source at caps 3,4,5,6,8; all 17 rotations of the
  lower period-17 target at caps 3,4; all nonrotation same-count targets
  of the least native controls at cap 8; and all such targets for all 37
  primitive positive binary source necklaces of lengths three through
  nine at cap 3. Each cap means c_j in {0,...,cap}. The necessary ratio
  filter is exact. A negative result has no implication beyond that
  finite class.
- The complete (3,7) multiplier-five integer cell, and all 126 proper
  subset sums of the minus-17 numerator.

The optional `produce.py` implements logarithmic matching and the
source-biased repair. It accepts `--source binary`, `--source prime`,
or `--source pair`, and optionally `--biased`. It prints proposed carries
only after exact row and guard checks and writes no files. Its floating
candidate generation is discovery, not exhaustive evidence. The accepted
binary input is independently checked by `main.py`.

These are author checks supporting
[[theory/g0_cycles/L2787_positive_cyclic_convolution_transport/_index|L2787's transport]],
[[theory/g0_cycles/L2788_integer_spacing_carry_descent/_index|L2788's conditional rank guard]],
[[theory/g0_cycles/L2789_ternary_carry_descent_family/_index|L2789's family]], and
[[theory/g0_cycles/L2790_positive_convolution_rational_maximum/_index|L2790's counterexample]].
They neither provide independent verification nor close the
[[research/g0_cycles/nonaffine_words/positive_convolution/_index|ordinary coverage gap]].
