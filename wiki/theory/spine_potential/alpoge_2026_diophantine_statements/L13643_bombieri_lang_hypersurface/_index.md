---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13643_bombieri_lang_hypersurface
desc: |
  L13643 (provisional statements-only import from Alpöge
  BombieriLangHypersurface.lean): effective single-hypersurface Bombieri-Lang
  packing all V(F) with deg(F/Q) <= d and |D_F| <= D into one integer
  hypersurface Psi (ack 17 / ack 19), plus GeneralOver and SizedDataExist.
  Tier 0 conditional premise; proof unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (BombieriLangHypersurface.lean), https://alpo.ge/statements_only.tar.gz"
id: L13643
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge BombieriLangHypersurface.lean; proof unreleased, treated as proved for conditional research).
  Reusing the projective general-type definitions from L13641, all four
  statements hold:
  (1) WithForms (OneHypersurface at G(g) = ack(17, g+5)): under the hypotheses
  of L13641 BombieriLangWith plus n > 0, for all d, D in N there exists one
  homogeneous Psi in Z[X_0, ..., X_M] not in V.ideal, satisfying
      Bounded(2^((G(g)+3)^(g+2)) + 2^(20*(d+1)^2 * (d*G(g+d)*(floor(log_2 D) + 2) + 1))) Psi,
  such that Psi(x) = 0 for every F/k with deg(F/Q) <= d, |D_F| <= D and every
  x in V(F).
  (2) FromEquations.1 (GeneralOver at G(g) = ack(19, g+6)): same dichotomy as
  BombieriLangWith using IsGeneralType instead of BigDivisorial (relative height).
  (3) FromEquations.2 (OneHypersurfaceOver at G(g) = ack(19, g+6)): same single-
  hypersurface conclusion using IsGeneralType (dropping the inner factor d).
  (4) SizedDataExist: every general-type ProjVariety V/k admits sized data for
  all sufficiently large g >= g_0.
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13643_bombieri_lang_hypersurface

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13643_bombieri_lang_hypersurface/evidence/_index|evidence/]]: Structural checks for L13643: exact Nat.log 2 D + 2 > 1 + log D inequality
across D >= 1, boundary behavior at D = 0, and OneHypersurface exponent
structure.

***

## Source specification and fidelity notes

Imported from `BombieriLangHypersurface.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See [[../library/alpoge_2026_diophantine_statements/bombieri_lang_hypersurface|the library result page]] for the full transcription and header-only Lean signatures.

**Stage-1 audit verdict:** `CLEAN` (zero formalization quirks; $d = 0$, $D = 0$, and $n = 0$ edge cases all verified clean).

## Collatz scope

Low direct Collatz leverage compared to `L13674` (`VojtaConjecture`), `L13647` (`EffectiveFaltingsCosets`), and `L13671` (`UniformBombieriLang`): Collatz lives over $\mathbb{Q}$ ($d = D = 1$) and primarily in logarithmic/toric settings.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13643_bombieri_lang_hypersurface/evidence/main.py
```

## Current standing

Proved, tier 0 — provisional statements-only import. The source file `BombieriLangHypersurface.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`) states `theorem statement : Statement := sorry`; its proofs are unreleased and have not been locally rebuilt or kernel-replayed. It is treated as proved for conditional Collatz research, and any downstream theorem consuming `L13643` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit against Mathlib and Lean 4 typecheck completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks assembled.
- [ ] Replace provisional standing if and when proofs are released and independently kernel-checked.

**Next:**

1. Use `L13643` only when a single uniform integer hypersurface over bounded-degree/discriminant fields is specifically needed.
