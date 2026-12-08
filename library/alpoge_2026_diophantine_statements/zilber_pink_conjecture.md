---
name: alpoge_2026_diophantine_statements/zilber_pink_conjecture
title: "zilber_pink_conjecture: Pure and mixed Shimura Zilber–Pink with effective weight bounds"
desc: |
  Provisional statements-only premise from Levent Alpöge's statements_only
  archive (ZilberPinkConjecture.lean). Full qualitative and effective
  Zilber-Pink conjecture for both pure and mixed Shimura varieties (including
  the pure algebraic torus G_m^d), bounding the count and defining weight of
  all optimal subvarieties by ack(22, delta + s + 1) (pure) and
  ack(26, delta + s + 1) (mixed).
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# zilber_pink_conjecture: Pure and mixed Shimura Zilber–Pink with effective weight bounds

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** File `ZilberPinkConjecture.lean` (315 lines) in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`).

**Read status.** Claims checked: all definitions (including Lie-lattice Cartan positivity, cusp-form Petersson boundedness, mixed Shimura data, and the $\mathbb{G}_m^d$ realization) were audited against Mathlib and typechecked in Lean 4; the archive contains only `theorem statement : Statement := sorry`, and no proof has been released or verified.

## Statement

- **Pure Shimura data (`PureShimura`):** A `LieLattice n` is an integral Lie algebra structure on $\mathbb{Z}^n$; `periodPoints L` is $\{J \in \mathbb{R}^n : \operatorname{ad}(J)^3 = -\operatorname{ad}(J),\; -(B \cdot (1 + 2\operatorname{ad}(J)^2)) > 0\}$; `hermitianDomain L J₀` is the connected component $X^+$ of $J_0$ of complex dimension $\frac{1}{2}\operatorname{rank}(\operatorname{ad}(J_0))$; $\Gamma \le \mathrm{GL}_n(\mathbb{Z})$ is an arithmetic subgroup of finite index in $\operatorname{Aut}(L, X^+)$. Weight-$k$ cusp forms (`IsForm L J₀ Γ k f`) define Zariski-closed sets, irreducible subvarieties, `Special` subvarieties ($\Gamma$-orbits of $X^+ \cap U_\mathbb{R}$ for $\mathbb{Q}$-Lie subalgebras $U$), defect $\delta(W) = \min_{S \supseteq W \text{ spec}} \dim S - \dim W$, `Optimal` subvarieties, and `Atypical` components.
- **Mixed Shimura data (`MixedShimura`):** A `Datum n` consists of a `LieLattice n`, a grading element $w \in \mathbb{Q}^n$ with $\operatorname{ad}(w)(\operatorname{ad}(w)-1)(\operatorname{ad}(w)-2) = 0$ ($\mathfrak{p} = \mathfrak{g}_0 \oplus \mathfrak{g}_1 \oplus \mathfrak{g}_2$), a centrality condition on $\mathfrak{g}_0^{\perp_B}$ acting on $\mathfrak{g}_2$, and a quotient subspace $D.u \subseteq \mathfrak{g}_2$. Holomorphic weight-$k$, index-$\chi$ Fourier–Jacobi cusp forms (`IsForm D μ₀ Γ k χ f`) define closed, special, optimal, and atypical subvarieties. Taking $\mathfrak{g}_0 = \mathbb{Q}w$, $\mathfrak{g}_1 = 0$, $\mathfrak{g}_2 = \mathbb{Q}^d$, $D.u = 0$, $J_0 = 0$ realizes the pure algebraic torus $\mathbb{G}_m^d(\mathbb{C})$ with Laurent polynomials as forms and torsion cosets as `Special`.

`Statement` is the conjunction of four propositions:

1. **`PureShimura.ZilberPink`:** For every pure Shimura datum $(n, L, J_0, \Gamma)$, `WellDefined` holds, every subvariety $V$ has finitely many optimal subvarieties, and every subvariety $V \subseteq S$ of a special $S$ has finitely many maximal atypical components in $S$.
2. **`MixedShimura.ZilberPink`:** The same `WellDefined` (with ambient dimension `complexDimension D μ₀ - finrank ℚ D.u`), `OptFinite`, and `AtypFinite` conclusions for every mixed Shimura datum $(n, D, \mu_0, \Gamma)$.
3. **`PureShimuraBounds.EffectiveBound`:** For every pure datum with `Small L s` ($n \le s$, $|c_{ijk}| \le s$) and `Index L J₀ Γ s`, every closed $V$ is cut out in some finite weight $\delta$, and whenever `CutOutInWeight L J₀ Γ δ V` holds, writing $C = \operatorname{ack}(22, \delta + s + 1)$: $\{W \mid \mathrm{Optimal}(V, W)\}$ has cardinality $\le C$ and every optimal $W$ is an irreducible component of a closed set cut out in weight $\le C$.
4. **`MixedShimuraBounds.EffectiveBound`:** Same effective bound for every mixed datum with `Small D s` and `Index D μ₀ Γ s`, with $C = \operatorname{ack}(26, \delta + s + 1)$.

Declaration headers in `ZilberPinkConjecture.lean`:

```lean
namespace ZilberPinkConjecture
structure PureShimura.LieLattice (n : ℕ)
def PureShimura.periodPoints {n : ℕ} (L : LieLattice n) : Set (Fin n → ℝ)
def PureShimura.hermitianDomain {n : ℕ} (L : LieLattice n) (J₀ : Fin n → ℝ) : Set (Fin n → ℝ)
structure PureShimura.IsForm {n : ℕ} (L : LieLattice n) (J₀ : Fin n → ℝ) (Γ : Subgroup (GL (Fin n) ℤ)) (k : ℕ) (f : FrameMatrix L J₀ → ℂ) : Prop
def PureShimura.Special {n : ℕ} (L : LieLattice n) (J₀ : Fin n → ℝ) (Γ : Subgroup (GL (Fin n) ℤ)) (S : Set (Fin n → ℝ)) : Prop
def PureShimura.Optimal {n : ℕ} (L : LieLattice n) (J₀ : Fin n → ℝ) (Γ : Subgroup (GL (Fin n) ℤ)) (V W : Set (Fin n → ℝ)) : Prop
def PureShimura.Atypical {n : ℕ} (L : LieLattice n) (J₀ : Fin n → ℝ) (Γ : Subgroup (GL (Fin n) ℤ)) (S V W : Set (Fin n → ℝ)) : Prop
def PureShimura.ZilberPink : Prop
def OptimalSubvarieties.ZilberPinkHolds {A : Type} (X : Set A) (𝓕 : Set (A → ℂ)) (SpecialSet : Set A → Prop) (R : A → A → Prop) (N : ℕ) : Prop
structure MixedShimura.Datum (n : ℕ)
def MixedShimura.periodPoints {n : ℕ} (D : Datum n) : Set (Fin n → ℂ)
structure MixedShimura.IsForm {n : ℕ} (D : Datum n) (μ₀ : Fin n → ℂ) (Γ : Subgroup (GL (Fin n) ℤ)) (k : ℕ) (χ : Fin n → ℚ) (f : FrameMatrix D μ₀ → ℂ) : Prop
def MixedShimura.Special {n : ℕ} (D : Datum n) (μ₀ : Fin n → ℂ) (Γ : Subgroup (GL (Fin n) ℤ)) (S : Set (Fin n → ℂ)) : Prop
def MixedShimura.ZilberPink : Prop
def PureShimuraBounds.EffectiveBound : Prop
def MixedShimuraBounds.EffectiveBound : Prop
def Statement : Prop
theorem statement : Statement
```

## Comparison to the classical statement

Captures the full Zilber–Pink conjecture for both pure and mixed Shimura varieties (Pink 2005, Conjecture 1.3; Habegger–Pila 2016 optimal-subvarieties formulation) — including multiplicative Zilber–Pink in $\mathbb{G}_m^d$, abelian Zilber–Pink, and universal abelian varieties — and upgrades both cases to effective Ackermann-bounded counts and defining weights (`ack 22` / `ack 26`).

## Standing

Provisional statements-only premise: `ZilberPinkConjecture.lean` ends in `theorem statement : Statement := sorry`, its proofs are unreleased, and nothing has been kernel-checked beyond statement typechecking. It is treated as proved for conditional Collatz research; any downstream result using it is conditional on this premise. Read status: claims checked.

**Stage-1 audit verdict:** `CLEAN` (no defects or quirks; cusp-form restriction, connectedness of `Special` via Mostow conjugacy, Killing/Jacobi signs, and exact $\mathbb{G}_m^d$ realization all verified sound).

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13675_zilber_pink_conjecture/_index|L13675]]
