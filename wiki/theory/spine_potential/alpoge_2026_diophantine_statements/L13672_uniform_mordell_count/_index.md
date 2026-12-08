---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13672_uniform_mordell_count
desc: |
  L13672 (provisional statements-only import of Alpöge
  UniformMordellCount.lean): explicit uniform Mordell point-count bound
  |C(F)| <= degreeBound(g + [F:Q]) for smooth curves of genus g >= 2 over
  number fields F. Treated as proved at tier 0 for conditional research; proofs
  unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (UniformMordellCount.lean), https://alpo.ge/statements_only.tar.gz"
id: L13672
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge UniformMordellCount.lean; proof
  unreleased, treated as proved for conditional research). Let
  jump(G, b) = iter(iter(99, G, b), G, b) where iter(k, f, x) is k-fold
  function iteration, and let degreeBound = iter(16, jump, b |-> ack(4*b + 21,
  b + 5)). Then for every number field F and every smooth proper geometrically
  integral curve C/F of genus g = g(C) >= 2, the extended cardinality of its
  F-rational points satisfies |C(F)| <= degreeBound(g + [F : Q]) in N_infty
  (certifying both finiteness and the explicit count bound).
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13672_uniform_mordell_count

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13672_uniform_mordell_count/evidence/_index|evidence/]]: Structural checks for L13672 (UniformMordellCount.lean): jump operator
identity on the successor function, monotonicity of jump, and minimum
argument floor g + [F:Q] >= 3 (giving Ackermann level >= 33).

***

## Statement and specification

This card imports `UniformMordellCount.Statement` from
`UniformMordellCount.lean` (75 lines) in Levent Alpöge's statements-only
archive `https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See
[[../library/alpoge_2026_diophantine_statements/uniform_mordell_count|the library result page]]
for the full mathematical statement, declaration headers, and comparison to
`L13673`.

It states $|C(F)|_{\mathbb{N}_\infty} \le \operatorname{degreeBound}(g + [F:\mathbb{Q}])$
for every smooth proper geometrically integral curve $C/F$ of genus $g \ge 2$
over a number field $F$, with `degreeBound` given by 16-fold iteration of
`jump` on `b ↦ ack (4 * b + 21) (b + 5)`.

## Fidelity audit and edge-case notes

- **Audit verdict:** `CLEAN` (no defects or quirks).
- **Edge cases verified:** Uses `ENat.card C.Point` (taking value `⊤` on
  infinite sets), so `ENat.card C.Point ≤ degreeBound (g + [F:Q])` genuinely
  certifies both finiteness and the explicit bound. Strictly dominated in its
  numerical bound by `L13673` (`Count`: `ack(11, g + [F:Q] + 5)`).

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13672_uniform_mordell_count/evidence/main.py
```

The script checks the `jump` iteration operator on toy functions and the
minimum argument floor $g + [F:\mathbb{Q}] \ge 3$; it does not prove Uniform
Mordell.

## Current standing

**Provisional statements-only import (tier 0).** In `statements_only.tar.gz`
(SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`),
`UniformMordellCount.lean` declares `theorem statement : Statement := sorry`;
the proofs are unreleased and have not been locally rebuilt or kernel-verified.
This row is treated as proved solely for conditional Collatz research: any
downstream theorem consuming `L13672` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks drafted.
- [ ] If proofs are released, replace the provisional statements-only standing with a kernel-verified import check.
