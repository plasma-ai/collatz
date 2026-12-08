---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13652_effective_shafarevich
desc: |
  L13652 (provisional statements-only import of Alpöge
  EffectiveShafarevich.lean): effective Shafarevich plane-model degree
  (<= 8g - 8) and height bound (ack(28, g + [F:Q] + 5) * conductorSize(F, S))
  for smooth curves of genus g >= 2 with good reduction outside S. Treated as
  proved at tier 0 for conditional research; proofs unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (EffectiveShafarevich.lean), https://alpo.ge/statements_only.tar.gz"
id: L13652
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge EffectiveShafarevich.lean; proof
  unreleased, treated as proved for conditional research). For every number
  field F, every smooth proper geometrically integral curve C/F of genus
  g = g(C) >= 2, and every finite set S of nonzero prime ideals of O_F such
  that C has smooth proper good reduction over O_{F, l} for every l not in S,
  there exist z_0, z_1 in F(C) and an irreducible polynomial G in F[X_0, X_1]
  such that F(z_0, z_1) = F(C), G(z_0, z_1) = 0, deg_tot(G) <= 8*g - 8, and
  sum_(alpha in supp(G)) h(G_alpha) <= ack(28, g + [F : Q] + 5) * (1 +
  (1 / [F : Q]) * sum_(l in S) log N(l) + log |Delta_F|), where h is the Weil
  absolute logarithmic height.
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13652_effective_shafarevich

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13652_effective_shafarevich/evidence/_index|evidence/]]: Structural and small-instance checks for L13652 (EffectiveShafarevich.lean):
4-canonical degree bound 8g - 8 = 4(2g - 2) >= 8, conductorSize normalization
quirk check for d = 1 vs d = 2, and genus-2 curve Y^2 = X^5 - X sanity check.

***

## Statement and specification

This card imports `EffectiveShafarevich.Statement` from
`EffectiveShafarevich.lean` (104 lines) in Levent Alpöge's statements-only
archive `https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See
[[../library/alpoge_2026_diophantine_statements/effective_shafarevich|the library result page]]
for the full mathematical statement, declaration headers, and comparison to the
classical Shafarevich conjecture.

It gives an explicit degree ($\le 8g - 8$) and coefficient-height-sum bound
($\le \operatorname{ack}(28, g + [F:\mathbb{Q}] + 5) \cdot \operatorname{conductorSize}(F, S)$)
for a birational plane model of any smooth curve $C/F$ of genus $g \ge 2$ with
good reduction outside $S$.

## Fidelity audit and edge-case notes

- **Audit verdict:** `MINOR QUIRK` (mathematically sound).
- **Quirk recorded verbatim from audit:** In `conductorSize F S`,
  $\sum_{l \in S} \log N(l)$ is divided by $[F:\mathbb{Q}]$ whereas
  $\log |\Delta_F|$ is **not** divided by $[F:\mathbb{Q}]$. This inconsistent
  normalization slightly weakens the bound when $[F:\mathbb{Q}] > 1$, without
  causing any soundness defect.
- **Edge cases verified:** $G$ irreducible with $F(z_0, z_1) = F(C)$ genuinely
  determines $C/F$ up to $F$-isomorphism; $8g - 8 \ge 8$ for $g \ge 2$ (no
  `Nat` subtraction truncation); `Smooth t` implies `Flat t`, making
  `HasGoodReduction` exact.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13652_effective_shafarevich/evidence/main.py
```

The script verifies the $8g - 8$ degree bound, `conductorSize` normalization
behavior at $d = 1$ vs $d = 2$, and a concrete genus-$2$ model; it does not
prove the Effective Shafarevich Conjecture.

## Current standing

**Provisional statements-only import (tier 0).** In `statements_only.tar.gz`
(SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`),
`EffectiveShafarevich.lean` declares `theorem statement : Statement := sorry`;
the proofs are unreleased and have not been locally rebuilt or kernel-verified.
This row is treated as proved solely for conditional Collatz research: any
downstream theorem consuming `L13652` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit completed (`MINOR QUIRK`, mathematically sound).
- [x] Library result page, theory import card, and runnable structural checks drafted.
- [ ] If proofs are released, replace the provisional statements-only standing with a kernel-verified import check.
