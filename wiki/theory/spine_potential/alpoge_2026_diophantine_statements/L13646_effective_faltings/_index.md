---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13646_effective_faltings
desc: |
  L13646 (provisional statements-only import from Alpöge EffectiveFaltings.lean):
  effective Faltings / Mordell-Lang height bound off infinite cosets on abelian
  varieties with Turing-computable constant a(b) <= ack(17, b + 5). Tier 0
  conditional premise; proof unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (EffectiveFaltings.lean), https://alpo.ge/statements_only.tar.gz"
id: L13646
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge EffectiveFaltings.lean; proof unreleased, treated as proved for conditional research).
  (1) There exists a Turing-computable function a : N -> N with
  a(b) <= ack(17, b + 5) for all b in N such that for every g in N, number
  field F in Q_bar, abelian variety A/F with projective chart c : A.Charts(r+1),
  closed subset X in A cut out by homogeneous polynomials sigma_0, ...,
  sigma_{m-1} over F, and complete difference law (law_{j,l}) on X with
  m + n + r <= g and all total degrees <= g: for every P in X(Q_bar) with
  F-rational projective coordinates z in F^(r+1), either there exists an
  infinite subgroup H <= A(Q_bar) with P * H subseteq X(Q_bar), or
      log H_F(z) <= a(g) * (sum_i coeffHeight(sigma_i) + sum_{j,l} coeffHeight(law_{j,l}))
                    + a(g + deg(F/Q)) * (1 + log |D_F|).
  (2) AdditionLawsExist: every closed subset X in A admits homogeneous defining
  equations sigma and a complete difference law on X.
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13646_effective_faltings

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13646_effective_faltings/evidence/_index|evidence/]]: Structural checks for L13646: exact coeffHeight calculation on projective
Weierstrass equations, Bosma-Lenstra complete addition-law parameter count
on elliptic curves in P^2, and r = 0 product-formula height edge case.

***

## Source specification and fidelity notes

Imported from `EffectiveFaltings.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See [[../library/alpoge_2026_diophantine_statements/effective_faltings|the library result page]] for the full transcription and header-only Lean signatures.

**Stage-1 audit verdict:** `CLEAN` (zero formalization quirks; `Infinite H` with $P \cdot H \subseteq X$ verified equivalent to a positive-dimensional translated abelian subvariety; edge cases $X = \emptyset$, $\dim A = 0$, $r = 0$, $m = 0$ hold cleanly).

## Collatz scope

Low direct leverage: applies only to compact abelian varieties and is completely subsumed by `L13647` (`EffectiveFaltingsCosets`), which extends the framework to semi-abelian varieties including $\mathbb{G}_m^d$.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13646_effective_faltings/evidence/main.py
```

## Current standing

Proved, tier 0 — provisional statements-only import. The source file `EffectiveFaltings.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`) states `theorem statement : Statement := sorry`; its proofs are unreleased and have not been locally rebuilt or kernel-replayed. It is treated as proved for conditional Collatz research, and any downstream theorem consuming `L13646` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit against Mathlib and Lean 4 typecheck completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks assembled.
- [ ] Replace provisional standing if and when proofs are released and independently kernel-checked.

**Next:**

1. Prefer `L13647` (`EffectiveFaltingsCosets`) for semi-abelian/toric applications and coset-degree bounds.
