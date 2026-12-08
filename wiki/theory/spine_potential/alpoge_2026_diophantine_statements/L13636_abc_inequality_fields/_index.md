---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13636_abc_inequality_fields
desc: |
  L13636 (provisional statements-only import from Alpöge
  AbcInequalityFields.lean): three effective number-field abc inequalities
  with explicit tower constants (all-degree, fixed-degree, and uniform
  radical-slope forms). Tier 0 conditional premise; proof unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (AbcInequalityFields.lean), https://alpo.ge/statements_only.tar.gz"
id: L13636
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge AbcInequalityFields.lean; proof unreleased, treated as proved for conditional research).
  For any number field F of degree d = deg(F/Q) >= 1, absolute discriminant D_F,
  and x in F \ {0, 1}, let h(x) = (1/d) logHeight_1(x) be the absolute
  logarithmic Weil height and let rad_F(x) = (1/d) sum_{v in M_F^0: |x|_v != 1
  or |x-1|_v != 1} log N(p_v) be the normalized logarithmic truncated radical.
  Let tower(0, m) = m and tower(h+1, m) = 2^(tower(h, m)). Then all three
  inequalities hold:
  (1) SharpInequalityAllDegrees: for all integers d, n >= 0, every number field
  F of degree d, and every x in F \ {0, 1},
      h(x) <= (1 + 1/(n+1)) * (rad_F(x) + log(|D_F|)/d) + C_1(d, n),
  where C_1(d, n) = 2^(2^(2^(((d+3)!)^(80(d+1)) * (n+2)^(d+1)))).
  (2) SharpInequalityFixedDegree: for all integers d, n >= 0, every number field
  F of degree d, and every x in F \ {0, 1},
      h(x) <= (1 + 1/(n+1)) * (rad_F(x) + log(|D_F|)/d) + C_2(d, n),
  where C_2(d, n) = 2^(2^(((d+3)!)^160 * (n+2)^2)).
  (3) InequalityFixedDegree (all degrees): for every integer t >= 0, every
  number field F of any degree d >= 1, and every x in F \ {0, 1},
      h(x) <= (1 + 1/(t+1)) * rad_F(x)
              + tower(2, 2^16 * (t+2)) * (log(|D_F|)/d
                + (1 + log d)^(2^(2^13 * (t+2)))).
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13636_abc_inequality_fields

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13636_abc_inequality_fields/evidence/_index|evidence/]]: Structural checks for L13636: exact tower values, strict dominance
C_2(d, n) < C_1(d, n) via inner-exponent comparison, and non-vacuous
rational height/radical instances.

***

## Source specification and fidelity notes

Imported from `AbcInequalityFields.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See [[../library/alpoge_2026_diophantine_statements/abc_inequality_fields|the library result page]] for the full prose/LaTeX transcription and header-only Lean signatures.

**Stage-1 audit verdict (`MINOR QUIRK`):**

- **Strict redundancy:** For every $d \ge 1, n \ge 0$, $C_2(d, n) < C_1(d, n)$ (at $d = 1$, $C_1(1, n) = 2^{C_2(1, n)} > C_2(1, n)$; for $d \ge 2$, even the inner exponent is strictly larger), and at $d = 0$ both are vacuous (`finrank ℚ F ≥ 1`). Thus Conjunct 2 strictly implies Conjunct 1.
- **Misleading name:** Conjunct 3 lives at `Arithmetic.AllDegreesForm.BoundedDegree.InequalityFixedDegree`, despite quantifying over all number fields $F$ with no bound on degree.
- **Edge cases verified clean:** $d = 0$ is vacuous; $x \ne 0, 1$ guarantees finite support of `logarithmicRadical`; `1 / (n + 1)` elaborates as real division.

## Collatz scope

Over $\mathbb{Q}$ ($d = 1$), `L13637` (`AbcInequalityRationals`) gives a strictly smaller constant. Over number fields, Conjunct 3 is strictly dominated on the discriminant coefficient by `L13638`'s `SlopeOneExplicit`.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13636_abc_inequality_fields/evidence/main.py
```

## Current standing

Proved, tier 0 — provisional statements-only import. The source file `AbcInequalityFields.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`) states `theorem statement : Statement := sorry`; its proofs are unreleased and have not been locally rebuilt or kernel-replayed. It is treated as proved for conditional Collatz research, and any downstream theorem consuming `L13636` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit against Mathlib and Lean 4 typecheck completed (`MINOR QUIRK`).
- [x] Library result page, theory import card, and runnable structural checks assembled.
- [ ] Replace provisional standing if and when proofs are released and independently kernel-checked.

**Next:**

1. Prefer `L13637` over $\mathbb{Q}$ and `L13638` for number-field $abc$ applications.
