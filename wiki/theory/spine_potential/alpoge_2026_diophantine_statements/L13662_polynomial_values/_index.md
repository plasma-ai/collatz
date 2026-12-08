---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13662_polynomial_values
desc: |
  L13662 (provisional statements-only import from Alpöge PolynomialValues.lean):
  O(N / sqrt(log N)) value density for bivariate rational polynomials bounded
  below on Z^2, plus degree-2 and rational-slope rigidity for polynomial
  bijections from lattice sectors onto N. Tier 0 conditional premise; proof
  unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (PolynomialValues.lean), https://alpo.ge/statements_only.tar.gz"
id: L13662
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge PolynomialValues.lean; proof unreleased, treated as proved for conditional research).
  All three bivariate polynomial statements hold:
  (1) FewValues: for every f in Q[X, Y] whose image f(Z x Z) in Q is bounded
  below, there exists C in R such that for every real N >= 2 and every finite
  set T subseteq f(Z x Z) with |r| <= N for all r in T,
      |T| <= C * N / sqrt(log N).
  (2) AnySector.DegreeTwo: for all reals s < t, let
  S_{s,t} = {(r cos theta, r sin theta) : r >= 0, s <= theta <= t}. If
  f in R[X, Y] maps {(x, y) in Z^2 : (x, y) in S_{s,t}} bijectively onto N,
  then deg(f) = 2.
  (3) SectorPacking: for every real alpha > 0, if f in R[X, Y] maps
  {(x, y) in N^2 : y <= alpha * x} bijectively onto N, then deg(f) = 2 and
  alpha is rational.
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13662_polynomial_values

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13662_polynomial_values/evidence/_index|evidence/]]: Structural checks for L13662: exact bijectivity of quadratic sector packings
f_k(x, y) = (k/2) x(x-1) + x + y on {(x, y) in N^2 : y <= k x} for k = 1, 2, 3,
and Landau O(N / sqrt(log N)) density ratio check on f(x, y) = x^2 + y^2.

***

## Source specification and fidelity notes

Imported from `PolynomialValues.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See [[../library/alpoge_2026_diophantine_statements/polynomial_values|the library result page]] for the full transcription and header-only Lean signatures.

**Stage-1 audit verdict:** `CLEAN` (zero formalization quirks; $N \ge 2$, $s < t$, and $\alpha > 0$ cleanly exclude degenerate cases).

## Collatz scope

No direct Collatz lever: Collatz cycle and orbit equations are exponential in step counts ($2^n, 3^K$), not bivariate polynomial images on $\mathbb{Z}^2$ or lattice sectors.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13662_polynomial_values/evidence/main.py
```

## Current standing

Proved, tier 0 — provisional statements-only import. The source file `PolynomialValues.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`) states `theorem statement : Statement := sorry`; its proofs are unreleased and have not been locally rebuilt or kernel-replayed. It is treated as proved for conditional Collatz research, and any downstream theorem consuming `L13662` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit against Mathlib and Lean 4 typecheck completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks assembled.
- [ ] Replace provisional standing if and when proofs are released and independently kernel-checked.

**Next:**

1. Retain as a general Diophantine library import; no direct Collatz consumer planned.
