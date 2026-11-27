---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/evidence
title: "Exact checks for the periodic and polynomial refinements"
desc: "Periodic Gaussian forms, all small polynomial words, degree filtrations, unit-elimination families and full source prices are reconstructed."
tags: []
sources: []
created: 2026-10-28T01:32:00Z
updated: 2026-10-28T01:39:26Z
---

# Exact checks for the periodic and polynomial refinements

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/evidence/main.py
```

The default takes several minutes, uses one FLINT thread
and less than 3 GiB, and installs nothing. `--quick` reduces only the specified
larger tests. Every failure guard remains active under `python -O`; success exits through the
shared `Checker.finish()`.

The checker covers:

- The maximal-minor assignment formula against an independent dynamic
  maximization through $n=128$, and exact rational paid-margin comparisons.
- All $2062$ periodic forms described in the periodic boundary page. Every
  coefficient valuation, local zero, full denominator, weighted cone, complete
  evaluated gcd and certified infinite-tail remainder is retained.
- Every one of $584$ local words at $n=1,2,3$. Each polynomial relation is
  verified coefficientwise before specialization and in the original local
  equations afterward. The degree-$n^2$ full-span failures and all paired
  repairs, including the $n=1$ exceptions, are checked.
- The witness $001000000$ by direct coefficient-matrix ranks at every degree
  from zero through twelve, independently of the returned integer basis.
- All three center-defect, Thue--Morse and period-ten inputs at $n=4,6,8$,
  plus the same infinite Thue--Morse word at $M=18n$, $n=8,10,12$.
  These rerun the integral unit substitutions and the declared residual
  algorithm. The latter three use rational free columns, without a saturation
  claim. Complete coefficient prices and last selected heights are checked.
- The explicit cone-failing but real-gap-passing vector, the non-$2,3$ Hermite
  pivot, and six native positive cycle controls for $3x-1$ and $5x+1$.

The quick mode keeps all small local words, the degree and cone counterexamples,
all rational inequalities and native controls. It restricts exhaustive periodic
words to lengths at most four, the five larger periodic examples to $n=4$,
and polynomial profiles to $n=4$. Thus it checks $36$ periodic forms and three
polynomial profiles, rather than $2062$ and twelve.

`assets/` contains exact inputs and comparison values, not a success receipt.
Every quoted value is recomputed; cached success warrants nothing. `util/unit.py`
records invertible integral substitutions, distinguishes saturated and rational
residual kernels, and checks each lift. `util/periodic.py` reconstructs the
Gaussian forms. The shared rectangular helper in the parent evidence directory
supplies exact evaluation with its independently certified infinite tail.

The uniform proofs are L4474-L4476; the finite rank witness refutes L4477.
These checks do not prove the cofinal supplier L4478, arbitrary no-33 separation,
H2 coverage, or L528. No independent examination or formal verification is claimed.
