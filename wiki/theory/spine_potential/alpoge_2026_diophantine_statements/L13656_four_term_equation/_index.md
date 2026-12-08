---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13656_four_term_equation
desc: |
  L13656 (provisional statements-only import from Alpöge FourTermEquation.lean):
  uniform effective height bound for sum_{i=0}^3 c_i x_i^N = 0 off the trivial
  lines for all N >= 7, N != 8, with Ackermann level-13 constants. Tier 0
  conditional premise; proof unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (FourTermEquation.lean), https://alpo.ge/statements_only.tar.gz"
id: L13656
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge FourTermEquation.lean; proof unreleased, treated as proved for conditional research).
  For a number field F of degree d = deg(F/Q) and relative projective
  logarithmic height logHeight(x) = d * h_proj(x), let c^(-1) denote the
  pointwise inverse of c in (F^*)^4. Then for every number field F, every
  integer N >= 7 with N != 8, and all c, x in F^4 such that:
  (1) c_i != 0 for all i in {0, 1, 2, 3},
  (2) sum_{i=0}^3 c_i * x_i^N = 0, and
  (3) c_i * x_i^N + c_j * x_j^N != 0 for all i != j,
  one has
      N * logHeight(x)
        <= logHeight(c^(-1))
           + ack(13, 28) * sum_{v in M_F^0: exists i, |c_i|_v != 1} log N(p_v)
           + ack(13, d + 29) * (1 + log |D_F|).
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13656_four_term_equation

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13656_four_term_equation/evidence/_index|evidence/]]: Structural checks for L13656: exact verification that h(c^(-1)) > h(c) on
coprime prime-power quadruples, small Ackermann values, and non-vanishing
2-term subsum checks on N = 7 weighted Fermat instances.

***

## Source specification and fidelity notes

Imported from `FourTermEquation.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See [[../library/alpoge_2026_diophantine_statements/four_term_equation|the library result page]] for the full transcription and header-only Lean signatures.

**Stage-1 audit verdict (`MINOR QUIRK`):**

- **Omitted degree $N = 8$:** `7 ≤ N → N ≠ 8` leaves a single-degree hole at $N = 8$ despite living in `namespace Arithmetic.PlaneOctic`.
- **Ackermann level 13:** `ack 13 28` and `ack 13 (d + 29)` are non-primitive-recursive.
- **Edge cases verified clean:** `c i ≠ 0` guarantees finite support of `count` and well-defined pointwise inverse `c⁻¹`; `x = 0` is excluded by hypothesis (3); all height terms consistently use relative normalization.

## Collatz scope

Writing exponents modulo $N = 7$ converts `L580`'s 4-term hop equation into a weighted 4-term $7$-th power equation off trivial lines, but `L13653` (`EffectiveSubspace`) already gives the same linear-in-$\log\operatorname{rad}(6mm')$ bound with constant $2^{2^{567}}$ rather than `ack(13, 28)`. `L13656` is uniquely relevant only for 4-term $N$-th power equations with variable non-$S$-unit bases ($N \ge 7, N \ne 8$).

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13656_four_term_equation/evidence/main.py
```

## Current standing

Proved, tier 0 — provisional statements-only import. The source file `FourTermEquation.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`) states `theorem statement : Statement := sorry`; its proofs are unreleased and have not been locally rebuilt or kernel-replayed. It is treated as proved for conditional Collatz research, and any downstream theorem consuming `L13656` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit against Mathlib and Lean 4 typecheck completed (`MINOR QUIRK`).
- [x] Library result page, theory import card, and runnable structural checks assembled.
- [ ] Replace provisional standing if and when proofs are released and independently kernel-checked.

**Next:**

1. Prefer `L13653` for 4-term $S$-unit hops; reserve `L13656` for variable-base diagonal Fermat surfaces of degree $N \ge 7, N \ne 8$.
