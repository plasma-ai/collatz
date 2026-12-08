---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13655_extended_riemann_hypothesis
desc: |
  L13655 (provisional statements-only import of Alpöge
  ExtendedRiemannHypothesis.lean): the Extended Riemann Hypothesis and Hecke
  analytic continuation for Dedekind zeta functions of all number fields.
  Treated as proved at tier 0 for conditional research; proofs unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (ExtendedRiemannHypothesis.lean), https://alpo.ge/statements_only.tar.gz"
id: L13655
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge ExtendedRiemannHypothesis.lean;
  proof unreleased, treated as proved for conditional research). For every
  number field F (in Type 0), there exists an entire function Z : C -> C such
  that: (1) Z(s) = (s - 1) * zeta_F(s) for all s in C with Re(s) > 1, where
  zeta_F is the Dedekind zeta function of F; and (2) for all s in C with
  Re(s) > 0, if Z(s) = 0 then Re(s) = 1/2.
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13655_extended_riemann_hypothesis

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13655_extended_riemann_hypothesis/evidence/_index|evidence/]]: Structural and small-instance checks for L13655
(ExtendedRiemannHypothesis.lean): class-number-formula residues Z(1) > 0 for
Q and Q(i), critical-line symmetry, and certified flint.acb enclosure of the
first nontrivial zero of zeta_Q on Re(s) = 1/2.

***

## Statement and specification

This card imports `ExtendedRiemannHypothesis.Statement` from
`ExtendedRiemannHypothesis.lean` (16 lines) in Levent Alpöge's statements-only
archive `https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See
[[../library/alpoge_2026_diophantine_statements/extended_riemann_hypothesis|the library result page]]
for the full mathematical statement, declaration headers, and comparison to the
classical conjecture.

In brief, for every number field $F$, $(s - 1)\zeta_F(s)$ extends from
$\operatorname{Re}(s) > 1$ to an entire function $Z : \mathbb{C} \to \mathbb{C}$
whose zeros in $\operatorname{Re}(s) > 0$ all satisfy $\operatorname{Re}(s) = \tfrac{1}{2}$.

## Fidelity audit and edge-case notes

- **Audit verdict:** `CLEAN` (no defects or quirks).
- **Edge cases verified:**
  - Multiplying by $(s - 1)$ cancels the simple pole at $s = 1$, leaving $Z(1) = \operatorname{Res}_{s=1}\zeta_F(s) > 0$.
  - All trivial zeros of $\zeta_F$ lie at $s \in \{0, -1, -2, \dots\} \subseteq \{\operatorname{Re}(s) \le 0\}$, and $\zeta_F(1 + it) \ne 0$, $\zeta_F(it) \ne 0$ for $t \ne 0$, so $\{\operatorname{Re}(s) > 0 : Z(s) = 0\}$ captures the exact set of nontrivial zeros.
  - $Z$ is uniquely determined by the identity theorem from $\operatorname{Re}(s) > 1$.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13655_extended_riemann_hypothesis/evidence/main.py
```

The script verifies small-field residue positivity ($F = \mathbb{Q}, \mathbb{Q}(i)$),
critical-strip boundary conventions, and the first nontrivial zero of $\zeta_{\mathbb{Q}}$
on $\operatorname{Re}(s) = \tfrac{1}{2}$; it does not prove ERH.

## Current standing

**Provisional statements-only import (tier 0).** In `statements_only.tar.gz`
(SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`),
`ExtendedRiemannHypothesis.lean` declares `theorem statement : Statement := sorry`;
the proofs are unreleased and have not been locally rebuilt or kernel-verified.
This row is treated as proved solely for conditional Collatz research: any
downstream theorem consuming `L13655` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks drafted.
- [ ] If proofs are released, replace the provisional statements-only standing with a kernel-verified import check.
