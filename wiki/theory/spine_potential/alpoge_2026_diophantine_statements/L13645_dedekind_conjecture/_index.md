---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13645_dedekind_conjecture
desc: |
  L13645 (provisional statements-only import of Alpöge DedekindConjecture.lean):
  Dedekind's zeta-quotient conjecture for extensions K/k of number fields and
  the compositum zeta-quotient identity for finite subfields K, M of Qbar.
  Treated as proved at tier 0 for conditional research; proofs unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (DedekindConjecture.lean), https://alpo.ge/statements_only.tar.gz"
id: L13645
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge DedekindConjecture.lean; proof
  unreleased, treated as proved for conditional research). Let zeta_F denote
  the Dedekind zeta function of a number field F. Then: (1) (Quotient) for all
  number fields k and K (in Type 0) with an extension structure Algebra k K,
  there exists an entire function g : C -> C such that g(s) * zeta_k(s) =
  zeta_K(s) for all s in C with Re(s) > 1; and (2) (Compositum) for all finite
  subfields K, M of a fixed algebraic closure Qbar of Q, there exists an entire
  function g : C -> C such that g(s) * (zeta_K(s) * zeta_M(s)) =
  zeta_(K join M)(s) * zeta_(K meet M)(s) for all s in C with Re(s) > 1.
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13645_dedekind_conjecture

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13645_dedekind_conjecture/evidence/_index|evidence/]]: Structural checks for L13645 (DedekindConjecture.lean): exact Frobenius
reciprocity and Grassmann multiplicity nonnegativity for Quotient and
Compositum across all subgroup pairs of S_3 and D_4.

***

## Statement and specification

This card imports `DedekindConjecture.Statement` from `DedekindConjecture.lean`
(26 lines) in Levent Alpöge's statements-only archive
`https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See
[[../library/alpoge_2026_diophantine_statements/dedekind_conjecture|the library result page]]
for the full mathematical statement, declaration headers, and comparison to the
classical conjecture.

It states both `Quotient` ($\zeta_K / \zeta_k$ entire for every extension $K/k$
of number fields) and `Compositum` ($\frac{\zeta_{K \sqcup M}\zeta_{K \sqcap M}}{\zeta_K\zeta_M}$
entire for all finite subfields $K, M \subset \overline{\mathbb{Q}}$).

## Fidelity audit and edge-case notes

- **Audit verdict:** `CLEAN` (no defects or quirks).
- **Edge cases verified:**
  - `Compositum` is mathematically exact: by Frobenius reciprocity and Grassmann's dimension formula, $\dim \pi^{H_1 \cap H_2} + \dim \pi^{\langle H_1, H_2 \rangle} - \dim \pi^{H_1} - \dim \pi^{H_2} \ge 0$ for every irreducible $\pi$ of $G$, with value $0$ for $\pi = 1$.
  - Mathlib's `dedekindZeta` skips the zero ideal cleanly (`LSeries.term f s 0 = 0`).
  - Nonvanishing of $\zeta_F$ on $\operatorname{Re}(s) > 1$ determines $g$ uniquely by the identity theorem.
  - Boundary cases ($k = K$, $K = M$, $K \subseteq M$) hold with $g \equiv 1$.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13645_dedekind_conjecture/evidence/main.py
```

The script checks the Grassmann representation-multiplicity inequality underlying
`Compositum` on all subgroup pairs of $S_3$ and $D_4$; it does not prove
Dedekind's conjecture.

## Current standing

**Provisional statements-only import (tier 0).** In `statements_only.tar.gz`
(SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`),
`DedekindConjecture.lean` declares `theorem statement : Statement := sorry`; the
proofs are unreleased and have not been locally rebuilt or kernel-verified.
This row is treated as proved solely for conditional Collatz research: any
downstream theorem consuming `L13645` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks drafted.
- [ ] If proofs are released, replace the provisional statements-only standing with a kernel-verified import check.
