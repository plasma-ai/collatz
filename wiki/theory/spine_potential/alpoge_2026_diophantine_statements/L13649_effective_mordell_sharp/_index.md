---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13649_effective_mordell_sharp
desc: |
  L13649 (provisional statements-only import of Alpöge
  EffectiveMordellSharp.lean): sharp effective Mordell for smooth plane,
  superelliptic, and arbitrary plane curves, plus all-degree effective Siegel
  (2g + n > 2) with elementary delta^(2^420) and polylog-degree bounds.
  Treated as proved at tier 0 for conditional research; proofs unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (EffectiveMordellSharp.lean), https://alpo.ge/statements_only.tar.gz"
id: L13649
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge EffectiveMordellSharp.lean; proof
  unreleased, treated as proved for conditional research). Let h(x) be the Weil
  absolute logarithmic height on a number field K, h_P(G) and h_U(f) the sums
  of coefficient heights, and fieldTerm(K) = log(|Delta_K|)/[K : Q] + (1 +
  log [K : Q])^(2^55). Then all four theorems hold: (1) (SmoothPlane) for
  N >= 4, [F : Q] = d, smooth homogeneous degree-N G in F[X_0, X_1, X_2], and
  P in F^3 with G(P) = 0 and P_i != 0, h(P_j / P_i) <= (15 * N * d)^(2 * 10^8
  * d) * (1 + h_P(G) + log |Delta_F|) + (15 * N * d)^(4 * 10^15 * d); (2)
  (Superelliptic) for N >= 2 and m with a*(N - 1) >= 3 and m in {a*N, a*N - 1},
  [F : Q] = d, squarefree f in F[X] of degree m, and s^N = f(t) in F,
  h(t) <= (15 * (m + 1) * d)^(2 * 10^8 * d) * (1 + h_U(f) + log |Delta_F|) +
  (15 * (m + 1) * d)^(4 * 10^15 * d); (3) (AllDegrees.Mordell) for any number
  field K, G in K[X_0, X_1] of total degree <= delta defining a geometrically
  irreducible curve of genus >= 2 with h(G_alpha) <= H, and P in K^2 with
  G(P) = 0, h(P_j) <= delta^(2^420) * (H + fieldTerm(K)); and (4)
  (AllDegrees.Siegel) for any number field K, G in K[X_0, X_1] of total degree
  <= delta geometrically irreducible of genus g with n poles at infinity
  (Type'(i(G), g, n)) satisfying 2*g + n > 2, h(G_alpha) <= H, and finite prime
  set S of O_K, every S-integral point P in K^2 with G(P) = 0 satisfies
  h(P_j) <= delta^(2^420) * (H + (1 / [K : Q]) * sum_(v in S) log N(v) +
  fieldTerm(K)).
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13649_effective_mordell_sharp

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13649_effective_mordell_sharp/evidence/_index|evidence/]]: Structural and small-instance checks for L13649 (EffectiveMordellSharp.lean):
SuperellipticCondition genus verification, fieldTerm(Q) = 1, 2g + n > 2
degree floor delta >= 3, and S-unit curve X(X - 1)Y = 1 sanity checks.

***

## Statement and specification

This card imports `EffectiveMordellSharp.Statement` from
`EffectiveMordellSharp.lean` (126 lines) in Levent Alpöge's statements-only
archive `https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See
[[../library/alpoge_2026_diophantine_statements/effective_mordell_sharp|the library result page]]
for the full mathematical statement, declaration headers, and comparison to
`L13648`.

Its headline results `AllDegrees.Mordell` and `AllDegrees.Siegel` give
elementary, polynomial-in-$\delta$ ($\delta^{2^{420}}$),
polylogarithmic-in-degree ($(1 + \log [K:\mathbb{Q}])^{2^{55}}$), and
linear-in-$S$ effective height bounds for all affine curves with $2g + n > 2$
over all number fields $K$.

## Fidelity audit and edge-case notes

- **Audit verdict:** `CLEAN` (no defects or quirks).
- **Edge cases verified:**
  - `Smooth N G` is exact in char $0$ ($N \ge 4$) by Euler's identity.
  - `Squarefree f` excludes $f = 0$ and guarantees $m \ge 3$ distinct roots.
  - $2g + n > 2$ automatically forces $\delta \ge 3$ (any irreducible curve of degree $\le 2$ has $g = 0$ and $n \le 2$).
  - At $K = \mathbb{Q}$, $\operatorname{fieldTerm}(\mathbb{Q}) = (1 + 0)^{2^{55}} = 1 > 0$.
  - Lean 4 `^` is right-associative: `δ ^ 2 ^ 420` $= \delta^{(2^{420})}$, `(1 + log d) ^ 2 ^ 55` $= (1 + \log d)^{(2^{55})}$.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13649_effective_mordell_sharp/evidence/main.py
```

The script verifies `SuperellipticCondition` genus values, `fieldTerm(Q) = 1`,
and the $S$-unit curve $X(X - 1)Y = 1$ ($\delta = 3, g = 0, n = 3$); it does not
prove Effective Mordell or Effective Siegel.

## Current standing

**Provisional statements-only import (tier 0).** In `statements_only.tar.gz`
(SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`),
`EffectiveMordellSharp.lean` declares `theorem statement : Statement := sorry`;
the proofs are unreleased and have not been locally rebuilt or kernel-verified.
This row is treated as proved solely for conditional Collatz research: any
downstream theorem consuming `L13649` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks drafted.
- [ ] If proofs are released, replace the provisional statements-only standing with a kernel-verified import check.
