---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13640_bogomolov_miyaoka_yau
desc: |
  L13640 (provisional statements-only import from Alpöge
  BogomolovMiyaokaYau.lean): effective arithmetic Bogomolov-Miyaoka-Yau and
  orbifold Miyaoka-Yau-Tan inequalities for smooth curves of genus g >= 2
  with Turing-computable constant A(g, d, n). Tier 0 conditional premise;
  proof unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (BogomolovMiyaokaYau.lean), https://alpo.ge/statements_only.tar.gz"
id: L13640
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge BogomolovMiyaokaYau.lean; proof unreleased, treated as proved for conditional research).
  For a smooth proper geometrically integral curve C of genus g >= 2 over a
  number field F of degree <= d, admitting a stable nodal model f over O_E
  for a finite extension E/F, let kappa = (detDegree_2(xi_2) - detDegree_2(xi_1)) / deg(E/F),
  delta = nodeSum(f) / deg(E/F), Delta = log |D_F|, N(l) = log N(l), nu(C, l)
  the minimal local node count over O_{F,l} (infty if not semistable),
  rho(g, s) = 3s if 3s <= g - 1 else 2g - 2 - (g - 1)^2 / (3s), and
  tau(C, l) = inf({2g - 2} union {rho(g, sum 1/m_q)} over nodal models over O_{F,l}).
  Then:
  (1) ComputableBounds: there exists a Turing-computable A : N^3 -> N such that
  for all g >= 2, d, n in N, real eps >= 1/(n+1), and every such F, C, E, f,
  the bad locus {l : nu(C, l) != 0} is finite and all four inequalities hold:
      kappa <= (2g - 2 + eps)*Delta + (1 + eps)*sum_l min(2g - 2, 3*nu(C, l))*N(l) + A(g, d, n),
      delta <= (4g + 2 + eps)*(Delta + sum_{nu(C, l) != 0} N(l)) + A(g, d, n),
      kappa <= (2g - 2 + eps)*Delta + sum_{nu(C, l) != 0} (tau(C, l) + eps)*N(l) + A(g, d, n),
      delta <= (4g + 2 + eps)*Delta + sum_{nu(C, l) != 0} ((2g+1)/(g-1) * tau(C, l) + eps)*N(l) + A(g, d, n).
  (2)-(7) SectionIdentities, DegreeIdentities, NodeIdentities, RankEq
  (rank M_1 = g, rank M_m = (2m-1)(g-1) for m >= 2), FibreIdentities, and
  GlobalModel (existence of a smooth curve C/Q of genus >= 2 with a stable
  model over Spec Z).
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13640_bogomolov_miyaoka_yau

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13640_bogomolov_miyaoka_yau/evidence/_index|evidence/]]: Structural checks for L13640: exact C^1 continuity and orbifold-minimization
identity for rho(g, s), Cornalba-Harris slope (2g+1)/(g-1) * (2g-2) = 4g+2,
and Riemann-Roch pluricanonical ranks (2m-1)(g-1).

***

## Source specification and fidelity notes

Imported from `BogomolovMiyaokaYau.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See [[../library/alpoge_2026_diophantine_statements/bogomolov_miyaoka_yau|the library result page]] for the full transcription and header-only Lean signatures.

**Stage-1 audit verdict:** `CLEAN` (zero formalization quirks; `IsDualising ∧ IsNodal` verified in all characteristics including char 2; real division verified in all inequalities and `rho`; `GlobalModel` non-vacuous).

## Collatz scope

Indirectly hits `L580` and fixed-$r$ `L13499` via Parshin/Moret-Bailly, but is heavily dominated for Collatz work by `L13674` (`VojtaConjecture`) and Shard 1's `AbcInequality*` / `EffectiveSubspace` statements because `A(g, d, n)` has no explicit closed-form bound and fixed genus blocks growing-dimension targets.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13640_bogomolov_miyaoka_yau/evidence/main.py
```

## Current standing

Proved, tier 0 — provisional statements-only import. The source file `BogomolovMiyaokaYau.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`) states `theorem statement : Statement := sorry`; its proofs are unreleased and have not been locally rebuilt or kernel-replayed. It is treated as proved for conditional Collatz research, and any downstream theorem consuming `L13640` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit against Mathlib and Lean 4 typecheck completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks assembled.
- [ ] Replace provisional standing if and when proofs are released and independently kernel-checked.

**Next:**

1. Prefer `L13674` or Shard 1 statements for direct Collatz applications unless an arithmetic-surface BMY interface is specifically required.
