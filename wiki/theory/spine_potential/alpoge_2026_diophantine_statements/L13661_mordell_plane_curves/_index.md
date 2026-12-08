---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13661_mordell_plane_curves
desc: |
  L13661 (provisional statements-only import of Alpöge
  MordellPlaneCurves.lean): effective Mordell max-coordinate height bound
  max(h(x), h(y)) <= (15 delta [K:Q])^(2*10^9 [K:Q])(1 + eta + log |Delta_K|) +
  (15 delta [K:Q])^(4*10^16 [K:Q]) for affine plane curves of genus >= 2.
  Treated as proved at tier 0 for conditional research; proofs unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (MordellPlaneCurves.lean), https://alpo.ge/statements_only.tar.gz"
id: L13661
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge MordellPlaneCurves.lean; proof
  unreleased, treated as proved for conditional research). Let h(x) be the Weil
  absolute logarithmic height on a number field K, and let HasLargeHeight for G
  in Qbar[X_0, X_1] assert that G is irreducible and defines a function field
  Omega = Qbar(x, y) (x transcendental over Qbar, G(x, y) = 0) of
  valuation-theoretic Riemann-Roch genus g >= 2. Then for every delta in N,
  every number field K with embedding i : K -> Qbar, every G in K[X_0, X_1] of
  total degree <= delta such that i(G) satisfies HasLargeHeight, every real eta
  with h(G_alpha) <= eta for all monomials alpha, and all x, y in K with
  G(x, y) = 0, max(h(x), h(y)) <= (15 * delta * [K : Q])^(2 * 10^9 * [K : Q]) *
  (1 + eta + log |Delta_K|) + (15 * delta * [K : Q])^(4 * 10^16 * [K : Q]).
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13661_mordell_plane_curves

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13661_mordell_plane_curves/evidence/_index|evidence/]]: Structural and small-instance checks for L13661 (MordellPlaneCurves.lean):
equivalence of max(h(x), h(y)) <= B with L13648's coordinatewise bound,
Klein quartic X^3 Y + Y^3 + X = 0 sanity check, and degree floor delta >= 4.

***

## Statement and specification

This card imports `MordellPlaneCurves.Statement` from `MordellPlaneCurves.lean`
(72 lines) in Levent Alpöge's statements-only archive
`https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See
[[../library/alpoge_2026_diophantine_statements/mordell_plane_curves|the library result page]]
for the full mathematical statement, declaration headers, and comparison to
`L13648` and `L13649`.

It is logically identical to the first conjunct (`Plane`) of `L13648`, stating
the Effective Mordell height bound in `max(h(x), h(y))` form without the
scheme-theoretic `PlaneGenus` clause.

## Fidelity audit and edge-case notes

- **Audit verdict:** `CLEAN` (no defects or quirks).
- **Edge cases verified:** Identical to `L13648`: irreducibility + $g \ge 2$
  forces $\delta \ge 4$ ($15 \delta [K:\mathbb{Q}] \ge 60$); $\forall \alpha,\, h(G_\alpha) \le \eta$
  forces $\eta \ge 0$; same cosmetic misnomer `HasLargeHeight` (asserting
  geometric irreducibility and geometric genus $\ge 2$).

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13661_mordell_plane_curves/evidence/main.py
```

The script checks the `max`-form equivalence with `L13648`, the Klein quartic
$X^3 Y + Y^3 + X = 0$ ($\delta = 4, g = 3$), and the degree floor; it does not
prove the Effective Mordell Conjecture.

## Current standing

**Provisional statements-only import (tier 0).** In `statements_only.tar.gz`
(SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`),
`MordellPlaneCurves.lean` declares `theorem statement : Statement := sorry`;
the proofs are unreleased and have not been locally rebuilt or kernel-verified.
This row is treated as proved solely for conditional Collatz research: any
downstream theorem consuming `L13661` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks drafted.
- [ ] If proofs are released, replace the provisional statements-only standing with a kernel-verified import check.
