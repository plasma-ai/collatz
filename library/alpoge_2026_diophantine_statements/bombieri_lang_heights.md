---
name: alpoge_2026_diophantine_statements/bombieri_lang_heights
title: "bombieri_lang_heights: Effective Bombieri–Lang, Lang–Vojta, and hyperbolic height bounds"
desc: |
  Provisional statements-only premise from Levent Alpöge's statements_only
  archive (BombieriLangHeights.lean). Conjunction of 10 effective height
  theorems (WithForms, FromEquations, ExplicitlyComputed): projective and
  logarithmic general-type, special-locus, and Kobayashi-hyperbolic height
  bounds (ack 17 to ack 21) plus a partial-recursive hyperbolic height
  algorithm.
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# bombieri_lang_heights: Effective Bombieri–Lang, Lang–Vojta, and hyperbolic height bounds

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** File `BombieriLangHeights.lean` (428 lines) in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`).

**Read status.** Claims checked: all definitions and quantifiers were audited against Mathlib and typechecked in Lean 4; the archive contains only `theorem statement : Statement := sorry`, and no proof has been released or verified.

## Statement

`Statement` is the conjunction `WithForms ∧ FromEquations ∧ ExplicitlyComputed`, bundling ten effective Bombieri–Lang, Lang–Vojta, and Brody–Kobayashi height theorems:

1. **`WithForms.1` (`LangVojtaWith (fun g => ack 17 (g + 5))`):** For an `AbcStatement.Pair P` of bounded size $g$, $m + n + 1 \le g$, and $n + 1$ divisorial log-$m$-forms $f_0, \dots, f_n$ of `QuotOfSize g` with independent ratios: for every number field $F$ and specialization $y \in F^{M+1}$, either $y \circ T$ is `Exceptional (ack 17 (g + 5))`, or
   $$\frac{\log H_F(y)}{[F:\mathbb{Q}]} \le \operatorname{ack}(17, g + 5) \cdot \mathrm{truncCount}_P(y) + \operatorname{ack}(17, g + [F:\mathbb{Q}] + 5)\big(1 + \log|\Delta_F|\big),$$
   where $\mathrm{truncCount}_P(y) = \frac{1}{[F:\mathbb{Q}]} \sum_{v : \forall j, \exists b, |g_j(y)|_v < |y_b|_v^{\deg_j}} \log N(v)$.
2. **`WithForms.2` (`LogFormsAreDivisorial`):** Every algebraic log form (`P.IsLogForm m k f`) is a divisorial form (`IsDivisorialForm P m k f`).
3. **`FromEquations.1` (`ProjectiveHeights.Level`, $G(g) = \operatorname{ack}(19, g+5)$):** Removes `QuotOfSize` on $f_i$ for a `Site M` of size $g$ with boundary $B$: either `Exceptional (G g) (y ∘ X.T)` or (relative height) $\log H_F(y) \le G(g)\,\mathrm{count}(B, e, y) + G(g + [F:\mathbb{Q}])(1 + \log|\Delta_F|)$.
4. **`FromEquations.2` (`ProjectiveHeights.General`, $G(g) = \operatorname{ack}(19, g+5)$):** For any `Site M` with $M \le g$, `X.Size g`, and `IsGeneralType ℚ X.K X.n`, either `Exceptional (G g) (y ∘ X.T)` or $\log H_F(y) \le G(g + [F:\mathbb{Q}])(1 + \log|\Delta_F|)$.
5. **`FromEquations.3` (`ProjectiveHeights.Special`, $G(g) = \operatorname{ack}(21, g+5)$):** For any $M \le g$ and $y \in F^{M+1}$ with $y_0 = 1$, either $\log H_F(y) \le G(g + [F:\mathbb{Q}])(1 + \log|\Delta_F|)$, or $y$ lies on a positive-dimensional `Site M` of size $G(g)$ satisfying all `Bounded g` equations of $y$ that is not of general type.
6. **`FromEquations.4` (`ProjectiveHeights.Hyperbolic`, $G(g) = \operatorname{ack}(21, g+6)$):** For weighted-homogeneous equations $E$ of size $\le g$ over $\mathbb{Q}(\theta)$ (`Exceptional g ![θ]`) and $y \in V_\theta(E)(F) \setminus \{0\}$: if $V_{\sigma\theta}(E)$ is Brody hyperbolic or Kobayashi hyperbolic modulo $\{h = 0\}$ with $h(\theta, y) \ne 0$, then $\log H_F(y) \le G(g + [F:\mathbb{Q}])(1 + \log|\Delta_F|)$.
7. **`FromEquations.5` (`LogarithmicHeights.General`, $G(g) = \operatorname{ack}(19, g+5)$):** Logarithmic counterpart of `ProjectiveHeights.General` with boundary $B_0, \dots, B_{r-1}$ of common degree $e$ (`LogGeneral X B e`), adding $G(g)\,\mathrm{count}(B, e, y)$ to the RHS.
8. **`FromEquations.6` (`LogarithmicHeights.Special`, $G(g) = \operatorname{ack}(21, g+5)$):** Logarithmic counterpart of `ProjectiveHeights.Special` for $y$ with $y_0 = 1$ and $\exists j, B_j(y) \ne 0$.
9. **`FromEquations.7` (`LogarithmicHeights.Hyperbolic`, $G(g) = \operatorname{ack}(21, g+5)$):** Logarithmic Kobayashi-hyperbolic height bound for $\theta \in \mathcal{O}_F$, `Exceptional g ![θ]`, `HyperbolicModulo (cone (σ θ) E B) {h = 0}`, and $h(\theta, y) \ne 0$: $\log H_F(y) \le G(g)\,\mathrm{boundary}(\theta, B, e, y) + G(g + [F:\mathbb{Q}])(1 + \log|\Delta_F|)$.
10. **`ExplicitlyComputed` (`SearchHeights.HyperbolicAlgorithm`):** Existence of a partial recursive (`Partrec`) function $f((N, w, G, H), d) \rightharpoonup \mathbb{N}$ halting on every valid encoding of a projective cone $V(G)$ over $\mathbb{Q}(\theta)$ Kobayashi hyperbolic modulo $V(H)$, outputting $C \in \mathbb{N}$ such that $\log H_F(y) \le C(1 + \log|\Delta_F|)$ for all $F$ of degree $d$ and $y \in V_t(G)(F) \setminus V_t(H)(F)$.

Declaration headers in `BombieriLangHeights.lean`:

```lean
namespace BombieriLangHeights
structure AbcStatement.Pair : Type 1
def AbcStatement.Pair.IsLogForm (P : Pair) (m k : ℕ) (f : P.K) : Prop
def AbcStatement.Pair.truncCount (P : Pair) {F : Type} [Field F] [NumberField F] (y : Fin (P.M + 1) → F) : ℝ
def Arithmetic.ExplicitHeights.LangBound ... : Prop
def Arithmetic.DivisorialModels.IsDivisorialForm (P : AbcStatement.Pair) (m k : ℕ) (f : P.K) : Prop
def Arithmetic.DivisorialModels.LangVojtaWith (G : ℕ → ℕ) : Prop
structure Arithmetic.HeightTransfer.Site (M : ℕ) : Type 1
def Arithmetic.HeightTransfer.count {M r : ℕ} (B : Fin r → MvPolynomial (Fin (M + 1)) ℤ) (e : Fin r → ℕ) {F : Type} [Field F] [NumberField F] (y : Fin (M + 1) → F) : ℝ
inductive Arithmetic.Hyperbolic.Chain {N : ℕ} (S : Set (Space N)) : ℝ → Space N → Space N → Prop
def Arithmetic.Hyperbolic.HyperbolicModulo {N : ℕ} (S Δ : Set (Space N)) : Prop
def Arithmetic.ProjectiveHeights.Level : Prop
def Arithmetic.ProjectiveHeights.General : Prop
def Arithmetic.ProjectiveHeights.Special : Prop
def Arithmetic.ProjectiveHeights.Hyperbolic : Prop
def Arithmetic.LogarithmicHeights.General : Prop
def Arithmetic.LogarithmicHeights.Special : Prop
def Arithmetic.LogarithmicHeights.Hyperbolic : Prop
abbrev Arithmetic.VojtaInequality.SchemeSetting.SearchProcedure : Type
def Arithmetic.SearchHeights.HyperbolicAlgorithm : Prop
def LogFormsAreDivisorial : Prop
def WithForms : Prop
def FromEquations : Prop
def ExplicitlyComputed : Prop
def Statement : Prop
theorem statement : Statement
```

## Comparison to the classical statement

Substantially strengthens classical Bombieri–Lang and Lang–Vojta by giving effective Ackermann-bounded heights (`ack 17`–`ack 21`), explicit non-(log-)general-type special-locus decomposition (`Special`), projective and logarithmic Kobayashi-hyperbolic-modulo-$\Delta$ height bounds, and a Turing-computable algorithm (`HyperbolicAlgorithm`).

## Standing

Provisional statements-only premise: `BombieriLangHeights.lean` ends in `theorem statement : Statement := sorry`, its proofs are unreleased, and nothing has been kernel-checked beyond statement typechecking. It is treated as proved for conditional Collatz research; any downstream result using it is conditional on this premise. Read status: claims checked.

**Stage-1 audit notes (`MINOR QUIRK`):**

- **`finsum = 0` junk value on the boundary $D$:** In `Pair.truncCount` and `HeightTransfer.count`, if $\forall j, B_j(y) = 0$ (so $y \in D$) while $y_0 = 1$, the condition $v(B_j(y)) < v(y_0)^{e_j}$ holds at infinitely many finite places $v$, so Mathlib's `∑ᶠ` returns `0`. This does not break `Statement` (whenever $y \in D$ is allowed, the `Exceptional` disjunct holds automatically via the minimal polynomial of $B_j(x)$, and `LogarithmicHeights.Special`/`Hyperbolic` explicitly require $\exists j, B_j(y) \ne 0$), but downstream consumers must never invoke `truncCount` or `count` as an intersection-multiplicity bound without checking $y \notin D$.
- **Mixed relative vs. absolute height normalization:** `WithForms` (`LangVojtaWith`) divides both `logHeight y` and `P.truncCount y` by $[F:\mathbb{Q}]$ (absolute height), whereas `FromEquations` and `ExplicitlyComputed` leave `logHeight y`, `count`, and `boundary` unnormalized (relative height $[F:\mathbb{Q}] h_{\mathrm{abs}}$). Both sides match consistently in every clause, but consumers transferring bounds across sections must track the $[F:\mathbb{Q}]$ factor.

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13642_bombieri_lang_heights/_index|L13642]]
