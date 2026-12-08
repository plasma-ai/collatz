---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13666_skolem_positivity
desc: |
  L13666 (provisional statements-only import of Alpöge SkolemPositivity.lean):
  effective sign dominance for all integer linear recurrences and decidability
  of positivity and ultimate positivity for all simple, simple-dominant,
  order-<=5, and tame recurrences. Treated as proved at tier 0 for conditional
  research; proofs unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (SkolemPositivity.lean), https://alpo.ge/statements_only.tar.gz"
id: L13666
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge SkolemPositivity.lean; proof
  unreleased, treated as proved for conditional research). For forward-indexed
  integer linear recurrences u(m + k) = sum_(i=0)^(k-1) a_i u(m + i) with
  characteristic polynomial chi_a(X) = X^k - sum_(i=0)^(k-1) a_i X^i satisfying
  chi_a(0) != 0, |a_i| <= H, |u(i)| <= H, and universal Skolem-Mahler-Lech
  period L_k = ((2 * k!)^(k! + 1))!, all ten conjuncts of
  SkolemPositivity.Statement hold: (1) every such recurrence admits a class
  form u(L_k m + r) = sum_(i=0)^(s-1) Q_i(m) beta_i^m (beta injective nonzero,
  Q_i nonzero) on each residue class r < L_k; (2) sum_i (deg Q_i + 1) <= k;
  (3) there is a computable N(k, H) such that for every nonzero class (s > 0)
  and all m >= N(k, H), u(L_k m + r) * D(m, m) > 0, where D(x, m) is the real
  dominant part; (4) effective class dichotomy and computable total deciders
  for positivity and ultimate positivity hold on stable-or-oscillating classes;
  (5) the same three properties hold on all tame classes (stable, oscillating,
  dominantCount <= 5, dominantCount = 7, or dominantCount = 6 outside
  IsCriticalClass 7); (6) positivity and ultimate positivity are decidable for
  all simple-dominant recurrences (dominantDegree = 0); (7) positivity and
  ultimate positivity are decidable for all recurrences of order <= 5; (8)
  every simple recurrence (chi_a separable) is simple-dominant; and (9)-(10)
  both positivity and ultimate positivity are decidable by computable total
  functions on all simple integer recurrences of arbitrary order.
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13666_skolem_positivity

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13666_skolem_positivity/evidence/_index|evidence/]]: Structural and small-instance checks for L13666 (SkolemPositivity.lean):
forward-indexed listRecurrence agreement, torsionBound and skolemPeriod base
values, order-0 edge case, and concrete positive vs oscillating simple LRS
examples.

***

## Statement and specification

This card imports `SkolemPositivity.Statement` from `SkolemPositivity.lean`
(215 lines) in Levent Alpöge's statements-only archive
`https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See
[[../library/alpoge_2026_diophantine_statements/skolem_positivity|the library result page]]
for the full mathematical statement, all 10 conjuncts, declaration headers, and
comparison to Ouaknine–Worrell (2014).

It provides universal effective sign dominance (`SignThresholdEffective`) for
all integer LRS and computable decidability of Positivity and Ultimate
Positivity for all simple LRS (arbitrary order), all simple-dominant LRS, all
order-$\le 5$ LRS, and all tame LRS outside the critical class
`dominantCount = 6 ∧ IsCriticalClass 7`.

## Fidelity audit and edge-case notes

- **Audit verdict:** `CLEAN` (no defects or quirks).
- **Edge cases verified:**
  - Complex conjugation permutes `dominantIndices β`, so `dominantPart` is automatically real for real sequences.
  - Because $L_k = ((2 k!)^{k!+1})!$ kills all root-of-unity ratios in the splitting field, `dominantPart` has only finitely many zeros for $s > 0$, validating strict inequality $u(L_k m + r) \cdot D(m, m) > 0$.
  - Order $k = 0$ (`[]`) is consistent (`chi = 1`, `coeff 0 = 1 ≠ 0`, `u ≡ 0`).
  - `IsRecList` requires $\chi_a(0) \ne 0$, excluding zero characteristic roots without loss of generality after shifting by at most $k$ terms.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13666_skolem_positivity/evidence/main.py
```

The script checks the forward-indexed `listRecurrence` semantics, `skolemPeriod`
base values, the $k = 0$ edge case, and concrete positive vs oscillating simple
LRS examples; it does not prove decidability of the Positivity Problem.

## Current standing

**Provisional statements-only import (tier 0).** In `statements_only.tar.gz`
(SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`),
`SkolemPositivity.lean` declares `theorem statement : Statement := sorry`; the
proofs are unreleased and have not been locally rebuilt or kernel-verified.
This row is treated as proved solely for conditional Collatz research: any
downstream theorem consuming `L13666` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks drafted.
- [ ] If proofs are released, replace the provisional statements-only standing with a kernel-verified import check.
