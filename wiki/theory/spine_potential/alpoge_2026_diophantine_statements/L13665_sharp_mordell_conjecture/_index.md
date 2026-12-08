---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13665_sharp_mordell_conjecture
desc: |
  L13665 (provisional statements-only import of Alpöge
  SharpMordellConjecture.lean): Vojta's Sharp Mordell Conjecture / psi-class
  discriminant-height inequality on Mbar_{g,n} with sharp leading slope
  1 + eps and explicit Ackermann constants ack(16, s + 5) (g = 0) and
  ack(19, s + 5) (g >= 1). Treated as proved at tier 0 for conditional
  research; proofs unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (SharpMordellConjecture.lean), https://alpo.ge/statements_only.tar.gz"
id: L13665
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge SharpMordellConjecture.lean; proof
  unreleased, treated as proved for conditional research). For a pointed marked
  smooth proper geometrically integral curve P = (C, x, Delta) over a number
  field F of genus g = g(C) and marked divisor degree m = deg(Delta) (total
  marked points n = m + 1), let P.conductor = (sum_(l in P.bad) log N(l) +
  log |Delta_F|) / [F : Q] and let discHeight(F, P) be the embedded-disc /
  difference height infimum. Then all 8 packages of
  SharpMordellConjecture.Statement hold: (1) (ExplicitInequalities) for all
  gamma, n with n >= 1 and 2*gamma + n > 3, discHeight is a psi-class height
  (IsHeightOfPsi gamma n discHeight), and for all r <= s, gamma + n <= s + 1,
  eps * (s + 1) >= 1, [F : Q] <= r, and P of type (gamma, n - 1),
  discHeight(F, P) <= (1 + eps) * P.conductor + ack(19, s + 5), with the
  corresponding bound (1 + 1/(s+1)) * P.conductor + ack(19, s + 5) + c for
  every psi-height h; (2) (SharpInequality) PsiExists, SharpMordellAll, and
  FiniteBad; (3) (Comparisons) Complete, Comparable, PsiOfOne, and
  SharpMordellAllWith(nestedBound 24); (4) (ExplicitConstantsForm) DiscIsPsi,
  SharpMordellDisc(nestedBound 24), DiscsOfWeil, and Least (IsGLB); (5)
  (AckermannBounds) SharpMordellWith(ack 19), DiscMordell(ack 19) including
  M_{1,1}, LineHeightWith n s with constant ack(16, s + 5) (giving explicit
  (1 + 1/(s+1)) ABC over number fields of degree <= s at n = 3), and
  Canonical/Divisor Ackermann bounds; (6) (AuxiliaryInequalities) WeilOfDiscs,
  PsiFibre, SharpMordell; (7) (Families) PointedHeight, DivisorForms,
  SplittingProperties; and (8) (Rings) PointHeightDiagonal and
  PairHeightDiagonal in Laurent-series form.
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13665_sharp_mordell_conjecture

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13665_sharp_mordell_conjecture/evidence/_index|evidence/]]: Structural checks for L13665 (SharpMordellConjecture.lean): positive sign of
logHeight(a) - logHeight(b) on P^1 with Z = {0, 1, 2}, ampleness threshold
2g + m > 2 <=> 2*gamma + n > 3, and diffHeight on small 3-point ABC triples.

***

## Statement and specification

This card imports `SharpMordellConjecture.Statement` from
`SharpMordellConjecture.lean` (787 lines) in Levent Alpöge's statements-only
archive `https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See
[[../library/alpoge_2026_diophantine_statements/sharp_mordell_conjecture|the library result page]]
for the full mathematical statement, all 8 packages, declaration headers, and
comparison to Vojta's Sharp Mordell Conjecture.

It establishes the Arakelov–Vojta $\psi$-class discriminant-height inequality
$\operatorname{discHeight}(F, P) \le (1 + \varepsilon) P.\mathrm{conductor} + \operatorname{ack}(19, s + 5)$
(and `ack(16, s + 5)` at $g = 0$ via `LineHeightWith`) together with the
equivalence of all four height models.

## Fidelity audit and edge-case notes

- **Audit verdict:** `CLEAN` (no defects or quirks).
- **Edge cases verified:**
  - `logHeight a - logHeight b` in `HasHeight` has the exact positive sign $+k \cdot h_{\omega(Z)}(x)$ (verified on $\mathbb{P}^1$ with $Z = \{0, 1, 2\}$).
  - Every invocation of `IsDisc` / `IsDivisorDisc` is guarded by `0 < g`.
  - `FiniteBad` guards `∑ᶠ l ∈ P.bad` against infinite-support zeroing; `Least` (`IsGLB`) guards `sInf` on `discHeight`.
  - `IsNodal` (`FormallyUnramified`) cleanly distinguishes nodes from cusps.
  - Harmless minor observations: `DivisorForms` allows $g = 0, n = 2$ (vacuous) and `LineHeightWith n s` allows $n \le 2$ (trivial); `DiscMordell` additionally covers $\mathcal{M}_{1, 1}$.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13665_sharp_mordell_conjecture/evidence/main.py
```

The script checks the `HasHeight` sign on $\mathbb{P}^1$ with $Z = \{0, 1, 2\}$,
the ampleness threshold $2g + m > 2 \iff 2\gamma + n > 3$, and `diffHeight` on
small ABC triples; it does not prove Vojta's Sharp Mordell Conjecture.

## Current standing

**Provisional statements-only import (tier 0).** In `statements_only.tar.gz`
(SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`),
`SharpMordellConjecture.lean` declares `theorem statement : Statement := sorry`;
the proofs are unreleased and have not been locally rebuilt or kernel-verified.
This row is treated as proved solely for conditional Collatz research: any
downstream theorem consuming `L13665` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks drafted.
- [ ] If proofs are released, replace the provisional statements-only standing with a kernel-verified import check.
