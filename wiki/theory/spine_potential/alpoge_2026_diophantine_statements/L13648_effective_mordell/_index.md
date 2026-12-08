---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13648_effective_mordell
desc: |
  L13648 (provisional statements-only import of Alpöge EffectiveMordell.lean):
  effective Mordell coordinate height bound for affine plane curves of genus
  >= 2 over number fields, together with equivalence of valuation-theoretic and
  scheme-theoretic genus. Treated as proved at tier 0 for conditional research;
  proofs unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (EffectiveMordell.lean), https://alpo.ge/statements_only.tar.gz"
id: L13648
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge EffectiveMordell.lean; proof
  unreleased, treated as proved for conditional research). Let h(x) denote the
  Weil absolute logarithmic height on a number field K, and let HasLargeHeight
  for G in Qbar[X_0, X_1] assert that G is irreducible and defines a function
  field Omega = Qbar(x, y) (x transcendental over Qbar, G(x, y) = 0) of
  valuation-theoretic Riemann-Roch genus g >= 2. Then: (1) (Plane, Effective
  Mordell) for all d, delta in N, every number field K of degree d = [K : Q]
  with embedding i : K -> Qbar, every G in K[X_0, X_1] with total degree
  <= delta such that i(G) satisfies HasLargeHeight, and every real H with
  h(G_alpha) <= H for every monomial alpha, every P = (x, y) in K^2 with
  G(P) = 0 satisfies h(P_j) <= (15 * delta * d)^(2 * 10^9 * d) * (1 + H +
  log |Delta_K|) + (15 * delta * d)^(4 * 10^16 * d) for j in {0, 1}; and (2)
  (PlaneGenus) HasLargeHeight(G) holds iff G is irreducible in Qbar[X_0, X_1]
  and there exist a smooth proper geometrically integral curve C/Qbar of
  differential genus g(C) = dim H^0(C, Omega^1) >= 2 and x, y in Qbar(C) with
  x transcendental over Qbar, Qbar(x, y) = Qbar(C), and G(x, y) = 0.
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13648_effective_mordell

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13648_effective_mordell/evidence/_index|evidence/]]: Structural and small-instance checks for L13648 (EffectiveMordell.lean):
smooth plane curve genus-degree floor delta >= 4, Fermat quartic X^4 + Y^4 = 1
height check, and base 15 * delta * d >= 60 scaling check.

***

## Statement and specification

This card imports `EffectiveMordell.Statement` from `EffectiveMordell.lean`
(123 lines) in Levent Alpöge's statements-only archive
`https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See
[[../library/alpoge_2026_diophantine_statements/effective_mordell|the library result page]]
for the full mathematical statement, declaration headers, and comparison to
`L13649` and `L13661`.

It combines `Arithmetic.CurveHeights.Plane` (effective height bound for affine
$K$-points on geometrically irreducible plane curves of genus $\ge 2$) and
`Arithmetic.SmoothCurve.PlaneGenus` (equivalence between valuation-theoretic
Riemann–Roch genus and scheme-theoretic differential genus).

## Fidelity audit and edge-case notes

- **Audit verdict:** `CLEAN` (no defects or quirks).
- **Edge cases verified:**
  - Irreducibility and $g \ge 2$ force $\delta \ge 4$, so $15 \delta d \ge 60 > 1$.
  - `Transcendental AlgebraicNumbers x` excludes no genus $\ge 2$ plane curve.
  - Singular affine points are covered harmlessly.
  - $\forall \alpha,\, h(G_\alpha) \le H$ forces $H \ge 0$ (since $h(0) = 0$).
  - Cosmetic notes (not defects): `HasLargeHeight` is a misnomer (it asserts geometric irreducibility and geometric genus $\ge 2$), and `JointStatement` sits outside `Statement` though immediately implied by it.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13648_effective_mordell/evidence/main.py
```

The script checks the plane-curve genus-degree floor ($\delta \ge 4$), the
Fermat quartic $X^4 + Y^4 = 1$ ($g = 3$), and the explicit bound structure; it
does not prove the Effective Mordell Conjecture.

## Current standing

**Provisional statements-only import (tier 0).** In `statements_only.tar.gz`
(SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`),
`EffectiveMordell.lean` declares `theorem statement : Statement := sorry`; the
proofs are unreleased and have not been locally rebuilt or kernel-verified.
This row is treated as proved solely for conditional Collatz research: any
downstream theorem consuming `L13648` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks drafted.
- [ ] If proofs are released, replace the provisional statements-only standing with a kernel-verified import check.
