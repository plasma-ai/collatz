---
name: alpoge_2026_diophantine_statements/szpiro_conjecture_sharp
title: "szpiro_conjecture_sharp: Sharp Szpiro, j-height, Faltings height, and Tamagawa bounds"
desc: |
  Provisional statements-only premise from Levent Alpöge's statements_only
  archive (SzpiroConjectureSharp.lean). Double-exponential number-field Szpiro,
  j-invariant height, and generalized Szpiro bounds, plus rational modified
  Szpiro, Faltings height, and Tamagawa product bounds.
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# szpiro_conjecture_sharp: Sharp Szpiro, j-height, Faltings height, and Tamagawa bounds

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** File `SzpiroConjectureSharp.lean` (255 lines) in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`).

**Read status.** Claims checked: all definitions (including exact Faltings 1983 area normalization and exact $E_0(\mathbb{Q}_p)$ Tamagawa index) were audited against Mathlib (`WeierstrassCurve`, `MeasureTheory.volume`) and typechecked in Lean 4; the archive contains only `theorem statement : Statement := sorry`, and no proof has been released or verified.

## Statement

Retaining all definitions from `szpiro_conjecture`, define four additional invariants:

- **`jInv W`:** $j(W) = W.c_4^3 / W.\Delta \in F$.
- **`naiveCurveHeight W`:**
  $$h_{\mathrm{Szp}}(W) = \operatorname{logMinDisc}(W) + \frac{1}{[F:\mathbb{Q}]} \sum_{\sigma : F \hookrightarrow \mathbb{C}} \log \max\!\big(1, |\sigma(j(W))|\big).$$
- **`faltingsHeightInt W` (for $W / \mathbb{Z}$):** With $P_W(x) = 4 x^3 + b_2 x^2 + 2 b_4 x + b_6$, define
  $$\operatorname{curveArea}(W_\mathbb{C}) = 2 \int_{x \in \mathbb{C}} |P_W(x)|^{-1} \, d\mu(x) = \int_{E(\mathbb{C})} \frac{i}{2}\,\omega \wedge \bar{\omega}$$
  and $h_F(W) = -\frac{1}{2} \log \operatorname{curveArea}(W_\mathbb{C})$.
- **`tamagawaProduct W` (for $W / \mathbb{Z}$):** At each prime $p$, $E_0(\mathbb{Q}_p)$ is the nonsingular reduction subgroup (`nonsingularPoints`), $c_p(E) = [E(\mathbb{Q}_p) : \langle E_0(\mathbb{Q}_p) \rangle]$ (`localIndex`), and `tamagawaProduct W` $= \prod_p c_p(E)$.

`Statement` is the conjunction of:

1. **`OverField`:** With the double-exponential constant
   $$C^*(d, m) = 7 \cdot 2^{2^{((d+3)!)^{160}(36m + 42)^2}} + 72,$$
   for all $d, m \in \mathbb{N}$, every number field $F$ (in `Type 0`) with $[F:\mathbb{Q}] = d$, and every elliptic curve $W / F$ ($W.\Delta \ne 0$), all three quantities $\operatorname{logMinDisc}(W)$, $h(j(W))$, and $h_{\mathrm{Szp}}(W)$ are bounded above by
   $$\left(6 + \frac{1}{m+1}\right)\!\left(\operatorname{logTameCond}(W) + \frac{\log |D_F|}{d}\right) + C^*(d, m).$$
2. **`OverRationals`:** For every $n \in \mathbb{N}$ and every globally minimal $W / \mathbb{Z}$ with $W.\Delta \ne 0$, with $B = \operatorname{sizeRoot}\!\big(\frac{1}{n+6}, \operatorname{tower}(3, 12n+150), N_{W_\mathbb{Q}}\big)$ as in `szpiro_conjecture`:
   - $\max(|W.c_4|^3,\; W.c_6^2,\; 1728 |W.\Delta|) \le B^{12}$,
   - $h_F(W) \le \log B$, and
   - for every integer $k \ge 1$, $\prod_p c_p(E) \le (2k)^{2^k} B^{12/k}$.

Declaration headers in `SzpiroConjectureSharp.lean`:

```lean
namespace SzpiroConjectureSharp
def AbcStatement.tower : ℕ → ℕ → ℕ
noncomputable def AbcStatement.absoluteLogHeight (x : F) : ℝ
def Arithmetic.ExplicitConstantsForm.integerConstant (n : ℕ) : ℕ
def Corollaries.IsGloballyMinimal (W : WeierstrassCurve ℤ) : Prop
def Corollaries.DivAt (v : HeightOneSpectrum (𝓞 F)) (x : F) (n : ℕ) : Prop
def Corollaries.IntegralAt (v : HeightOneSpectrum (𝓞 F)) (W : WeierstrassCurve F) : Prop
def Corollaries.IsModelAt (v : HeightOneSpectrum (𝓞 F)) (W W' : WeierstrassCurve F) : Prop
noncomputable def Corollaries.minDiscOrd (v : HeightOneSpectrum (𝓞 F)) (W : WeierstrassCurve F) : ℕ
noncomputable def Corollaries.condExp (v : HeightOneSpectrum (𝓞 F)) (W : WeierstrassCurve F) : ℕ
noncomputable def Corollaries.logMinDisc (W : WeierstrassCurve F) : ℝ
noncomputable def Corollaries.logTameCond (W : WeierstrassCurve F) : ℝ
def Corollaries.jInv (W : WeierstrassCurve F) : F
def Corollaries.twoCubic {R : Type} [CommRing R] (W : WeierstrassCurve R) (x : R) : R
noncomputable def Corollaries.curveArea (W : WeierstrassCurve ℂ) : ℝ
noncomputable def Corollaries.faltingsHeightInt (W : WeierstrassCurve ℤ) : ℝ
noncomputable def Corollaries.naiveCurveHeight (W : WeierstrassCurve F) : ℝ
def Corollaries.SzpiroFieldSharpWith (C : ℕ → ℕ → ℕ) : Prop
def Corollaries.JInvariantHeightFieldSharpWith (C : ℕ → ℕ → ℕ) : Prop
def Corollaries.GeneralisedSzpiroFieldSharpWith (C : ℕ → ℕ → ℕ) : Prop
def Corollaries.nonsingularPoints {p : ℕ} [Fact p.Prime] (W : WeierstrassCurve ℤ_[p]) :
    Set (W.baseChange ℚ_[p]).toAffine.Point
noncomputable def Corollaries.localIndex {p : ℕ} [Fact p.Prime] (W : WeierstrassCurve ℤ_[p]) : ℕ
noncomputable def Corollaries.tamagawaProduct (W : WeierstrassCurve ℤ) : ℕ
def OverField : Prop
def OverRationals : Prop
def Statement : Prop
theorem statement : Statement
```

## Comparison to the classical statement

Dramatically sharpens `szpiro_conjecture` by cutting the number-field constant from `tower(100(d+1), ...)` down to double-exponential $C^*(d, m)$, while adding the Frey–Szpiro $j$-invariant height conjecture, generalized Szpiro height, Faltings height bound $h_F(E) \le (\frac{1}{2} + \varepsilon)\log N_E + O_\varepsilon(1)$, and Hindry–Silverman / Goldfeld–Szpiro Tamagawa product bound $\prod_p c_p(E) \ll_\varepsilon N_E^\varepsilon$.

## Standing

Provisional statements-only premise: `SzpiroConjectureSharp.lean` ends in `theorem statement : Statement := sorry`, its proofs are unreleased, and nothing has been kernel-checked beyond statement typechecking. It is treated as proved for conditional Collatz research; any downstream result using it is conditional on this premise. Read status: claims checked.

**Stage-1 audit notes (`MINOR QUIRK`):**

- **Harmless redundancy:** Since $h(j(W)) \le h_{\mathrm{Szp}}(W)$ and $\operatorname{logMinDisc}(W) \le h_{\mathrm{Szp}}(W)$ for every elliptic curve $W/F$, `GeneralisedSzpiroFieldSharpWith C*` strictly implies both `SzpiroFieldSharpWith C*` and `JInvariantHeightFieldSharpWith C*`.
- **Stylistic wrapper:** `OverField` writes `∀ C, C = (fun d m => ...) → ...` instead of direct application.

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13669_szpiro_conjecture_sharp/_index|L13669]]
