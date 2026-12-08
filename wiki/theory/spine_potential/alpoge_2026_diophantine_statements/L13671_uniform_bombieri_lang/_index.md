---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13671_uniform_bombieri_lang
desc: |
  L13671 (provisional statements-only import from Alpöge
  UniformBombieriLang.lean): coefficient-independent uniform Bombieri-Lang,
  Campana-special decomposition, and uniform point-count bounds B = ack(23, sigma+1)
  over arbitrary extensions K / Q(t) of degree <= sigma. Tier 0 conditional
  premise; proof unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (UniformBombieriLang.lean), https://alpo.ge/statements_only.tar.gz"
id: L13671
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge UniformBombieriLang.lean; proof unreleased, treated as proved for conditional research).
  For every algebraically closed field k of characteristic 0, every sigma, N in N
  with N <= sigma, every algebraically independent subset t subseteq k over Q
  (of arbitrary cardinality), every intermediate field K between Q(t) and k with
  Cardinal-valued rank_{Q(t)}(K) <= sigma, and every affine algebraic set
  X subseteq k^N cut out by polynomials of total degree <= sigma, set
  B = ack(23, sigma + 1). Then:
  (1) Uniform: if X admits a dominant rational map to a positive-dimensional
  variety of general type, there exists P in k[X_1, ..., X_N] of total degree
  <= B not vanishing identically on X that vanishes on all of X(K).
  (2) Lang: there exists a collection Z_cal of at most B nonempty irreducible
  Zariski-closed subsets Z subseteq X, each cut out in degree <= B and admitting
  no dominant rational map to a positive-dimensional variety of general type,
  such that X(K) subseteq union_{Z in Z_cal} Z.
  (3) Count: if every irreducible subvariety of X has function field of general
  type (including 0-dimensional points), then #X(K) <= B.
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13671_uniform_bombieri_lang

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13671_uniform_bombieri_lang/evidence/_index|evidence/]]: Structural checks for L13671: Kummer-lift Fermat curve genus and residue-class
counts for 2-variable {2, 3}-unit equations a x + b y = 1 (d = 4 -> genus 3,
d^4 = 256 twists) and affine-puncture non-general-type sanity check.

***

## Source specification and fidelity notes

Imported from `UniformBombieriLang.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See [[../library/alpoge_2026_diophantine_statements/uniform_bombieri_lang|the library result page]] for the full transcription and header-only Lean signatures.

**Stage-1 audit verdict:** `CLEAN` (zero formalization quirks; `Module.rank` prevents infinite-dimensional `finrank = 0` leakage; `Regular` over all DVRs verified equivalent to smooth projective regularity; `GeneralType k k` at $n = 0$ makes `Count` non-vacuous).

## Collatz scope

- **Unique strength:** Completely coefficient-independent uniform point counts and Campana-special coverings depending only on ambient dimension and degree $\sigma$. Via a Kummer-covering lift ($2^{e_i} 3^{f_i} = 2^{r_i} 3^{t_i} u_i^d$, $d \ge 4$), fixed-term $\{2, 3\}$-unit equations with arbitrarily varying coefficients lift to projective Fermat-type curves/varieties of fixed degree $\sigma$, giving $O_\sigma(1)$ counts (e.g., for fixed-pattern subproblems of `L13503`, `L13585`, `L13565`).
- **Obstacles:** `ack(23, sigma + 1)` is huge; projective-only restriction requires Kummer lifts; fixed dimension $\sigma$ blocks growing-length targets.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13671_uniform_bombieri_lang/evidence/main.py
```

## Current standing

Proved, tier 0 — provisional statements-only import. The source file `UniformBombieriLang.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`) states `theorem statement : Statement := sorry`; its proofs are unreleased and have not been locally rebuilt or kernel-replayed. It is treated as proved for conditional Collatz research, and any downstream theorem consuming `L13671` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit against Mathlib and Lean 4 typecheck completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks assembled.
- [ ] Replace provisional standing if and when proofs are released and independently kernel-checked.

**Next:**

1. Use `L13671` via Kummer lifts when a fixed-dimension Collatz family needs completely coefficient-independent point counts.
