---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13675_zilber_pink_conjecture
desc: |
  L13675 (provisional statements-only import from Alpöge
  ZilberPinkConjecture.lean): qualitative and effective Zilber-Pink conjecture
  for pure and mixed Shimura varieties (including tori G_m^d), bounding
  optimal subvariety counts and weights by ack 22 (pure) and ack 26 (mixed).
  Tier 0 conditional premise; proof unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (ZilberPinkConjecture.lean), https://alpo.ge/statements_only.tar.gz"
id: L13675
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge ZilberPinkConjecture.lean; proof unreleased, treated as proved for conditional research).
  All four Zilber-Pink statements hold for pure and mixed Shimura varieties
  (where MixedShimura includes pure algebraic tori G_m^d via g_0 = Q*w,
  g_1 = 0, g_2 = Q^d, D.u = 0, J_0 = 0):
  (1) PureShimura.ZilberPink: for every pure Shimura datum (n, L, J_0, Gamma),
  WellDefined holds, every subvariety V has finitely many optimal subvarieties,
  and every V subseteq S (special) has finitely many maximal atypical components.
  (2) MixedShimura.ZilberPink: the same WellDefined, OptFinite, and AtypFinite
  conclusions for every mixed Shimura datum (n, D, mu_0, Gamma).
  (3) PureShimuraBounds.EffectiveBound: for every pure datum with Small L s
  and Index L J_0 Gamma s, every closed V is cut out in finite weight delta,
  and with C = ack(22, delta + s + 1), #{W : Optimal(V, W)} <= C and every
  optimal W is an irreducible component of a closed set cut out in weight <= C.
  (4) MixedShimuraBounds.EffectiveBound: the same effective bound for every
  mixed datum with Small D s and Index D mu_0 Gamma s, with C = ack(26, delta + s + 1).
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13675_zilber_pink_conjecture

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13675_zilber_pink_conjecture/evidence/_index|evidence/]]: Structural checks for L13675: exact sl_2 Lie-lattice Cartan positivity
(ad(J)^3 = -ad(J), -(B * (1 + 2 ad(J)^2)) > 0, complex dimension 1) and
exact MixedShimura.Datum realization of the pure algebraic torus G_m^d.

***

## Source specification and fidelity notes

Imported from `ZilberPinkConjecture.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See [[../library/alpoge_2026_diophantine_statements/zilber_pink_conjecture|the library result page]] for the full transcription and header-only Lean signatures.

**Stage-1 audit verdict:** `CLEAN` (zero formalization quirks; cusp-form restriction, connectedness of `Special` via Mostow conjugacy, Killing/Jacobi signs, and exact $\mathbb{G}_m^d$ realization all verified sound).

## Collatz scope

- **Targets:** Through the $\mathbb{G}_m^d$ specialization of `MixedShimura`, yields effective multiplicative Zilber–Pink in $\mathbb{G}_m^d$ (effective Bombieri–Masser–Zannier / Maurin / Habegger in arbitrary fixed dimension $d$) for fixed-dimension multiplicative-resonance subproblems (`L580`, fixed-$r$ `L13499`, `L13503`).
- **Obstacles:** `ack 26` bound; weight/count-only (effective height bounds on optimal points live in `L13676`); fixed dimension $d$ blocks growing-length targets.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13675_zilber_pink_conjecture/evidence/main.py
```

## Current standing

Proved, tier 0 — provisional statements-only import. The source file `ZilberPinkConjecture.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`) states `theorem statement : Statement := sorry`; its proofs are unreleased and have not been locally rebuilt or kernel-replayed. It is treated as proved for conditional Collatz research, and any downstream theorem consuming `L13675` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit against Mathlib and Lean 4 typecheck completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks assembled.
- [ ] Replace provisional standing if and when proofs are released and independently kernel-checked.

**Next:**

1. Pair with `L13676` when height bounds on atypical multiplicative intersections in $\mathbb{G}_m^d$ are needed.
