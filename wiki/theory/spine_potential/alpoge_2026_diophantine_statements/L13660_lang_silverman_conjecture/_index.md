---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13660_lang_silverman_conjecture
desc: |
  L13660 (provisional statements-only import of Alpöge
  LangSilvermanConjecture.lean): uniform higher-dimensional Lang-Silverman
  canonical height lower bound, unstable Néron height and regulator bounds
  (OverGround), and non-torsion height gap / lattice-point count (HeightGap)
  with B(g, d) = (2 d)^(ack(32, g)). Treated as proved at tier 0 for conditional
  research; proofs unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (LangSilvermanConjecture.lean), https://alpo.ge/statements_only.tar.gz"
id: L13660
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge LangSilvermanConjecture.lean;
  proof unreleased, treated as proved for conditional research). For every
  number field K inside Qbar of degree d = [K : Q], every abelian variety A/K
  of dimension g, every m in N, and every projective embedding c : Embedding A m
  inducing an ample line bundle L with quadratic canonical height
  h_hat(P) = lim_(n -> infty) h(c(n*P))/n^2 and regulator
  reg(P_1, ..., P_r) = det((1/2)*(h_hat(P_i + P_j) - h_hat(P_i) - h_hat(P_j))),
  set B = (2 * d)^(ack(32, g)). Then: (1) (LangSilverman) if g != 0 and
  Generates({P}), then Below(A, B * h_hat(P)) (bounding conductor sum, stable
  and relative Faltings heights, and semistable/proper model heights); (2)
  (OverGround) if g != 0, then Generates({P}) implies Over(A, B * h_hat(P)),
  Generates({P : h_hat(P) <= t}) implies Over(A, B * t), and for Z-linearly
  independent P_1, ..., P_r with Generates(range P), Over(A, (B * r)^r *
  reg(P)) (bounding the unstable ground-field Néron height over O_K); and (3)
  (HeightGap) every non-torsion P in A(K) satisfies h_hat(P) >= 1/B, and for
  all r, T in N and every subgroup Gamma <= A(K) of rank <= r,
  #{P in Gamma : h_hat(P) <= T} <= B * (floor(sqrt(B * T)) + 1)^r.
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13660_lang_silverman_conjecture

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13660_lang_silverman_conjecture/evidence/_index|evidence/]]: Structural checks for L13660 (LangSilvermanConjecture.lean): quadratic
canonical height extraction killing linear terms, rank-2 Néron-Tate regulator
determinant identity, and HeightGap T = 0 / lattice-count sanity checks.

***

## Statement and specification

This card imports `LangSilvermanConjecture.Statement` from
`LangSilvermanConjecture.lean` (381 lines) in Levent Alpöge's statements-only
archive `https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See
[[../library/alpoge_2026_diophantine_statements/lang_silverman_conjecture|the library result page]]
for the full mathematical statement, declaration headers, and comparison to the
classical Lang–Silverman conjecture.

It establishes `LangSilverman`, `OverGround` (ground-field unstable Néron
height and regulator bounds), and `HeightGap` (uniform non-torsion height gap
$1/B$ and rank-$r$ lattice-point count $B(\lfloor\sqrt{BT}\rfloor + 1)^r$) with
$B = (2[K:\mathbb{Q}])^{\operatorname{ack}(32, g)}$, uniform over all ample
projective embeddings.

## Fidelity audit and edge-case notes

- **Audit verdict:** `CLEAN` (no defects or quirks).
- **Edge cases verified:**
  - $m = 0$ is impossible since the open cover of nonempty $A$ cannot be empty.
  - `Embedding.height` takes the exact supremum $h_K(\phi(P)) \ge 0$ across charts.
  - `Generates ∅` and `Generates {P | c.canon P ≤ 0}` are false whenever $g \ne 0$, preventing $r = 0$ or $t \le 0$ contradictions with $1 \le H$.
  - `HeightGap` at $T = 0$ gives $B \cdot 1^r = B$, recovering a uniform torsion bound.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13660_lang_silverman_conjecture/evidence/main.py
```

The script verifies quadratic canonical-height extraction, positive-definiteness
of a rank-2 regulator matrix, and `HeightGap` boundary cases ($T = 0$ and
Euclidean lattice ball counts); it does not prove the Lang–Silverman
Conjecture.

## Current standing

**Provisional statements-only import (tier 0).** In `statements_only.tar.gz`
(SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`),
`LangSilvermanConjecture.lean` declares `theorem statement : Statement := sorry`;
the proofs are unreleased and have not been locally rebuilt or kernel-verified.
This row is treated as proved solely for conditional Collatz research: any
downstream theorem consuming `L13660` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks drafted.
- [ ] If proofs are released, replace the provisional statements-only standing with a kernel-verified import check.
