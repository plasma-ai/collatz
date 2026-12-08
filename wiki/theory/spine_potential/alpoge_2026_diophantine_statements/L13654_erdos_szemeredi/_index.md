---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13654_erdos_szemeredi
desc: |
  L13654 (provisional statements-only import from Alpöge ErdosSzemeredi.lean):
  effective 3-set and h-fold Erdős-Szemerédi sum-product inequalities over
  number fields of degree <= d with tower-9 constants. Tier 0 conditional
  premise; proof unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (ErdosSzemeredi.lean), https://alpo.ge/statements_only.tar.gz"
id: L13654
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge ErdosSzemeredi.lean; proof unreleased, treated as proved for conditional research).
  For a finite set A in a number field F and h in N, let sums_h(A) and
  prods_h(A) denote the h-fold sumset and product set of A, and let
  tower(0, x) = x, tower(k+1, x) = 2^(tower(k, x)). Then:
  (1) ThreeSets: for all integers d, n >= 0, every number field F with
  deg(F/Q) <= d, all nonempty finite sets A, B, C in F with 0 not in A and
  0 not in C, and every N in N with |A|, |B|, |C| <= N and
  N >= tower(9, 10^9 * (n+1)^2 + d),
      |A| * |B| * N^(-1/(n+1)) < |A + B|   or   |A| * |C| * N^(-1/(n+1)) < |A * C|.
  (2) ManyTerms: for all integers h >= 2 and d, n >= 0, every number field F
  with deg(F/Q) <= d, and every nonempty finite set A in F,
      |A|^(h - 1/(n+1)) <= tower(9, 10^9 * h^4 * (n+1)^2 + d + 1)
                           * max(|sums_h(A)|, |prods_h(A)|).
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13654_erdos_szemeredi

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13654_erdos_szemeredi/evidence/_index|evidence/]]: Structural checks for L13654: exact h-fold sumset and product-set sizes on
arithmetic and geometric progressions, 0 in A edge case for ManyTerms, and
tower-9 inner-argument formulas.

***

## Source specification and fidelity notes

Imported from `ErdosSzemeredi.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See [[../library/alpoge_2026_diophantine_statements/erdos_szemeredi|the library result page]] for the full transcription and header-only Lean signatures.

**Stage-1 audit verdict:** `CLEAN` (zero formalization quirks; $0 \notin A, C$ verified in `ThreeSets`; $0 \in A$ harmless in `ManyTerms`; real division verified in both exponents).

## Collatz scope

- **Conceptual targets:** `L13565` (subset-sum multiplicity), `L13585` (two-copy collision excess), and `L13632`/`L13533` (dual Base-2/Base-3 occupation).
- **Major obstacles:** Operates in characteristic $0$ (cannot see modular wrap-around collisions mod $3^K$); `tower 9` in $h^4$ explodes if $h$ grows with orbit length $N$, restricting use to fixed-$h$ or 3-set bridges.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13654_erdos_szemeredi/evidence/main.py
```

## Current standing

Proved, tier 0 — provisional statements-only import. The source file `ErdosSzemeredi.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`) states `theorem statement : Statement := sorry`; its proofs are unreleased and have not been locally rebuilt or kernel-replayed. It is treated as proved for conditional Collatz research, and any downstream theorem consuming `L13654` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit against Mathlib and Lean 4 typecheck completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks assembled.
- [ ] Replace provisional standing if and when proofs are released and independently kernel-checked.

**Next:**

1. Use only for fixed-$h$ or 3-set characteristic-$0$ sum-product reductions.
