---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13651_effective_roth
desc: |
  L13651 (provisional statements-only import from Alpöge EffectiveRoth.lean):
  effective Roth theorem for real algebraic irrationals of degree e >= 2 with
  quasi-polynomial-in-degree threshold rothExplicitThreshold(e, n). Tier 0
  conditional premise; proof unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (EffectiveRoth.lean), https://alpo.ge/statements_only.tar.gz"
id: L13651
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge EffectiveRoth.lean; proof unreleased, treated as proved for conditional research).
  Define for e, n in N:
      T(e, n) = 2^(2^64 * (n+1)^6 * (floor(log_2(e * (n+1))) + 2)^5).
  Then for every integer n >= 0, every polynomial f in Z[X] of degree e >= 2
  irreducible over Q, every real root alpha in R of f, and all integers x, y
  with y > 0 satisfying
      T(e, n) * (1 + log sum_{i in supp(f)} |f_i|) <= log y,
  one has
      y^(-2 - 1/(n+1)) < |alpha - x/y|.
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13651_effective_roth

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13651_effective_roth/evidence/_index|evidence/]]: Structural checks for L13651: exact log_2 exponent of rothExplicitThreshold,
monotonicity and dominance over ridoutExplicit at S = empty, and sample
quadratic/cubic irrational rational approximations.

***

## Source specification and fidelity notes

Imported from `EffectiveRoth.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See [[../library/alpoge_2026_diophantine_statements/effective_roth|the library result page]] for the full transcription and header-only Lean signatures.

**Stage-1 audit verdict:** `CLEAN` (zero formalization quirks; real division in `|α - x / y|` verified; omitting `IsCoprime x y` is sound and strictly stronger).

## Collatz scope

- **Obstacle:** Applies only to algebraic irrationals ($e \ge 2$), not to transcendental $\log_2 3$.
- **Strength:** Quasi-polynomial degree dependence $2^{O((\log e)^5)}$ makes `L13651` the sharpest Shard-1 tool if a conditional reduction produces rational approximation to an algebraic irrational of growing degree $e$ without $p$-adic weights.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13651_effective_roth/evidence/main.py
```

## Current standing

Proved, tier 0 — provisional statements-only import. The source file `EffectiveRoth.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`) states `theorem statement : Statement := sorry`; its proofs are unreleased and have not been locally rebuilt or kernel-replayed. It is treated as proved for conditional Collatz research, and any downstream theorem consuming `L13651` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit against Mathlib and Lean 4 typecheck completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks assembled.
- [ ] Replace provisional standing if and when proofs are released and independently kernel-checked.

**Next:**

1. Use `L13651` for conditional archimedean Diophantine approximation to high-degree algebraic irrationals.
