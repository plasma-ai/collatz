---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13638_abc_inequality_relative
desc: |
  L13638 (provisional statements-only import from Alpöge
  AbcInequalityRelative.lean): relative fixed-degree number-field abc,
  all-degree slope-2 abc with single-exponential additive constant, and
  all-degree slope-1 abc with doubly exponential discriminant slope. Tier 0
  conditional premise; proof unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (AbcInequalityRelative.lean), https://alpo.ge/statements_only.tar.gz"
id: L13638
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge AbcInequalityRelative.lean; proof unreleased, treated as proved for conditional research).
  With h(x) and rad_F(x) as in L13636, all three bounds hold:
  (1) RelativeForm: for all integers r, n >= 0, all number fields k and F with
  algebra structure deg(F/k) = r, and every x in F \ {0, 1},
      h(x) <= (1 + 1/(n+1)) * (rad_F(x) + log(|D_F|)/deg(F/Q))
              + C(r, n) * (log(|D_k|)/deg(k/Q) + (1 + log deg(k/Q))^E(r, n)),
  where E(r, n) = 2^(((r+3)!)^160 * (n+2)^2) and C(r, n) = 2^E(r, n).
  (2) SlopeTwoExplicit: for every integer t >= 0, every number field F of
  degree d = deg(F/Q), and every x in F \ {0, 1},
      h(x) <= (2 + 1/(t+1)) * (rad_F(x) + log(|D_F|)/d)
              + 2^((4096 * (t+1))^864) * (1 + log d)^(2^60).
  (3) SlopeOneExplicit: for every integer t >= 0, every number field F of
  degree d = deg(F/Q), and every x in F \ {0, 1},
      h(x) <= (1 + 1/(t+1)) * rad_F(x)
              + 2^(2^13 * (t+2)) * log(|D_F|)/d
              + 2^(2^(2^16 * (t+2))) * (1 + log d)^(2^(2^13 * (t+2))).
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13638_abc_inequality_relative

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13638_abc_inequality_relative/evidence/_index|evidence/]]: Structural checks for L13638: specialization k = Q matching L13636
SharpInequalityFixedDegree, strict discriminant-slope dominance of
SlopeOneExplicit over L13636 Conjunct 3, and SlopeTwoExplicit exponents.

***

## Source specification and fidelity notes

Imported from `AbcInequalityRelative.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See [[../library/alpoge_2026_diophantine_statements/abc_inequality_relative|the library result page]] for the full transcription and header-only Lean signatures.

**Stage-1 audit verdict:** `CLEAN` (zero formalization quirks; `[Algebra k F]` forces $r \ge 1$; real division and right-associativity of `^` verified).

## Collatz scope

- **Targets:** Strongest number-field $abc$ statement in Shard 1 for Kummer or cyclotomic towers $F/k$ of growing base degree $[k:\mathbb{Q}]$. Over $\mathbb{Q}$, `SlopeTwoExplicit` cuts the additive constant to single-exponential at the cost of radical slope $2 + \varepsilon$.
- **Obstacles:** Same `abc` structural limits as `L13637` over $\mathbb{Q}$, and `2^((4096*(t+1))^864)` remains beyond finite computation.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13638_abc_inequality_relative/evidence/main.py
```

## Current standing

Proved, tier 0 — provisional statements-only import. The source file `AbcInequalityRelative.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`) states `theorem statement : Statement := sorry`; its proofs are unreleased and have not been locally rebuilt or kernel-replayed. It is treated as proved for conditional Collatz research, and any downstream theorem consuming `L13638` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit against Mathlib and Lean 4 typecheck completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks assembled.
- [ ] Replace provisional standing if and when proofs are released and independently kernel-checked.

**Next:**

1. Use `RelativeForm` or `SlopeOneExplicit` whenever a conditional Collatz reduction lifts to number fields of growing degree.
