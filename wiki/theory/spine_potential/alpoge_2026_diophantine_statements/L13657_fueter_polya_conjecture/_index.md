---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13657_fueter_polya_conjecture
desc: |
  L13657 (provisional statements-only import of Alpöge
  FueterPolyaConjecture.lean): the Fueter-Pólya conjecture, impossibility of
  f(Z^2) = N and polynomial bijections Z^2 -> Z or Q^2 -> Q, and injectivity of
  (x, y) |-> x^n + 3 y^n on Q^2 for all odd n > 24 + 2 * termsConst. Treated as
  proved at tier 0 for conditional research; proofs unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (FueterPolyaConjecture.lean), https://alpo.ge/statements_only.tar.gz"
id: L13657
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge FueterPolyaConjecture.lean; proof
  unreleased, treated as proved for conditional research). All five of the
  following hold: (1) (PairingUnique, Fueter-Pólya Conjecture) for every real
  bivariate polynomial f in R[X_0, X_1] and every bijection e : N x N -> N with
  f(x, y) = e(x, y) on N^2, either 2 f = (X_0 + X_1)^2 + 3 X_0 + X_1 or
  2 f = (X_0 + X_1)^2 + X_0 + 3 X_1; (2) (NotOntoNat) for every f in
  Q[X_0, X_1], the image f(Z^2) does not equal N inside Q; (3) (NoIntPairing)
  no f in Q[X_0, X_1] bijects Z^2 onto Z inside Q; (4) (NoRatPairing) no f in
  Q[X_0, X_1] bijects Q^2 onto Q; and (5) (RatInjective) for the explicit
  natural number termsConst = subspaceConstant(2, 1, 0) +
  subspaceConstant(3, 1, 0) defined by the 41-step closed recursion in
  FueterPolyaConjecture.lean, and for every odd natural number
  n > 24 + 2 * termsConst, the map (x, y) |-> x^n + 3 y^n from Q x Q to Q is
  injective.
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13657_fueter_polya_conjecture

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13657_fueter_polya_conjecture/evidence/_index|evidence/]]: Structural and small-instance checks for L13657 (FueterPolyaConjecture.lean):
Cantor pairing polynomial bijectivity on triangles x + y <= 20, early
constant-chain values and subtraction non-underflow, and small-grid
injectivity of x^3 + 3 y^3.

***

## Statement and specification

This card imports `FueterPolyaConjecture.Statement` from
`FueterPolyaConjecture.lean` (284 lines) in Levent Alpöge's statements-only
archive `https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See
[[../library/alpoge_2026_diophantine_statements/fueter_polya_conjecture|the library result page]]
for the full mathematical statement, declaration headers, exact `termsConst`
recursion, and comparison to the classical conjectures.

It combines five statements: `PairingUnique` (Fueter–Pólya conjecture),
`NotOntoNat` ($f(\mathbb{Z}^2) \ne \mathbb{N}$), `NoIntPairing`, `NoRatPairing`,
and `RatInjective (24 + 2 * termsConst)` (Harvey Friedman's polynomial-injection
problem via $x^n + 3y^n$).

## Fidelity audit and edge-case notes

- **Audit verdict:** `MINOR QUIRK` (all five mathematical clauses are sound).
- **Quirks recorded verbatim from audit:**
  1. `RationalStatement` wraps `RatInjective` as
     `∀ A : ℕ, A = c → RatInjective (24 + 2 * A)` instead of simply
     `RatInjective (24 + 2 * c)` (logically identical extraction artifact).
  2. `termsConst` is an unsimplified 220-line cascade of 41 proof-extraction
     helpers (tower height ~8–9), strictly weaker than `L13658`'s `tower(6, 421)`.
  3. `PairingUnique` quantifies over $\mathbb{R}[X_0, X_1]$ while `NotOntoNat`,
     `NoIntPairing`, and `NoRatPairing` quantify over $\mathbb{Q}[X_0, X_1]$
     (mathematically equivalent for functions mapping $\mathbb{Z}^2$ into
     $\mathbb{Q}$, by bivariate interpolation).
- **Edge cases verified:** Both Cantor pairing polynomials are exact; every
  truncated `Nat` subtraction in `kappa1`–`kappa41` (`kappa10`, `kappa18`,
  `kappa19`, `kappa37`, `kappa38`) was checked not to underflow on evaluated
  inputs; odd $n \ge 3$ has no trivial sign-flip or axis collisions for
  $x^n + 3y^n$.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13657_fueter_polya_conjecture/evidence/main.py
```

The script verifies the two Cantor pairing polynomials, small helper values of
the `kappa` chain, and small-grid injectivity of $x^3 + 3y^3$; it does not
prove the Fueter–Pólya conjecture or Friedman's problem.

## Current standing

**Provisional statements-only import (tier 0).** In `statements_only.tar.gz`
(SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`),
`FueterPolyaConjecture.lean` declares `theorem statement : Statement := sorry`;
the proofs are unreleased and have not been locally rebuilt or kernel-verified.
This row is treated as proved solely for conditional Collatz research: any
downstream theorem consuming `L13657` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit completed (`MINOR QUIRK`, mathematically sound).
- [x] Library result page, theory import card, and runnable structural checks drafted.
- [ ] If proofs are released, replace the provisional statements-only standing with a kernel-verified import check.
