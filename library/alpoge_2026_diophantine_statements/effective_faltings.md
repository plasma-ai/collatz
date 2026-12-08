---
name: alpoge_2026_diophantine_statements/effective_faltings
title: "effective_faltings: Effective Faltings / Mordell–Lang height bound on abelian varieties"
desc: |
  Provisional statements-only premise from Levent Alpöge's statements_only
  archive (EffectiveFaltings.lean). Effective height bound for rational points
  off infinite translated abelian subvarieties on subvarieties of abelian
  varieties, with Turing-computable constant a(b) <= ack(17, b + 5) and
  non-vacuity witness AdditionLawsExist.
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# effective_faltings: Effective Faltings / Mordell–Lang height bound on abelian varieties

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** File `EffectiveFaltings.lean` (124 lines) in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`).

**Read status.** Claims checked: all definitions and quantifiers were audited against Mathlib and typechecked in Lean 4; the archive contains only `theorem statement : Statement := sorry`, and no proof has been released or verified.

## Statement

- An `AbelianVariety K` over a subfield $K \subset \overline{\mathbb{Q}}$ is a proper, geometrically integral group scheme over $\operatorname{Spec} K$ (smooth and commutative).
- A `Charts (r + 1)` on $A$ specifies an affine open cover $U_0, \dots, U_r$ defining a projective embedding $A \hookrightarrow \mathbb{P}^r_K$; `Coordinates c P y` identifies projective coordinates $y \in \overline{\mathbb{Q}}^{r+1} \setminus \{0\}$ of $P \in A(\overline{\mathbb{Q}})$.
- `IsLawOn X law` specifies a complete system of $n$ polynomial formulas `law j : Fin (r+1) → F[X, Y]` computing projective coordinates of the difference $P \cdot Q^{-1}$ on $X \times X$.
- `coeffHeight p` $= \sum_{\alpha \in \operatorname{supp}(p)} \log H_F(p_\alpha)$ (sum of relative logarithmic heights of coefficients).

`Statement` is the conjunction of two propositions:

1. **`∃ a : ℕ → ℕ, StatementWith a`:** There exists a Turing-computable function $a : \mathbb{N} \to \mathbb{N}$ satisfying $a(b) \le \operatorname{ack}(17, b + 5)$ for all $b \in \mathbb{N}$ such that `OffCosetsWith a (fun g d => a (g + d))` holds: for every $g \in \mathbb{N}$, number field $F \subset \overline{\mathbb{Q}}$, abelian variety $A/F$, chart $c : A.\mathrm{Charts}(r+1)$, subset $X \subset A$, homogeneous defining polynomials $\sigma_0, \dots, \sigma_{m-1} \in F[X_0, \dots, X_r]$ cutting out $X(\overline{\mathbb{Q}})$, and difference law `law` on $X$ with $m + n + r \le g$ and all total degrees $\le g$: for every $P \in X(\overline{\mathbb{Q}})$ with $F$-rational coordinates $z \in F^{r+1}$, either there exists an infinite subgroup $H \le A(\overline{\mathbb{Q}})$ with $P \cdot H \subseteq X(\overline{\mathbb{Q}})$, or
   $$\log H_F(z) \le a(g)\!\left(\sum_{i=0}^{m-1} \mathrm{coeffHeight}(\sigma_i) + \sum_{j=0}^{n-1}\sum_{l=0}^r \mathrm{coeffHeight}(\mathrm{law}_{j,l})\right) + a(g + [F:\mathbb{Q}])\big(1 + \log|\Delta_F|\big).$$
2. **`AdditionLawsExist`:** Every closed subset $X \subset A$ admits homogeneous defining equations $\sigma$ and a complete difference law `law` on $X$.

Declaration headers in `EffectiveFaltings.lean`:

```lean
namespace EffectiveFaltings
structure AbelianSetting.AbelianVariety (K : Type) [Field K] extends Grp (Over (Spec (.of K)))
structure AbelianSetting.AbelianVariety.Charts {K : AbelianSetting.Ground} (A : AbelianVariety K) (m : ℕ)
def AbelianSetting.AbelianVariety.Charts.Coordinates {K : AbelianSetting.Ground} {m : ℕ} {A : AbelianVariety K} (c : A.Charts m) (P : A.Point (algebraMap K Algebraic)) (y : Fin m → Algebraic) : Prop
def AbelianSetting.AbelianVariety.Charts.IsLawOn {F : Ground} {A : AbelianVariety F} {r n : ℕ} (c : A.Charts (r + 1)) (X : Set A.X.left) (law : Fin n → Fin (r + 1) → MvPolynomial (Fin (r + 1) ⊕ Fin (r + 1)) F) : Prop
def Corollaries.LogCotangent.coeffHeight {F τ : Type} [Field F] [NumberField F] (p : MvPolynomial τ F) : ℝ
def AbelianSetting.OffCosetsWith (a : ℕ → ℕ) (B : ℕ → ℕ → ℕ) : Prop
def AbelianSetting.AdditionLawsExist : Prop
def StatementWith (a : ℕ → ℕ) : Prop
def Statement : Prop
theorem statement : Statement
```

## Comparison to the classical statement

Effective version of Faltings's theorem (1991, Mordell–Lang for subvarieties of abelian varieties), which is classically open because Faltings's Diophantine approximation proof is ineffective. Strengthened by Turing computability of $a(b) \le \operatorname{ack}(17, b + 5)$ and linear dependence on coefficient heights. Completely subsumed by `effective_faltings_cosets`, which extends the bound to semi-abelian varieties (including tori $\mathbb{G}_m^d$) and adds explicit coset decompositions.

## Standing

Provisional statements-only premise: `EffectiveFaltings.lean` ends in `theorem statement : Statement := sorry`, its proofs are unreleased, and nothing has been kernel-checked beyond statement typechecking. It is treated as proved for conditional Collatz research; any downstream result using it is conditional on this premise. Read status: claims checked.

**Stage-1 audit verdict:** `CLEAN` (no defects or quirks; `Infinite H` with $P \cdot H \subseteq X$ is strictly equivalent to a positive-dimensional translated abelian subvariety $P + B \subseteq X$; edge cases $X = \emptyset$, $\dim A = 0$, $r = 0$, $m = 0$ hold cleanly).

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13646_effective_faltings/_index|L13646]]
