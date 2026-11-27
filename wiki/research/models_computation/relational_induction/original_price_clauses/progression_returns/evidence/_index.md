---
name: research/models_computation/relational_induction/original_price_clauses/progression_returns/evidence
desc: "Exact original-bank census, native affine witnesses, all-q suffix checks, finite terminal reductions and altered-map controls."
created: 2026-10-29T13:27:12Z
updated: 2026-10-29T13:27:12Z
---

# research/models_computation/relational_induction/original_price_clauses/progression_returns/evidence

[[research/models_computation/relational_induction/original_price_clauses/progression_returns/_index|..]]

[[research/models_computation/relational_induction/original_price_clauses/progression_returns/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/research/models_computation/relational_induction/original_price_clauses/progression_returns/evidence/main.py
```

The checker uses exact integers and rational numbers, the standard
library and `tools.Checker`. Its full domain is also its `--quick`
domain. Runtime is expected below two minutes on one CPU with less
than 4 GiB. It writes no files. Failed guards, exhausted orbit bounds
or failed obligations exit nonzero, including under `python -O`.

The checks cover the following distinct mathematical obligations.

- The complete smaller-orbit bank for n<65536, including clock-zero
  entry, exact first-paid endpoint classes and the nine residuals.
  A separate capped search is reproduced only to expose its precise
  misses; it does not define the exact bank.
- Literal mergers in `assets/paid_clauses.json`, independently replayed
  for native parity and price. This asset retains the nine first-clock
  residual certificates, their later simple closures, four capped
  search misses, four original-price failures with different-head
  or descent repairs, and exact coarse-guard signature failures. It
  is input data, not a success summary.
- The infinite affine-lift argument's finite data: exact slopes,
  integral head increments, complete native guards and sample lifts.
  The proof, rather than the sample count, supplies all nonnegative
  lifts.
- The three original normalizations; every first-exit shape; all 64
  suffix choices for the specified escape; deep q=256,1000
  calibrations; and the exact q=2,3 decreasing identities and their
  ordinary original lifts. These support L8277 at its stated scope.
- The complete exceptional box in L8278's valuation reduction and
  all three surviving originals, with their native descent words.
  The exponential comparison and proof of the finite reduction are
  part of the retained proof, not extrapolated from the enumeration.
- Actual one-odd-head exponent families and every incoming word of
  length at most nine in L8279's complete reduction, including the
  uniform OOOE repair on the third class.
- The n=3175 genuine-head clock counterexample, the coarse-guard
  signature failure at n=159, disjoint top-bit controls at 5 and 17,
  the smaller ancestor of 13 for 5x+1, and the new source words'
  failed control guards.

The evidence is author work. No check asserts complete coverage of
all original histories, a global decreasing trace, an ordinary
infinite-word exclusion, independent review, or a Collatz solution.
The unused alternative (Z,3Z-2) is not the q=3 interface and is
not a premise of this evidence.
