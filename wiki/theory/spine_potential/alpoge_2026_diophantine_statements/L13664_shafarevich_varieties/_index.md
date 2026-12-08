---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13664_shafarevich_varieties
desc: |
  L13664 (provisional statements-only import of Alpöge
  ShafarevichVarieties.lean): effective Shafarevich height and count bounds for
  smooth hypersurfaces (d >= 3) and general-type / rigid projective varieties
  with existential computable exponent G. Treated as proved at tier 0 for
  conditional research; proofs unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (ShafarevichVarieties.lean), https://alpo.ge/statements_only.tar.gz"
id: L13664
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge ShafarevichVarieties.lean; proof
  unreleased, treated as proved for conditional research). Let cond(S) = 1 +
  sum_(v in S) log N(v) + log |Delta_K| for a number field K and finite prime
  set S of O_K, and let h_K denote the relative logarithmic height. Then:
  (Part I, Hypersurfaces) there exists a computable G : N -> N such that for
  all n, d with d >= 3, every K, and every S: (Szpiro) every degree-d
  homogeneous F in K[X_0, ..., X_(n-1)] with smooth projective good reduction
  outside S admits a in K^* and g in GL_n(K) with h_K((a * (F o g))_alpha) <=
  (2 * [K : Q])^(G(n + d)) * cond(S) for all alpha; and (Count) there is a
  finite set T of size <= exp((2 * [K : Q])^(G(n + d)) * cond(S)) containing a
  (K^* x GL_n(K))-representative of every such F; and (Part II, Varieties)
  there exists a computable G : N -> N such that with kappa = (2 * [K : Q])^(G(N + d)),
  for all N, n, d, K, S: (1) every linearly nondegenerate smooth general-type
  projective ideal I in K[X_0, ..., X_(N-1)] saturated in degree d with
  embedded good reduction outside S admits a base change L/K of degree
  [L : Q] <= kappa, generators t_0, ..., t_n of its function field over L, and
  nonzero chi in K[T_0, ..., T_n] with chi(t) = 0, deg_tot(chi) <= kappa, and
  h_K(chi_alpha) <= kappa * cond(S); (2) at most exp(kappa * cond(S))
  K-birational classes of such general-type ideals exist; and (3) at most
  exp(kappa * cond(S)) K-isomorphism classes of canonically polarized varieties
  or minimal surfaces of general type (IsRigid) exist.
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13664_shafarevich_varieties

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13664_shafarevich_varieties/evidence/_index|evidence/]]: Structural checks for L13664 (ShafarevichVarieties.lean): Jacobian smoothness
IsSmoothForm in char p | d (Fermat cubic over F_3 vs F_5), binary cubic
discriminant check (n = 2, d = 3), and cond(S) >= 1 check.

***

## Statement and specification

This card imports `ShafarevichVarieties.Statement` from
`ShafarevichVarieties.lean` (245 lines) in Levent Alpöge's statements-only
archive `https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See
[[../library/alpoge_2026_diophantine_statements/shafarevich_varieties|the library result page]]
for the full mathematical statement, declaration headers, and comparison to the
Javanpeykar–Loughran and higher-dimensional Shafarevich conjectures.

It states effective Shafarevich height and count bounds for smooth projective
hypersurfaces of degree $d \ge 3$ (`Hypersurfaces`) and for general-type and
rigid projective varieties (`Varieties`) using an existential `Computable G`.

## Fidelity audit and edge-case notes

- **Audit verdict:** `MINOR QUIRK` (mathematically sound).
- **Quirks recorded verbatim from audit:**
  1. `SmoothCase.IsSmooth` requires **linear nondegeneracy** in
     $\mathbb{P}^{N-1}$ (`∀ f ∈ P, f.IsHomogeneous 1 → f = 0`), excluding
     varieties embedded in a hyperplane (one simply passes to their linear span
     $\mathbb{P}^{N'-1}$).
  2. `FieldCase.GoodOutside` requires **embedded** smooth reduction in
     $\mathbb{P}^{N-1}_{\mathcal{O}_v}$ up to $\mathrm{GL}_N(K)$ (i.e. good
     reduction of the pair $(X, \mathcal{O}_X(1))$) rather than abstract good
     reduction of $X$.
  3. In `GeneralCase.General` conjunct 1, `χ` is only required to be `χ ≠ 0`
     (not irreducible over $K$ or $L$), so `χ = 0` cuts out a hypersurface of
     bounded degree/height containing a birational model of $V(I)_L$ as one of
     its $\le \kappa$ irreducible components rather than uniquely specifying
     $V(I)_L$. Additionally, all three bounds use an existential `Computable G`
     with no explicit formula.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13664_shafarevich_varieties/evidence/main.py
```

The script verifies `IsSmoothForm` on the Fermat cubic $X_0^3 + X_1^3 + X_2^3$
over $\mathbb{F}_5$ (good reduction) and $\mathbb{F}_3$ (bad reduction where
$\operatorname{char}(k) \mid d$), plus `cond(S) >= 1`; it does not prove the
Shafarevich conjecture for varieties.

## Current standing

**Provisional statements-only import (tier 0).** In `statements_only.tar.gz`
(SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`),
`ShafarevichVarieties.lean` declares `theorem statement : Statement := sorry`;
the proofs are unreleased and have not been locally rebuilt or kernel-verified.
This row is treated as proved solely for conditional Collatz research: any
downstream theorem consuming `L13664` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit completed (`MINOR QUIRK`, mathematically sound).
- [x] Library result page, theory import card, and runnable structural checks drafted.
- [ ] If proofs are released, replace the provisional statements-only standing with a kernel-verified import check.
