---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13658_fueter_polya_explicit
desc: |
  L13658 (provisional statements-only import of Alpöge
  FueterPolyaExplicit.lean): for every odd natural number n >= tower(6, 421),
  the map (x, y) |-> x^n + 3 y^n from Q x Q to Q is injective. Treated as
  proved at tier 0 for conditional research; proofs unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (FueterPolyaExplicit.lean), https://alpo.ge/statements_only.tar.gz"
id: L13658
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge FueterPolyaExplicit.lean; proof
  unreleased, treated as proved for conditional research). Let tower(0, z) = z
  and tower(h+1, z) = 2^(tower(h, z)). Then for every odd natural number
  n >= tower(6, 421), the polynomial map (x, y) |-> x^n + 3 y^n from Q x Q to Q
  is injective.
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13658_fueter_polya_explicit

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13658_fueter_polya_explicit/evidence/_index|evidence/]]: Structural and small-instance checks for L13658 (FueterPolyaExplicit.lean):
6-fold tower base values, 3-adic valuation obstruction preventing axis
collisions, and small-grid injectivity of x^n + 3 y^n for odd n in {3, 5, 7}
with even-exponent negative control.

***

## Statement and specification

This card imports `FueterPolyaExplicit.Statement` from
`FueterPolyaExplicit.lean` (21 lines) in Levent Alpöge's statements-only
archive `https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See
[[../library/alpoge_2026_diophantine_statements/fueter_polya_explicit|the library result page]]
for the full mathematical statement, declaration headers, and comparison to
`L13657`.

In brief, for every odd $n \ge \operatorname{tower}(6, 421)$, the map
$(x, y) \mapsto x^n + 3 y^n : \mathbb{Q}^2 \to \mathbb{Q}$ is injective.

## Fidelity audit and edge-case notes

- **Audit verdict:** `CLEAN` (no defects or quirks).
- **Edge cases verified:** `Odd n` is $\exists k \in \mathbb{N},\; n = 2k + 1$;
  6-fold iteration `(fun x : ℕ => 2 ^ x)^[6] 421` is exact; no subtraction,
  division, or empty-set edge cases; strictly sharper than the fifth conjunct
  of `L13657`.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13658_fueter_polya_explicit/evidence/main.py
```

The script checks the 6-fold tower recursion on small arguments, absence of
trivial axis/sign-flip collisions for odd $n$, and injectivity on a small
rational grid for $n \in \{3, 5, 7\}$; it does not prove injectivity for
$n \ge \operatorname{tower}(6, 421)$.

## Current standing

**Provisional statements-only import (tier 0).** In `statements_only.tar.gz`
(SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`),
`FueterPolyaExplicit.lean` declares `theorem statement : Statement := sorry`;
the proofs are unreleased and have not been locally rebuilt or kernel-verified.
This row is treated as proved solely for conditional Collatz research: any
downstream theorem consuming `L13658` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks drafted.
- [ ] If proofs are released, replace the provisional statements-only standing with a kernel-verified import check.
