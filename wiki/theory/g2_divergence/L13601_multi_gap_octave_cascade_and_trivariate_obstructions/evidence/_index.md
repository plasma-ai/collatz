---
name: theory/g2_divergence/L13601_multi_gap_octave_cascade_and_trivariate_obstructions/evidence
desc: |
  Exact integer, rational, symbolic, and 256-bit arb checks for L13601:
  octave ratios, bad-octave constants, L328 cycle bit-length constant,
  exact 15-dimensional Kronecker-defect nullspace with A_(0,0,0) = 0,
  Sylvester resultant constants, and periodic rational barrier O^K E^G.
tags: []
sources: []
created: 2026-12-07T09:42:30Z
updated: 2026-12-07T10:07:22Z
---

# theory/g2_divergence/L13601_multi_gap_octave_cascade_and_trivariate_obstructions/evidence

[[theory/g2_divergence/L13601_multi_gap_octave_cascade_and_trivariate_obstructions/_index|..]]

[[theory/g2_divergence/L13601_multi_gap_octave_cascade_and_trivariate_obstructions/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13601_multi_gap_octave_cascade_and_trivariate_obstructions/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L13601_multi_gap_octave_cascade_and_trivariate_obstructions/evidence/main.py --quick
```

## What is checked

Using exact integer/rational arithmetic, `sympy`, and 256-bit
`flint.arb`, [main.py](main.py) verifies:

- **Clauses (a)–(b) cascade constants:** octave ratios `lambda_k` for
  `C in {5, 10, 25, 102, 404}`, two-octave intersection bound
  `(lambda_k - alpha_+) lambda_k > 1`, `L328` cycle constant
  `120 / ln 2 < 256`, bad-octave constant `2.25e-8 * 10^(1/5) > 3.5e-8`,
  and linear-term positivity `(log_2 lambda_k)/400 < 9/2`.
- **Clause (c)(2) resultant constants:** Sylvester height factor
  `8! * 5^8 < 2^34`, `L591(A.1)` degree-16 parameters `A_1 = 12, A_2 = 18`,
  resultant constant `< 2^64`, and final contradiction ratio
  `(9 * 2^64 + 10) / 2^80 < 1/4000`.
- **Clause (c)(3) Kronecker defect:** exact `sympy` nullspace of the
  `(16, 9, 2)` Padé system confirming `dim = 15` and `A_(0,0,0) = 0` on
  every basis vector.
- **Clause (c)(4) rational barrier:** exact `Fraction` telescoping
  identities and `2^(k p + K)` divisibility for `O^K E^G` at
  `K in {12, 19, 41}` and `k in {2, 5, 10}`.

## What is not checked

The script verifies all analytic constants, the exact linear-algebra
counterexample, and finite instances of the rational barrier; the
general cascade and resultant-uniqueness claims follow from the written
proof.
