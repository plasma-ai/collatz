---
name: alpoge_2026_diophantine_statements/zilber_pink_heights
title: "zilber_pink_heights: Effective heights, counts, and model bounds for Zilber–Pink"
desc: |
  Provisional statements-only premise from Levent Alpöge's statements_only
  archive (ZilberPinkHeights.lean). Effective height and count bounds for
  optimal subvarieties in pure Shimura varieties (sub-polynomial D^(1/e)
  counts, polynomial D^kappa special complexity, model-independent
  AnyModelBounds for 3 | M) and mixed Shimura varieties (including tori
  G_m^d, CutOutOverIntegers at ack(26, b + s + 1)).
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# zilber_pink_heights: Effective heights, counts, and model bounds for Zilber–Pink

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** File `ZilberPinkHeights.lean` (397 lines) in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`).

**Read status.** Claims checked: all definitions (including neatness via `3 ∣ M` for `AnyModelBounds`, unquotiented mixed Shimura projective models, and sub-polynomial/polynomial field-degree bounds) were audited against Mathlib and typechecked in Lean 4; the archive contains only `theorem statement : Statement := sorry`, and no proof has been released or verified.

## Statement

Reusing `PureShimura` and `MixedShimura` from `zilber_pink_conjecture`, define `iteratedTower` (identical to `tower`), `PureShimuraBounds.ackermannBound s := ack 20 (s + 9)`, `towerBound n κ δ e := iteratedTower (n^2 + 99) (δ + e + κ)`, and `MixedShimuraBounds.Models.ackermannBound s := ack 26 (s + 1)`. A polynomial $P$ satisfies `SizeAtMost R P` if $\deg P \le R$ and $\max_m |P_m| \le R$. A field $K \subset \mathbb{C}$ satisfies `FinitelyGeneratedOfDegree D K` if $K$ has degree $\le D$ over some finitely generated purely transcendental $\mathbb{Q}(t_1, \dots, t_m) \subset \mathbb{C}$.

- A `ProjectiveModel L J₀ θ Γ' R ζ` is a projective embedding of $\Gamma' \backslash X^+$ by $r \le R$ cusp forms of weight $0 < k \le R$ whose image cone is quasi-projective over $\mathbb{Q}(\zeta)$ of `SizeAtMost R`.
- `ModelBound ζ C κ`: whenever $V$ is `CutOutOverField K δ V` with `FinitelyGeneratedOfDegree D K`, $\zeta \in K$, and $e > 0$: (1) $\#\{W \mid \mathrm{Optimal}(V, W)\} \le \omega := C(\delta, e) D^{1/e}$; (2) every optimal $W$ is an irreducible component of a set cut out over $K$ in degree $\le \omega$; (3) the smallest special subvariety $S \supseteq W$ has Lie-algebra integer-generator height (`ComplexityAtMost`) at most $(C(\delta, 1) D)^\kappa$.
- `OptimalHeights c`: whenever $V$ is `CutOutOverIntegers b V`, there are $\le c(b)$ optimal subvarieties $W \subseteq V$, each `CutOutOverIntegers (c b) W`, and for every 0-dimensional optimal $W$, every projective coordinate ratio $x_i/x_j$ of $W$ is algebraic of `SizeAtMost (c b)`.

`Statement` is the conjunction of three propositions:

1. **`PureShimuraBounds.ModelHeights`:** For every pure datum $(n, L, J_0, M, s)$ with `Small L s`, $0 < M \le s$, $3 \mid M$, and every $\Gamma$ with `Index L J₀ Γ s`, there exists a `ProjectiveModel` `(r, θ, ζ)` of complexity `ack 20 (s + 9)` for $\Gamma \cap \Gamma(M)$ satisfying `ModelBound` with $C(\delta, e) = \mathrm{towerBound}(n, \kappa_s, \delta, e)$, $\kappa_s = \mathrm{ackermannBound}(\mathrm{ackermannBound}(s))$, and `OptimalHeights` with $c(b) = \mathrm{ackermannBound}^{[12]}(b + s)$.
2. **`PureShimuraBounds.AnyModelBounds`:** For every `ProjectiveModel` `(r, θ, ζ)` of size $\le s$ for $\Gamma \cap \Gamma(M)$ ($3 \mid M$), there exists $\xi$ (with $\mathbb{Q}(\xi) \supseteq \mathbb{Q}(\zeta)$ of size $\le \mathrm{ackermannBound}(s)$) such that `θ` itself satisfies `ProjectiveModel ... ξ`, `ModelBound`, and `OptimalHeights` with the exact same bounds.
3. **`MixedShimuraBounds.Models.Heights`:** For every mixed datum $(n, D, \mu_0, N, s)$ with `Small D s` and $0 < N \le s$, there exist a finite-index subgroup $\Lambda$ of index $\le \operatorname{ack}(26, s + 1)$ with $\gamma \equiv I_n \pmod{N}$ and a finite projective model $\theta$ of the unquotiented mixed Shimura variety $\Lambda \backslash X$ (`Model D μ₀ Λ θ (ack 26 (s+1))`) such that:
   - **`Eqns`:** For every $\mathbb{Q}$-Lie subalgebra $U$ spanned by rational vectors of height $\le \omega$, $\Lambda \cdot \mathrm{domain}(U)$ is `CutOutOverIntegers (ack 26 (ω + s + 1))`;
   - **`HeightsAtMost`:** For every arithmetic $\Gamma \ge \Lambda$ and every closed $V$ of the quotient mixed Shimura variety that is `CutOutOverIntegers b V`, there are at most $\operatorname{ack}(26, b + s + 1)$ optimal subvarieties $W \subseteq V$, each `CutOutOverIntegers (ack 26 (b + s + 1))`.

Declaration headers in `ZilberPinkHeights.lean`:

```lean
namespace ZilberPinkHeights
def PureShimuraBounds.iteratedTower : ℕ → ℕ → ℕ
def PureShimuraBounds.congruenceSubgroup {n : ℕ} (L : PureShimura.LieLattice n) (J₀ : Fin n → ℝ) (M : ℕ) : Subgroup (GL (Fin n) ℤ)
def PureShimuraBounds.FinitelyGeneratedOfDegree (D : ℕ) (K : IntermediateField ℚ ℂ) : Prop
def PureShimuraBounds.ComplexityAtMost {n : ℕ} (L : PureShimura.LieLattice n) (J₀ : Fin n → ℝ) (Γ : Subgroup (GL (Fin n) ℤ)) (ω : ℝ) (S : Set (Fin n → ℝ)) : Prop
def PureShimuraBounds.FewOptimal ... : Prop
def PureShimuraBounds.ackermannBound (s : ℕ) : ℕ
def PureShimuraBounds.towerBound (n κ δ e : ℕ) : ℕ
structure PureShimuraBounds.ProjectiveModel ... : Prop
def PureShimuraBounds.ModelBound ... : Prop
def PureShimuraBounds.OptimalHeights ... : Prop
def PureShimuraBounds.ModelHeights : Prop
def PureShimuraBounds.AnyModelBounds : Prop
structure MixedShimuraBounds.Models.Model ... : Prop
def MixedShimuraBounds.Models.Eqns ... : Prop
def MixedShimuraBounds.Models.HeightsAtMost ... : Prop
def MixedShimuraBounds.Models.ackermannBound (s : ℕ) : ℕ
def MixedShimuraBounds.Models.Heights : Prop
def Statement : Prop
theorem statement : Statement
```

## Comparison to the classical statement

Dramatically strengthens qualitative Zilber–Pink by giving effective height bounds on all optimal subvarieties and 0-dimensional atypical points (`OptimalHeights`, `HeightsAtMost`), model-independent bounds for any neat pure Shimura model (`AnyModelBounds`, where $3 \mid M$ ensures torsion-freeness and log-general-type rigidity), sub-polynomial $D^{1/e}$ counts and polynomial $D^\kappa$ special-complexity bounds, and effective defining equations (`Eqns`) for all special subvarieties in mixed Shimura varieties.

## Standing

Provisional statements-only premise: `ZilberPinkHeights.lean` ends in `theorem statement : Statement := sorry`, its proofs are unreleased, and nothing has been kernel-checked beyond statement typechecking. It is treated as proved for conditional Collatz research; any downstream result using it is conditional on this premise. Read status: claims checked.

**Stage-1 audit verdict:** `CLEAN` (no defects or quirks; `3 ∣ M` neatness rigidity in `AnyModelBounds`, unquotiented `Model.sep` vs `D.u`, and `x_j = 0` / `0 < e` / `FiniteDimensional` edge cases all verified sound).

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13676_zilber_pink_heights/_index|L13676]]
