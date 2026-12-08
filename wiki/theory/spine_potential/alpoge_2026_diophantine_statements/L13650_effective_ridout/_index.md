---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13650_effective_ridout
desc: |
  L13650 (provisional statements-only import from Alpöge EffectiveRidout.lean):
  effective S-adic Ridout theorem for real algebraic irrationals of degree
  d >= 2 with explicit triple-exponential threshold ridoutExplicit(d, t).
  Tier 0 conditional premise; proof unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (EffectiveRidout.lean), https://alpo.ge/statements_only.tar.gz"
id: L13650
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge EffectiveRidout.lean; proof unreleased, treated as proved for conditional research).
  For f in Z[X], let ||f||_1 be the sum of absolute values of its coefficients,
  and define
      C(d, t) = 2^(((d + t + 2)^((2d + 4)^(24*(t+1)^2 + 2)) + 2)^16000).
  Then for all integers d >= 2 and t >= 0, every polynomial f in Z[X] of degree
  d irreducible over Q, every real root alpha in R of f, every finite set S of
  primes, and all coprime integers x, y with x != 0 and y > 0 satisfying
      C(d, t) * (1 + log ||f||_1 + sum_{l in S} log l) <= log y,
  one has
      y^(-2 - 1/(t+1)) < |alpha - x/y| * prod_{l in S} (|x|_l * |y|_l),
  where |q|_l = l^(-v_l(q)) is the l-adic absolute value.
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13650_effective_ridout

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13650_effective_ridout/evidence/_index|evidence/]]: Structural checks for L13650: exact p-adic valuation/norm calculations,
non-vacuity on quadratic irrationals with S = {2, 3}, and inner-exponent
checks for ridoutExplicit(d, t).

***

## Source specification and fidelity notes

Imported from `EffectiveRidout.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See [[../library/alpoge_2026_diophantine_statements/effective_ridout|the library result page]] for the full transcription and header-only Lean signatures.

**Stage-1 audit verdict:** `CLEAN` (zero formalization quirks; real division in `|α - x / y|` verified; `x ≠ 0` properly excludes `padicNorm l 0 = 0`; `y^(-2-ε)` verified equivalent to `max(|x|, y)^(-2-ε)` above the threshold).

## Collatz scope

- **Obstacle:** Requires algebraic irrationals ($d \ge 2$), so it cannot apply directly to transcendental $\log_2 3$ or rational $3/2$.
- **Comparison:** For algebraic irrationals with $S$-adic weights, `L13653` (`EffectiveSubspace`) at $r = 2$ already implies effective Ridout with a strictly smaller single-exponential threshold; for $S = \emptyset$, `L13651` (`EffectiveRoth`) is also much sharper.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13650_effective_ridout/evidence/main.py
```

## Current standing

Proved, tier 0 — provisional statements-only import. The source file `EffectiveRidout.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`) states `theorem statement : Statement := sorry`; its proofs are unreleased and have not been locally rebuilt or kernel-replayed. It is treated as proved for conditional Collatz research, and any downstream theorem consuming `L13650` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit against Mathlib and Lean 4 typecheck completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks assembled.
- [ ] Replace provisional standing if and when proofs are released and independently kernel-checked.

**Next:**

1. Prefer `L13653` at $r = 2$ (or `L13651` when $S = \emptyset$) for conditional algebraic approximation bounds.
