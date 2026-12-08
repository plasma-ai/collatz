---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13659_height_conjecture
desc: |
  L13659 (provisional statements-only import of Alpöge HeightConjecture.lean):
  Faltings Height Conjecture for g-dimensional abelian varieties with sharp
  leading slope g/2 + 1/(n+1) and additive constant ack(28, g + n + d + 5),
  plus Néron/semiabelian stability and SlopeSharp. Treated as proved at tier 0
  for conditional research; proofs unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (HeightConjecture.lean), https://alpo.ge/statements_only.tar.gz"
id: L13659
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge HeightConjecture.lean; proof
  unreleased, treated as proved for conditional research). Let h_F(A) denote
  the stable Faltings height (Faltings (i/2)^g archimedean normalization) of a
  g-dimensional abelian variety A over a number field K inside Qbar of degree
  d = [K : Q], and set C(g, n, d) = ack(28, g + n + d + 5). Then all five
  conjuncts hold: (1) (StableHeightWith) for all n in N, every A/K of dimension
  g with good reduction outside a finite prime set S of O_K, and every regular
  TopFormModel m of A, stableHeight(m) is the exact greatest lower bound of
  bounds(m) and satisfies h_F(A) <= (g/2 + 1/(n+1)) * (sum_(w in S) log N(w) +
  log |Delta_K|) / d + C(g, n, d); (2) (StableNeronHeightWith) the same upper
  bound holds for DegreeBelow on every Néron or proper smooth model over all
  finite extensions L'/L_1 above some finite extension L_1/K; (3)
  (DegreeIsStable) whenever a base change A'/L admits a semiabelian smooth
  model G/O_L, every Néron model or G itself achieves DegreeBelow at H iff
  h_F(A) <= H; (4) (SlopeSharp) for every K, g > 0, real a < g/2, and C in R,
  there exist A/K of dimension g, finite bad-reduction set S, and regular m
  with a * (sum_(w in S) log N(w) + log |Delta_K|) / d + C < h_F(A); and (5)
  (AllVarietiesOccurInFamilies) every A/K has good reduction outside some
  finite S and admits a regular TopFormModel unique up to K-scalar multiples.
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13659_height_conjecture

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13659_height_conjecture/evidence/_index|evidence/]]: Structural checks for L13659 (HeightConjecture.lean): exact scaling
invariance of DegreeBelow under omega |-> lambda omega, slope g/2 = g * (6/12)
Szpiro compatibility, and Faltings vs Deligne normalization offset.

***

## Statement and specification

This card imports `HeightConjecture.Statement` from `HeightConjecture.lean`
(312 lines) in Levent Alpöge's statements-only archive
`https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See
[[../library/alpoge_2026_diophantine_statements/height_conjecture|the library result page]]
for the full mathematical statement, all five conjuncts, declaration headers,
and comparison to the classical Faltings Height Conjecture.

It states $h_F(A) \le (\frac{g}{2} + \frac{1}{n+1})\frac{\sum_{w \in S} \log N(w) + \log |\Delta_K|}{[K:\mathbb{Q}]} + \operatorname{ack}(28, g + n + d + 5)$,
stability over Néron and semiabelian models, sharpness of the slope $g/2$
(`SlopeSharp`), and existence/uniqueness of regular top forms.

## Fidelity audit and edge-case notes

- **Audit verdict:** `CLEAN` (no defects or quirks).
- **Edge cases verified:**
  - `IsGLB (bounds m) (stableHeight m)` prevents `sInf ∅ = 0` junk values.
  - `m.Regular` guarantees $0 < \|\omega\|_{L^2, s}^2 < \infty$, avoiding $\log 0$ or $\top$ degeneracies.
  - Scaling $\omega \mapsto \lambda \omega$ cancels identically between $I \mapsto \lambda^{-1} I$ and $\|\omega\|_{L^2, s}^2 \mapsto |s(\lambda)|^2 \|\omega\|_{L^2, s}^2$.
  - `IsSemiabelian` uses a scheme-theoretic `IsPullback` kernel against a smooth torus $T$.
  - $g = 0$ works cleanly (`Measure.pi` on `Fin 0 → ℂ` has mass $1$).

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13659_height_conjecture/evidence/main.py
```

The script checks scaling invariance of the Faltings-height formula via the
product formula, the slope $g/2$ compatibility with Szpiro ($g = 1$), and
archimedean normalization shift; it does not prove the Faltings Height
Conjecture.

## Current standing

**Provisional statements-only import (tier 0).** In `statements_only.tar.gz`
(SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`),
`HeightConjecture.lean` declares `theorem statement : Statement := sorry`; the
proofs are unreleased and have not been locally rebuilt or kernel-verified.
This row is treated as proved solely for conditional Collatz research: any
downstream theorem consuming `L13659` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks drafted.
- [ ] If proofs are released, replace the provisional statements-only standing with a kernel-verified import check.
