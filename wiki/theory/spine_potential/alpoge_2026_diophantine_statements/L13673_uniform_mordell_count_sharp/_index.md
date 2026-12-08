---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13673_uniform_mordell_count_sharp
desc: |
  L13673 (provisional statements-only import of Alpöge
  UniformMordellCountSharp.lean): sharp uniform Mordell count |C(F)| <=
  ack(11, g + [F:Q] + 5) and effective Caporaso-Harris-Mazur strong uniformity
  (threshold ack(18, g + 5)) for smooth curves of genus g >= 2. Treated as
  proved at tier 0 for conditional research; proofs unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (UniformMordellCountSharp.lean), https://alpo.ge/statements_only.tar.gz"
id: L13673
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge UniformMordellCountSharp.lean;
  proof unreleased, treated as proved for conditional research). For every
  number field F and every smooth proper geometrically integral curve C/F of
  genus g = g(C) >= 2: (1) (Count, Sharp Uniform Mordell) the extended
  cardinality of F-rational points satisfies |C(F)| <= ack(11, g + [F : Q] + 5)
  in N_infty; and (2) (Model, Effective Strong Uniformity / Caporaso-Harris-
  Mazur) if |C(F)| > ack(18, g + 5) in N_infty, then there exist P in F[X][Y]
  and t, y in F(C) with t transcendental over F, F(t, y) = F(C), P(t, y) = 0,
  0 < deg_Y(P) = [F(C) : F(t)], bidegree deg_Y(P) <= ack(18, g + 5) and
  deg_X(P_i) <= ack(18, g + 5) for all i, and sum-of-coefficient-heights
  height(P) <= ack(18, g + [F : Q] + 5) * (1 + log |Delta_F|).
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13673_uniform_mordell_count_sharp

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13673_uniform_mordell_count_sharp/evidence/_index|evidence/]]: Structural checks for L13673 (UniformMordellCountSharp.lean): regime-vacuity
transition of Model vs Count on a lower-level Ackermann proxy, IsModel
bidegree/height check on Y^2 - (X^5 - X), and dominance over L13672.

***

## Statement and specification

This card imports `UniformMordellCountSharp.Statement` from
`UniformMordellCountSharp.lean` (118 lines) in Levent Alpöge's statements-only
archive `https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See
[[../library/alpoge_2026_diophantine_statements/uniform_mordell_count_sharp|the library result page]]
for the full mathematical statement, declaration headers, and comparison to
`L13672` and Caporaso–Harris–Mazur (1997).

It combines `Count` ($|C(F)| \le \operatorname{ack}(11, g + [F:\mathbb{Q}] + 5)$)
and `Model` (field-independent threshold $\operatorname{ack}(18, g + 5)$ for
bounded-bidegree, bounded-height bivariate plane models).

## Fidelity audit and edge-case notes

- **Audit verdict:** `MINOR QUIRK` (mathematically sound).
- **Quirk recorded verbatim from audit (Regime vacuity of `Model` for small
  field degrees):** Because `Count` already bounds
  $|C(F)| \le \operatorname{ack}(11, g + d + 5)$ while `Model` triggers only
  when $|C(F)| > \operatorname{ack}(18, g + 5)$, the hypothesis of `Model` is
  **vacuously impossible** whenever
  $\operatorname{ack}(11, g + d + 5) \le \operatorname{ack}(18, g + 5)$ — in
  particular over $F = \mathbb{Q}$ ($d = 1$) and for all small/moderate degrees
  $d$. `Model` is nevertheless **genuinely non-vacuous** in the large-degree
  regime $d = [F:\mathbb{Q}] \gg \operatorname{ack}(18, g + 5)$ (adjoin
  $\operatorname{ack}(18, g + 5) + 1$ algebraic points of a fixed genus-$g$
  curve $C/\mathbb{Q}$ to obtain $F$ with $|C(F)| > \operatorname{ack}(18, g + 5)$).
- **Edge cases verified:** `IsModel` cleanly determines $F(C)$ up to
  $F$-isomorphism via $\deg_Y(G) = [F(C) : F(t)]$; `ENat.card` prevents
  infinity-to-$0$ collapse.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13673_uniform_mordell_count_sharp/evidence/main.py
```

The script checks the small-$d$ vs large-$d$ regime transition of `Model` vs
`Count` on a lower-level Ackermann proxy, checks `IsModel` on a concrete
genus-$2$ curve, and confirms `Count` strictly dominates `L13672`; it does not
prove Uniform Mordell.

## Current standing

**Provisional statements-only import (tier 0).** In `statements_only.tar.gz`
(SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`),
`UniformMordellCountSharp.lean` declares `theorem statement : Statement := sorry`;
the proofs are unreleased and have not been locally rebuilt or kernel-verified.
This row is treated as proved solely for conditional Collatz research: any
downstream theorem consuming `L13673` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit completed (`MINOR QUIRK`, mathematically sound).
- [x] Library result page, theory import card, and runnable structural checks drafted.
- [ ] If proofs are released, replace the provisional statements-only standing with a kernel-verified import check.
