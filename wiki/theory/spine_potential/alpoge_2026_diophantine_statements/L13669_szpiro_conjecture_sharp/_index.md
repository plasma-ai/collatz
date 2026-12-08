---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13669_szpiro_conjecture_sharp
desc: |
  L13669 (provisional statements-only import from Alpöge
  SzpiroConjectureSharp.lean): double-exponential number-field Szpiro,
  j-height, and generalized Szpiro bounds, plus rational modified Szpiro,
  Faltings height, and Tamagawa product bounds. Tier 0 conditional premise;
  proof unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (SzpiroConjectureSharp.lean), https://alpo.ge/statements_only.tar.gz"
id: L13669
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge SzpiroConjectureSharp.lean; proof unreleased, treated as proved for conditional research).
  With logMinDisc(W), logTameCond(W), N_W, and sizeRoot as in L13668, let
  j(W) = W.c_4^3 / W.Delta,
  h_Szp(W) = logMinDisc(W) + (1/deg(F/Q)) sum_{sigma: F -> C} log max(1, |sigma(j(W))|),
  h_F(W) = -(1/2) log(2 * int_C |4 x^3 + b_2 x^2 + 2 b_4 x + b_6|^(-1) dmu(x)),
  and tamagawaProduct(W) = prod_p c_p(W) where c_p(W) = index of E_0(Q_p) in E(Q_p).
  Define C*(d, m) = 7 * 2^(2^(((d+3)!)^160 * (36m + 42)^2)) + 72. Then:
  (1) OverField: for all d, m in N, every number field F of degree d, and every
  elliptic curve W / F (W.Delta != 0), each of logMinDisc(W), h(j(W)), and
  h_Szp(W) is at most (6 + 1/(m+1)) * (logTameCond(W) + log(|D_F|)/d) + C*(d, m).
  (2) OverRationals: for every n in N and every globally minimal W / Z with
  W.Delta != 0, with B = sizeRoot(1/(n+6), tower(3, 12n + 150), N_W):
      max(|W.c_4|^3, W.c_6^2, 1728 * |W.Delta|) <= B^12,
      h_F(W) <= log B, and
      for every integer k >= 1, prod_p c_p(W) <= (2k)^(2^k) * B^(12/k).
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13669_szpiro_conjecture_sharp

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13669_szpiro_conjecture_sharp/evidence/_index|evidence/]]: Structural checks for L13669: exact h_Szp(W) = max(log|Delta|, log|c_4|^3)
identity over Q confirming the Stage-1 redundancy quirk, Tamagawa bound
scaling (2k)^(2^k) * Delta^(1/k), and sharp constant exponent checks.

***

## Source specification and fidelity notes

Imported from `SzpiroConjectureSharp.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See [[../library/alpoge_2026_diophantine_statements/szpiro_conjecture_sharp|the library result page]] for the full transcription and header-only Lean signatures.

**Stage-1 audit verdict (`MINOR QUIRK`):**

- **Harmless redundancy:** Since $h(j(W)) \le h_{\mathrm{Szp}}(W)$ and $\operatorname{logMinDisc}(W) \le h_{\mathrm{Szp}}(W)$ for every elliptic curve $W/F$, `GeneralisedSzpiroFieldSharpWith C*` strictly implies both `SzpiroFieldSharpWith C*` and `JInvariantHeightFieldSharpWith C*`.
- **Stylistic wrapper:** `OverField` writes `∀ C, C = (fun d m => ...) → ...` instead of direct application.
- **Deep checks verified clean:** `curveArea` convergence and exact Faltings 1983 normalization, `nonsingularPoints` ultrametric checks and finite Tamagawa index, real division in `12 / k`.

## Collatz scope

Over $\mathbb{Q}$, carries the same Frey-curve equivalence to `L13637` (with the same `tower 3` obstacle), while providing kernel-exact interfaces to Faltings height, Tamagawa products, and sharp double-exponential number-field Szpiro for any geometric Collatz reduction passing through elliptic curves.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13669_szpiro_conjecture_sharp/evidence/main.py
```

## Current standing

Proved, tier 0 — provisional statements-only import. The source file `SzpiroConjectureSharp.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`) states `theorem statement : Statement := sorry`; its proofs are unreleased and have not been locally rebuilt or kernel-replayed. It is treated as proved for conditional Collatz research, and any downstream theorem consuming `L13669` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit against Mathlib and Lean 4 typecheck completed (`MINOR QUIRK`).
- [x] Library result page, theory import card, and runnable structural checks assembled.
- [ ] Replace provisional standing if and when proofs are released and independently kernel-checked.

**Next:**

1. Use `L13669` over `L13668` whenever Faltings height, Tamagawa product, or double-exponential number-field Szpiro bounds are needed.
