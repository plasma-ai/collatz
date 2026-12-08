---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13668_szpiro_conjecture
desc: |
  L13668 (provisional statements-only import from Alpöge SzpiroConjecture.lean):
  effective Szpiro conjecture over number fields (tame conductor, computable
  tower constant) and over Q (exact Tate/Ogg conductor, modified Frey-Szpiro
  bound). Tier 0 conditional premise; proof unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (SzpiroConjecture.lean), https://alpo.ge/statements_only.tar.gz"
id: L13668
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge SzpiroConjecture.lean; proof unreleased, treated as proved for conditional research).
  For an elliptic curve W over a number field F of degree d = deg(F/Q), let
  logMinDisc(W) = (1/d) sum_v delta_v(W) log N(p_v) and
  logTameCond(W) = (1/d) sum_v f_v^tame(W) log N(p_v) be the normalized
  logarithmic minimal discriminant and tame conductor. Over Q, let N_W be the
  exact conductor defined via Tate's algorithm and Ogg's formula. Define
  C_Szp(d, m) = 7 * tower(100*(d+1), d + 36m + 40) + 72 and
  sizeRoot(eps, K, N) = 6 * (K * (36*N)^(1+eps))^(1 / (2*(1 - 5*eps))). Then:
  (1) OverField: for all d, m in N, every number field F of degree d, and every
  elliptic curve W / F (W.Delta != 0),
      logMinDisc(W) <= (6 + 1/(m+1)) * (logTameCond(W) + log(|D_F|)/d) + C_Szp(d, m).
  (2) ConstantComputable: (d, m) -> C_Szp(d, m) is Turing-computable.
  (3) OverRationals: for every n in N and every globally minimal W / Z with
  W.Delta != 0, setting eps = 1/(n+6), K = tower(3, 12n + 150), N = N_W, and
  B = sizeRoot(eps, K, N),
      max(|W.c_4|^3, W.c_6^2, 1728 * |W.Delta|) <= B^12.
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13668_szpiro_conjecture

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13668_szpiro_conjecture/evidence/_index|evidence/]]: Structural checks for L13668: exact sizeRoot exponent identity
6*(1+eps)/(1-5*eps) = 6 + 36/(n+1), Kodaira component counts, and exact
Weierstrass invariants (c_4, c_6, Delta, conductor) for curves 11a1 and 37a1.

***

## Source specification and fidelity notes

Imported from `SzpiroConjecture.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See [[../library/alpoge_2026_diophantine_statements/szpiro_conjecture|the library result page]] for the full transcription and header-only Lean signatures.

**Stage-1 audit verdict:** `CLEAN` (zero formalization quirks; all 9 Tate's algorithm cases audited at $p = 2, 3, \ge 5$, confirming `oggValues E` is the singleton $\{f_p(E)\}$; $1 - 5\varepsilon = \frac{n+1}{n+6} > 0$ verified).

## Collatz scope

Over $\mathbb{Q}$, Szpiro's conjecture is equivalent to $abc$ via Frey curves, which is already exposed directly in `L13637` (`AbcInequalityRationals`), and `L13669` (`SzpiroConjectureSharp`) strictly dominates both `OverField` and `OverRationals` (omitting only `ConstantComputable`).

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13668_szpiro_conjecture/evidence/main.py
```

## Current standing

Proved, tier 0 — provisional statements-only import. The source file `SzpiroConjecture.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`) states `theorem statement : Statement := sorry`; its proofs are unreleased and have not been locally rebuilt or kernel-replayed. It is treated as proved for conditional Collatz research, and any downstream theorem consuming `L13668` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit against Mathlib and Lean 4 typecheck completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks assembled.
- [ ] Replace provisional standing if and when proofs are released and independently kernel-checked.

**Next:**

1. Prefer `L13669` for sharper number-field constants and Faltings/Tamagawa bounds, or `L13637` for direct rational $abc$.
