---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13647_effective_faltings_cosets
desc: |
  L13647 (provisional statements-only import from Alpöge
  EffectiveFaltingsCosets.lean): effective semi-abelian Vojta/Faltings height
  bounds off cosets (ack 16), explicit coset decomposition (ack 18), and
  single-exponential coset-defining degrees (g+2)^(2(g+2)^2). Tier 0
  conditional premise; proof unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (EffectiveFaltingsCosets.lean), https://alpo.ge/statements_only.tar.gz"
id: L13647
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge EffectiveFaltingsCosets.lean; proof unreleased, treated as proved for conditional research).
  For semi-abelian varieties presented via closed spanning logarithmic 1-forms
  omega : LogForms rho with translation-invariant group law G (capturing both
  abelian varieties and tori G_m^d while excluding G_a) and explicit constant
  vojtaConst = jump^7(baseBound ...), the conjunction
  ExplicitWith vojtaConst and AckermannBounds and CutOutInWeight holds:
  (1) For all j in N, jump^j(vojtaConst) is computable and <= ack(12+j, b+5);
  AdditionLawsExist and OffCosetsWith hold at jump^5(vojtaConst) (<= ack 17).
  (2) CosetsUniform at A = jump^4(vojtaConst) (<= ack 16): for every P in V(sigma)
  with F-coordinates z of complexity <= g, either there is an infinite subgroup
  H <= G(F_bar) with P + H subseteq V(sigma), or
      log H_F(z) <= A(g)*(omega.boundaryCount(z) + sum coeffHeight(rho, sigma, omega.c))
                    + A(g + deg(F/Q))*(1 + log |D_F|).
  (3) CosetListWith at A = jump^6(vojtaConst) (<= ack 18): every P in V(sigma)
  lies in a coset Q + H subseteq V(sigma) of a connected algebraic subgroup H
  of size A(g), with Q defined over F'/F of degree <= A(g) and
      log H_{F'}(y) <= A(g)*omega.boundaryCount(z) + A(g + deg(F/Q))*(1 + log |D_F|).
  (4) CutOutInWeight (OffCutCosetsWith at ack 17): when P * H subseteq X is an
  infinite coset on an abelian variety, both H and P * H are cut out over Q_bar
  by homogeneous polynomials of degree at most (g + 2)^(2 * (g + 2)^2).
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13647_effective_faltings_cosets

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13647_effective_faltings_cosets/evidence/_index|evidence/]]: Structural checks for L13647: exact G_m embedding X_1 X_2 = X_0^2 boundary
count on {2, 3}-units, single-exponential coset-defining degree bound
(g + 2)^(2(g + 2)^2), and Ackermann-level mapping 12 + j for j = 4, 5, 6.

***

## Source specification and fidelity notes

Imported from `EffectiveFaltingsCosets.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See [[../library/alpoge_2026_diophantine_statements/effective_faltings_cosets|the library result page]] for the full transcription and header-only Lean signatures.

**Stage-1 audit verdict:** `CLEAN` (zero formalization quirks; $\mathbb{G}_a$ excluded by simple-pole gluing; `boundaryCount` finite on interior points; Ackermann levels `12 + j` verified).

## Collatz scope

- **#2 Shard-2 lever:** Embedding $\mathbb{G}_m^d$ via $X_1 X_2 = X_0^2$ makes `CosetsUniform` and `CosetListWith` directly applicable to arbitrary (linear or nonlinear) subvarieties $X \subset \mathbb{G}_m^d$, effectivizing `L580` and fixed-$r$ `L13499` while automatically separating genuine solutions from vanishing subsums (`Infinite H` = nontrivial multiplicative cosets).
- **Obstacles:** `ack 16`–`ack 18` bounds in $g \ge d$ block growing-dimension targets; for fixed dimension without coset decomposition, `L13674` (`VojtaConjecture`) and `L13653` (`EffectiveSubspace`) give far tighter constants.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13647_effective_faltings_cosets/evidence/main.py
```

## Current standing

Proved, tier 0 — provisional statements-only import. The source file `EffectiveFaltingsCosets.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`) states `theorem statement : Statement := sorry`; its proofs are unreleased and have not been locally rebuilt or kernel-replayed. It is treated as proved for conditional Collatz research, and any downstream theorem consuming `L13647` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit against Mathlib and Lean 4 typecheck completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks assembled.
- [ ] Replace provisional standing if and when proofs are released and independently kernel-checked.

**Next:**

1. Use `CosetsUniform` / `CosetListWith` when a conditional fixed-dimension toric/semi-abelian reduction requires explicit coset exceptional structure.
