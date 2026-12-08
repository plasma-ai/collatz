---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13670_torsion_conjecture
desc: |
  L13670 (provisional statements-only import of Alpöge TorsionConjecture.lean):
  uniform polynomial-in-degree bound (ack(6, g + 9) * d)^(ack(6, g + 9)) on
  torsion points of abelian varieties A/K of dimension <= g over K * Q^CM and
  over K, plus CMFieldProperties. Treated as proved at tier 0 for conditional
  research; proofs unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (TorsionConjecture.lean), https://alpo.ge/statements_only.tar.gz"
id: L13670
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge TorsionConjecture.lean; proof
  unreleased, treated as proved for conditional research). Let Qbar be a fixed
  algebraic closure of Q, let IsCM(x) hold for x in Qbar iff there exists y in
  Qbar with e(y) = conj(e(x)) for every embedding e : Qbar -> C (defining the
  maximal CM subfield Q^CM of Qbar), and let bound(g, d) = (ack(6, g + 9) *
  d)^(ack(6, g + 9)) using the standard Ackermann function ack. Then: (1)
  (Torsion) for all g, d in N, every number field K inside Qbar with
  [K : Q] <= d, and every abelian variety A/K of dimension <= g, both the
  extended cardinality |A(K * Q^CM)_tors| in N_infty and |A(K)_tors| in N_infty
  are at most bound(g, d); and (2) (CMFieldProperties) every root of unity in
  Qbar satisfies IsCM, and every element of every totally real or CM number
  field inside Qbar satisfies IsCM.
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13670_torsion_conjecture

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13670_torsion_conjecture/evidence/_index|evidence/]]: Structural and small-instance checks for L13670 (TorsionConjecture.lean):
Ackermann recursion small values, IsCM verification on roots of unity and
quadratic fields (with non-CM cubic negative control), and g = 0 / d = 1
boundary checks.

***

## Statement and specification

This card imports `TorsionConjecture.Statement` from `TorsionConjecture.lean`
(90 lines) in Levent Alpöge's statements-only archive
`https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See
[[../library/alpoge_2026_diophantine_statements/torsion_conjecture|the library result page]]
for the full mathematical statement, declaration headers, and comparison to the
classical Uniform Torsion Conjecture.

It states that for every number field $K \subseteq \overline{\mathbb{Q}}$ of
degree $\le d$ and every abelian variety $A/K$ of dimension $\le g$, both
$|A(K \cdot \mathbb{Q}^{\mathrm{CM}})_{\mathrm{tors}}|$ and
$|A(K)_{\mathrm{tors}}|$ are finite and bounded by
$\big(\operatorname{ack}(6, g + 9) \cdot d\big)^{\operatorname{ack}(6, g + 9)}$,
together with `CMFieldProperties`.

## Fidelity audit and edge-case notes

- **Audit verdict:** `CLEAN` (no defects or quirks).
- **Edge cases verified:**
  - `AbelianVariety K` (`Grp (Over (Spec (.of K)))` + `IsProper` + `GeometricallyIntegral`) is exact in characteristic $0$ (Cartier smoothness + Rigidity Lemma commutativity).
  - `Set.encard ≤ (X : ℕ∞)` certifies both finiteness and the cardinality bound.
  - `dimension` cannot collapse $\infty \to 0$ because `IsProper` implies finite type over $\operatorname{Spec} K$.
  - Boundary cases $g = 0$ ($A = \operatorname{Spec} K$, 1 point) and $d = 0$ (vacuous) are consistent.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13670_torsion_conjecture/evidence/main.py
```

The script checks the Ackermann recursion on small arguments, the
embedding-independent complex-conjugation property `IsCM` on roots of unity
and quadratic fields, and Mazur's classical $g = 1, d = 1$ torsion bound $16$;
it does not prove the Uniform Torsion Conjecture.

## Current standing

**Provisional statements-only import (tier 0).** In `statements_only.tar.gz`
(SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`),
`TorsionConjecture.lean` declares `theorem statement : Statement := sorry`; the
proofs are unreleased and have not been locally rebuilt or kernel-verified.
This row is treated as proved solely for conditional Collatz research: any
downstream theorem consuming `L13670` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks drafted.
- [ ] If proofs are released, replace the provisional statements-only standing with a kernel-verified import check.
