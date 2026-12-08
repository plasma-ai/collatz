---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13676_zilber_pink_heights
desc: |
  L13676 (provisional statements-only import from Alpöge ZilberPinkHeights.lean):
  effective height, count, and defining-equation bounds for optimal
  subvarieties in pure Shimura varieties (towerBound, D^(1/e) counts,
  AnyModelBounds for 3 | M) and mixed Shimura varieties including G_m^d
  (ack 26). Tier 0 conditional premise; proof unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (ZilberPinkHeights.lean), https://alpo.ge/statements_only.tar.gz"
id: L13676
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge ZilberPinkHeights.lean; proof unreleased, treated as proved for conditional research).
  Reusing PureShimura and MixedShimura from L13675, define
  ack_pure(s) = ack(20, s + 9), towerBound(n, kappa, delta, e) =
  iteratedTower(n^2 + 99, delta + e + kappa), and ack_mixed(s) = ack(26, s + 1).
  All three effective height/model theorems hold:
  (1) PureShimuraBounds.ModelHeights: for every pure datum (n, L, J_0, M, s)
  with Small L s, 0 < M <= s, 3 | M, and Index L J_0 Gamma s, there exists a
  ProjectiveModel of complexity ack_pure(s) for Gamma cap Gamma(M) satisfying
  ModelBound (at C(delta, e) = towerBound(n, kappa_s, delta, e) with
  kappa_s = ack_pure(ack_pure(s)): optimal count and degree <= C(delta, e)*D^(1/e),
  smallest special hull complexity <= (C(delta, 1)*D)^kappa_s) and
  OptimalHeights (at c(b) = ack_pure^12(b + s): optimal count, defining
  integer equations, and 0-dimensional coordinate-ratio algebraic size <= c(b)).
  (2) PureShimuraBounds.AnyModelBounds: every ProjectiveModel of size <= s for
  Gamma cap Gamma(M) (3 | M) satisfies the exact same ModelBound and
  OptimalHeights after enlarging Q(zeta) to Q(xi) of size <= ack_pure(s).
  (3) MixedShimuraBounds.Models.Heights: for every mixed datum (n, D, mu_0, N, s)
  with Small D s and 0 < N <= s, there exist a finite-index subgroup Lambda
  (index <= ack_mixed(s), gamma = I_n mod N) and a projective model of Lambda \ X
  such that: (Eqns) every Q-Lie subalgebra U of generator height <= omega has
  special locus CutOutOverIntegers(ack_mixed(omega + s)); and (HeightsAtMost)
  for every Gamma >= Lambda and closed V CutOutOverIntegers(b), there are at
  most ack_mixed(b + s) optimal subvarieties W subseteq V, each
  CutOutOverIntegers(ack_mixed(b + s)).
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13676_zilber_pink_heights

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13676_zilber_pink_heights/evidence/_index|evidence/]]: Structural checks for L13676: Minkowski torsion-freeness verification of
SL_2(Z) congruence subgroup Gamma(3) (confirming why 3 | M is required in
AnyModelBounds), towerBound height formula n^2 + 99, and SizeAtMost checks.

***

## Source specification and fidelity notes

Imported from `ZilberPinkHeights.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See [[../library/alpoge_2026_diophantine_statements/zilber_pink_heights|the library result page]] for the full transcription and header-only Lean signatures.

**Stage-1 audit verdict:** `CLEAN` (zero formalization quirks; `3 ∣ M` neatness rigidity in `AnyModelBounds`, unquotiented `Model.sep` vs `D.u`, and `x_j = 0` / `0 < e` / `FiniteDimensional` edge cases all verified sound).

## Collatz scope

- **Targets:** Via the $\mathbb{G}_m^d$ specialization of `MixedShimuraBounds.Models.Heights` (taking $N = 2$), yields effective degree and height bounds (`CutOutOverIntegers (ack 26 (b + s + 1))`) on all optimal subvarieties (atypical multiplicative-dependence points and torsion cosets) of any subvariety $V \subset \mathbb{G}_m^d$ defined over $\mathbb{Z}[\eta]$ of size $\le b$ (hitting fixed-dimension `L580`, `L13499`, `L13503`).
- **Obstacles:** `ack 26` for the mixed/toric case, and fixed dimension $d$ blocks growing-length targets.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13676_zilber_pink_heights/evidence/main.py
```

## Current standing

Proved, tier 0 — provisional statements-only import. The source file `ZilberPinkHeights.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`) states `theorem statement : Statement := sorry`; its proofs are unreleased and have not been locally rebuilt or kernel-replayed. It is treated as proved for conditional Collatz research, and any downstream theorem consuming `L13676` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit against Mathlib and Lean 4 typecheck completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks assembled.
- [ ] Replace provisional standing if and when proofs are released and independently kernel-checked.

**Next:**

1. Use `MixedShimuraBounds.Models.Heights` at $\mathbb{G}_m^d$ when effective height bounds on atypical multiplicative intersections are needed in fixed dimension.
