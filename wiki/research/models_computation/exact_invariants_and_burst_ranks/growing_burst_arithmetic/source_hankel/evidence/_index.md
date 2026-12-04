---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/source_hankel/evidence
title: "Evidence for signed burst bases and source Hankel rows"
desc: "Exact integer and rational checks of signed bases, primitive affine Hankel rows, native controls and failed cheaper bounds."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-12-04T04:00:12Z
---

# Evidence for signed burst bases and source Hankel rows

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/source_hankel/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/source_hankel/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/source_hankel/evidence/main.py
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/source_hankel/evidence/main.py
```

Both commands run the complete deterministic domain, ordinarily in seconds.
The checker uses the repository's shared Checker; its conditions remain active
under optimized Python. It installs nothing, writes no output assets, and
requires no private files, network access or Lean. Integer and Fraction
arithmetic decide the checks; logarithms do not decide pass or fail.

## Coverage

- Every binary label interior of lengths one through eight has a positive
  CRT realizer with all intermediate and terminal guards checked. The adaptive
  Bezout basis is also checked on constant, alternating and Thue--Morse tapes
  through 64 offsets. Full joint determinant heights are enumerated through
  six offsets, with both quantitative entry inequalities paid.
- Arbitrary-conductor prefixes start at 27, 2^{40}-1, 2^{101}-1, 3^{60}+2,
  and the exact primitive short-chain reconstructions with parameters 3,5,10.
  The latter reconstruct their unchanged original and replay all 86 literal
  steps to the boundary before testing it; the boundary is not a free source.
  Full primitive content, including a nontrivial three-part, is retained.
- Hankel orders up to 20 are tested on each fixed mixed source. Every nonzero
  leading row in the asset is recomputed with full content, denominator,
  initial odd-run price, source evaluation and l1 height. Orders 2 through 8
  are also checked in shifted banks ending within [N-3,N], N=20,30,40,
  using the same original coordinates. The valuation assignment algorithm
  is independently compared with subset dynamic programming at orders <=6.
- All 140 declared Desnanot--Jacobi polynomial identities are checked in full
  coefficients. The 69 failures after primitive scales are dropped include
  the exact source-27 witness on the linked height page. Source fixture 8175
  checks the exact inequalities Q_12>2^{26} and 0<Q_20<Q_16<1.
- Native controls are the actual positive 3x-1 cycles through 5 and 17 and
  5x+1 cycles through 13 and 17. Both general signed-basis entry and
  source-zero Hankel exceptions are tested at their actual affine constants.
- Boundary checks cover the periodic solenoid noninvariance witnesses,
  the native switch family at r=1,2,5,20,100, the first 9,680 growing-decoder
  windows, positive prefix products through degree 16, ordinary mixed Pascal
  failures, period-two repairs, and the r=128 determinant-norm loss.

The exact asset [hankel_rows.json](assets/hankel_rows.json) contains 65 native
rows, their original sources and every normalization datum. It is a mathematical
input regenerated during checking, not a cached success record. Binary fixtures
8175,8176,8177 use the deterministic label-generation procedure in
`util/hankel_checks.py`; their original integer sources are also retained in
the asset. Each source is fixed across all tested determinant orders.

## Limits

The computational coverage is finite. Universal matrix identities, the degree
bound, the two-place recurrence lemma and cofinal nonvanishing are supported by
the linked author proofs, not enumeration. The checker proves no uniform height
bound, infinite native tape, convergence theorem or independent verification tier.

`assets/README.md` and `util/README.md` describe the files in those
folders.
