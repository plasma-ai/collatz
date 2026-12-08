---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13639_artin_holomorphy
desc: |
  L13639 (provisional statements-only import of Alpöge ArtinHolomorphy.lean):
  Artin's holomorphy conjecture for nontrivial irreducible complex
  representations of Gal(L/K) for all finite Galois extensions L/K of number
  fields. Treated as proved at tier 0 for conditional research; proofs
  unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (ArtinHolomorphy.lean), https://alpo.ge/statements_only.tar.gz"
id: L13639
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge ArtinHolomorphy.lean; proof
  unreleased, treated as proved for conditional research). Let K and L be
  number fields (in Type 0) with L/K finite Galois and G = Aut_K(L). Let V be
  a nontrivial finite-dimensional complex vector space and rho : G -> GL_C(V)
  an irreducible nontrivial representation. For each nonzero prime ideal v of
  O_K, define IsEulerFactor(rho, v, P) to hold iff there exist a prime ideal Q
  of O_L lying over v, an arithmetic Frobenius sigma in G at Q over v
  (sigma(x) - x^(|O_K / v|) in Q for all x in O_L), and a C-linear endomorphism
  A on the inertia-invariant subspace V^(I_Q) agreeing with rho(sigma) on
  V^(I_Q), such that P(z) = det(id - z A) for all z in C. Then: (1) for every
  nonzero prime v of O_K, there exists P satisfying IsEulerFactor(rho, v, P);
  and (2) for every choice v |-> P_v of such Euler factors, there exists an
  entire function f : C -> C such that for all s in C with Re(s) > 1, the
  unconditional Euler product prod_v P_v(absNorm(v)^(-s))^(-1) converges to
  f(s).
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13639_artin_holomorphy

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13639_artin_holomorphy/evidence/_index|evidence/]]: Structural and small-instance checks for L13639 (ArtinHolomorphy.lean):
S_3 2-dimensional irreducible representation Euler factors across all
conjugacy classes, inertia-invariant restriction checks, and nonvanishing on
Re(s) > 1.

***

## Statement and specification

This card imports `ArtinHolomorphy.Statement` from `ArtinHolomorphy.lean` (62
lines) in Levent Alpöge's statements-only archive
`https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See
[[../library/alpoge_2026_diophantine_statements/artin_holomorphy|the library result page]]
for the full mathematical statement, declaration headers, and comparison to the
classical conjecture.

In brief, for every finite Galois extension $L/K$ of number fields and every
nontrivial irreducible finite-dimensional complex representation $\rho$ of
$\operatorname{Gal}(L/K)$, local Euler factors
$P_v(z) = \det(\mathrm{id}_{V^{I_Q}} - z \rho(\sigma)|_{V^{I_Q}})$ exist at
every nonzero prime $v$ of $\mathcal{O}_K$, and the Euler product
$\prod_v P_v(N(v)^{-s})^{-1}$ on $\operatorname{Re}(s) > 1$ extends to an
entire function $f : \mathbb{C} \to \mathbb{C}$.

## Fidelity audit and edge-case notes

- **Audit verdict:** `CLEAN` (no defects or quirks).
- **Edge cases verified:**
  - $Q \cap \mathcal{O}_K = v$ with $v \in \operatorname{Spec}^{(1)}(\mathcal{O}_K)$ forces $Q \ne (0)$.
  - `IsFrobeniusAt v σ Q` forces $\sigma(Q) = Q$ and normalizes $I_Q$, so $\rho(\sigma)$ preserves $V^{I_Q}$ and $P_v(z)$ is independent of $(Q, \sigma)$.
  - When $V^{I_Q} = 0$, $\det(\mathrm{id} - z A) = 1$, matching the classical local factor $1$.
  - For $\operatorname{Re}(s) > 1$, $N(v) \ge 2$ and every eigenvalue of $A$ is a root of unity, so $P_v(N(v)^{-s}) \ne 0$ and `HasProd` converges unconditionally.
  - The degenerate case $L = K$ is vacuously satisfied because $\exists g,\; \rho(g) \ne \mathrm{id}_V$ fails.
  - Universe `Type 0` is lossless for number fields and finite-dimensional $\mathbb{C}$-vector spaces.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13639_artin_holomorphy/evidence/main.py
```

The script checks small non-vacuous instances of the local Euler-factor
definition (for the 2-dimensional irreducible representation of $S_3$) and
boundary conditions; it does not prove Artin's holomorphy conjecture.

## Current standing

**Provisional statements-only import (tier 0).** In `statements_only.tar.gz`
(SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`),
`ArtinHolomorphy.lean` declares `theorem statement : Statement := sorry`; the
proofs are unreleased and have not been locally rebuilt or kernel-verified.
This row is treated as proved solely for conditional Collatz research: any
downstream theorem consuming `L13639` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks drafted.
- [ ] If proofs are released, replace the provisional statements-only standing with a kernel-verified import check.
