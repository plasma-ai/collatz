---
name: alpoge_2026_diophantine_statements/uniform_bombieri_lang
title: "uniform_bombieri_lang: Uniform Bombieri–Lang and Campana-special decomposition bounds"
desc: |
  Provisional statements-only premise from Levent Alpöge's statements_only
  archive (UniformBombieriLang.lean). Completely coefficient-independent
  uniform Bombieri-Lang bounds (Uniform, Lang, Count) with B = ack(23, sigma + 1)
  over arbitrary extensions K / Q(t) of degree <= sigma and arbitrary
  transcendence degree.
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# uniform_bombieri_lang: Uniform Bombieri–Lang and Campana-special decomposition bounds

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** File `UniformBombieriLang.lean` (104 lines) in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`).

**Read status.** Claims checked: all definitions and quantifiers were audited against Mathlib (`Module.rank`, `ValuationSubring`, `Derivation`) and typechecked in Lean 4; the archive contains only `theorem statement : Statement := sorry`, and no proof has been released or verified.

## Statement

- **Birational general type (`GeneralType k K`):** $K/k$ is finitely generated and admits $n \in \mathbb{N}$, a transcendence basis $z_1, \dots, z_n$ with dual derivations $D_1, \dots, D_n$, $m > 0$, and $g \in K^\times$ such that $g$ and every $g z_i$ are regular on every discrete valuation subring $O \subset K$ containing $k$ (at $n = 0$, `GeneralType k k` holds).
- **Ambient setup (`Uniformly`):** For every algebraically closed field $k$ of characteristic $0$, every $\sigma, N \in \mathbb{N}$ with $N \le \sigma$, every algebraically independent subset $t \subseteq k$ over $\mathbb{Q}$ (of arbitrary cardinality, finite or infinite), every intermediate field $K$ between $\mathbb{Q}(t)$ and $k$ with $\operatorname{rank}_{\mathbb{Q}(t)} K \le \sigma$ (using `Cardinal`-valued `Module.rank`), and every affine algebraic set $X \subseteq k^N$ cut out by polynomials of total degree $\le \sigma$ (`CutOutInWeight σ X`), set $B = \operatorname{ack}(23, \sigma + 1)$.

`Statement` is the conjunction of three uniform bounds:

1. **`Uniform`:** If $X$ admits a dominant rational map to a positive-dimensional variety of general type (`∃ e, Dominates e X`), then there exists a polynomial $P \in k[X_1, \dots, X_N]$ of total degree $\le B$ not vanishing identically on $X$ that vanishes on every $K$-rational point $x \in X(K)$.
2. **`Lang`:** There exists a collection $\mathcal{Z}$ of at most $B$ nonempty irreducible Zariski-closed subsets $Z \subseteq X$, each cut out in degree $\le B$ and admitting no dominant rational map to a positive-dimensional variety of general type (isolated points or Campana-special subvarieties), such that $X(K) \subseteq \bigcup_{Z \in \mathcal{Z}} Z$.
3. **`Count`:** If every irreducible subvariety of $X$ (equivalently every $L$-point $\xi$ of $X$) has function field `GeneralType k k(ξ)`, then $\# X(K) \le B$.

Declaration headers in `UniformBombieriLang.lean`:

```lean
namespace UniformBombieriLang
def DynamicalSetting.Closed {k : Type} [Field k] {ι : Type} (U Z : Set (ι → k)) : Prop
def DynamicalSetting.Irred {k : Type} [Field k] {ι : Type} (U Z : Set (ι → k)) : Prop
def BirationalTypes.Regular {k K : Type} [Field k] [Field K] [Algebra k K] {n : ℕ} (D : Fin n → Derivation k K K) (m : ℕ) (g : K) : Prop
def BirationalTypes.GeneralType (k K : Type) [Field k] [Field K] [Algebra k K] : Prop
def UniformBounds.GeneralPosition.CutOutInWeight {k : Type} [Field k] {N : ℕ} (δ : ℕ) (X : Set (Fin N → k)) : Prop
def UniformBounds.GeneralPosition.Dominates {k : Type} [Field k] {N : ℕ} (δ : ℕ) (X : Set (Fin N → k)) : Prop
def UniformBounds.GeneralPosition.points {k : Type} [Field k] {N : ℕ} (K : Set k) (X : Set (Fin N → k)) : Set (Fin N → k)
def UniformPoints.PointBounds.Uniformly (p : ∀ {k : Type} [Field k] {N : ℕ}, ℕ → Set k → Set (Fin N → k) → Prop) : Prop
def UniformPoints.PointBounds.Uniform : Prop
def UniformPoints.PointBounds.Lang : Prop
def UniformPoints.PointBounds.Count : Prop
def Statement : Prop
theorem statement : Statement
```

## Comparison to the classical statement

Significantly stronger than the Caporaso–Harris–Mazur (1997) uniform Bombieri–Lang conjecture: holds uniformly over arbitrary extensions $K/\mathbb{Q}(t)$ of degree $\le \sigma$ with unbounded (even infinite) transcendence degree $|t|$, applies to varieties dominating a positive-dimensional variety of general type (`Uniform`), supplies a full uniform Campana-special decomposition (`Lang`), and gives an explicit bound $\operatorname{ack}(23, \sigma + 1)$ completely independent of coefficients.

## Standing

Provisional statements-only premise: `UniformBombieriLang.lean` ends in `theorem statement : Statement := sorry`, its proofs are unreleased, and nothing has been kernel-checked beyond statement typechecking. It is treated as proved for conditional Collatz research; any downstream result using it is conditional on this premise. Read status: claims checked.

**Stage-1 audit verdict:** `CLEAN` (no defects or quirks; `Regular` over all DVRs verified equivalent to smooth projective regularity; `Module.rank` prevents infinite-dimensional `finrank = 0` junk; `GeneralType k k` holds at $n = 0$ so `Count` is non-vacuous on curves of genus $\ge 2$).

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13671_uniform_bombieri_lang/_index|L13671]]
