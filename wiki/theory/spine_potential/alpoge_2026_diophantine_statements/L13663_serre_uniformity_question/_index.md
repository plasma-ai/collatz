---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13663_serre_uniformity_question
desc: |
  L13663 (provisional statements-only import of Alpöge
  SerreUniformityQuestion.lean): explicit Serre uniformity bounds for mod-p
  Galois images of non-CM elliptic curves over number fields (SL_2/GL_2 above
  2^(2^(2^20)) * d^4) and over Q (GL_2 above 2^(2^161)). Treated as proved at
  tier 0 for conditional research; proofs unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (SerreUniformityQuestion.lean), https://alpo.ge/statements_only.tar.gz"
id: L13663
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge SerreUniformityQuestion.lean;
  proof unreleased, treated as proved for conditional research). For a number
  field F (in Type 0) of degree d = [F : Q] and discriminant D_F, and an
  elliptic Weierstrass curve W/F (W.Delta != 0) without complex multiplication
  (End_C(W^sigma) = Z for every embedding sigma : F -> C), let rho_{W,p} be the
  mod-p Galois representation on the p-torsion subgroup of W over Fbar. Then
  all four of the following hold: (1) (LargeImageAbove) for every prime
  p > 2^(2^(2^20)) * d^4, im(rho_{W,p}) contains SL_2(F_p), and if p does not
  divide D_F then im(rho_{W,p}) = GL_2(F_p); (2) (StrongUniformity) for every
  prime p > 2^(2^(2^(360*d^2 + 13))), im(rho_{W,p}) contains all g in GL_2(F_p)
  with det(g) = 1 or p not dividing D_F; (3) (SerreUniformity) for every prime
  p not dividing D_F with p > 2^(2^(252500 * 2^d + 8)) * (2 + floor(log_2
  |D_F|))^120, im(rho_{W,p}) = GL_2(F_p); and (4) (SerreUniformityRatAbove)
  when F = Q, for every prime p > 2^(2^161), im(rho_{W,p}) = GL_2(F_p).
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13663_serre_uniformity_question

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13663_serre_uniformity_question/evidence/_index|evidence/]]: Structural and constant checks for L13663 (SerreUniformityQuestion.lean):
Weierstrass invariant normalization g_2 = c_4/12, g_3 = c_6/216 on concrete
elliptic curves, hierarchy of the four explicit prime bounds, and
SL_2(F_p) / GL_2(F_p) cardinality checks.

***

## Statement and specification

This card imports `SerreUniformityQuestion.Statement` from
`SerreUniformityQuestion.lean` (113 lines) in Levent Alpöge's statements-only
archive `https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See
[[../library/alpoge_2026_diophantine_statements/serre_uniformity_question|the library result page]]
for the full mathematical statement, declaration headers, and comparison to
Serre's 1972 uniformity question.

It establishes explicit mod-$p$ Galois image surjectivity ($\operatorname{SL}_2(\mathbb{F}_p)$
and $\operatorname{GL}_2(\mathbb{F}_p)$) for all non-CM elliptic curves over
number fields $F$ of degree $d$ (with $p > 2^{2^{2^{20}}} d^4$ in general, and
$p > 2^{2^{161}}$ over $\mathbb{Q}$).

## Fidelity audit and edge-case notes

- **Audit verdict:** `CLEAN` (no defects or quirks).
- **Edge cases verified:**
  - Weierstrass normalizations $g_2 = c_4 / 12$ and $g_3 = c_6 / 216$ match Mathlib identically: $g_2^3 - 27 g_3^2 = (c_4^3 - c_6^2)/1728 = \Delta \ne 0$.
  - `arithmeticAction` is a left action matching `g *ᵥ v`.
  - $p \nmid D_F$ is the exact condition ensuring cyclotomic determinant surjectivity $\chi_p(G_F) = \mathbb{F}_p^\times$.
  - Benign redundancy: `LargeImageAbove (2^2^2^20)` strictly implies `StrongUniformity` for every $d \ge 1$ ($360 d^2 + 13 \ge 373 > 20$), while `SerreUniformityRatAbove (2^2^161)` gives the sharpest bound over $\mathbb{Q}$.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13663_serre_uniformity_question/evidence/main.py
```

The script checks the Weierstrass $c_4, c_6 \leftrightarrow g_2, g_3$
discriminant identity on concrete curves, the hierarchy among the four prime
thresholds, and $|\operatorname{SL}_2(\mathbb{F}_p)|, |\operatorname{GL}_2(\mathbb{F}_p)|$;
it does not prove Serre's uniformity question.

## Current standing

**Provisional statements-only import (tier 0).** In `statements_only.tar.gz`
(SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`),
`SerreUniformityQuestion.lean` declares `theorem statement : Statement := sorry`;
the proofs are unreleased and have not been locally rebuilt or kernel-verified.
This row is treated as proved solely for conditional Collatz research: any
downstream theorem consuming `L13663` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks drafted.
- [ ] If proofs are released, replace the provisional statements-only standing with a kernel-verified import check.
