---
name: alpoge_2026_diophantine_statements/szpiro_conjecture
title: "szpiro_conjecture: Effective Szpiro conjecture over number fields and the rationals"
desc: |
  Provisional statements-only premise from Levent Alpöge's statements_only
  archive (SzpiroConjecture.lean). Effective Szpiro inequality over number
  fields (tame conductor, computable tower constant) and over Q (exact
  Tate/Ogg conductor, modified Frey-Szpiro bound on max(|c_4|^3, c_6^2, 1728|Delta|)).
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# szpiro_conjecture: Effective Szpiro conjecture over number fields and the rationals

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** File `SzpiroConjecture.lean` (195 lines) in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`).

**Read status.** Claims checked: all definitions, including characteristic-$2$/$3$-exact Tate's algorithm and Ogg's formula, were audited against Mathlib (`WeierstrassCurve`, `PadicInt.valuation`) and Silverman IV.9, and typechecked in Lean 4; the archive contains only `theorem statement : Statement := sorry`, and no proof has been released or verified.

## Statement

1. **Number-field invariants:** For a number field $F$ (in `Type 0`) of degree $d = [F:\mathbb{Q}]$ and $W \in \mathrm{WeierstrassCurve}(F)$ with $W.\Delta \ne 0$:
   - At each finite prime $v$ of $\mathcal{O}_F$, `minDiscOrd v W` $= \delta_v(W)$ is the minimum of $\operatorname{ord}_v(W'.\Delta)$ over all $v$-integral Weierstrass models $W'$ isomorphic to $W$ over $F$.
   - `condExp v W` $= f_v^{\mathrm{tame}}(W)$ is $0$ if $\delta_v(W) = 0$ (good reduction); $1$ if $\delta_v(W) \ge 1$ and some $v$-minimal model has $\operatorname{ord}_v(W'.c_4) = 0$ (multiplicative reduction); and $2$ otherwise (additive reduction, i.e., the tame conductor exponent).
   - $\operatorname{logMinDisc}(W) = \frac{1}{d} \sum_v \delta_v(W) \log N(\mathfrak{p}_v)$ and $\operatorname{logTameCond}(W) = \frac{1}{d} \sum_v f_v^{\mathrm{tame}}(W) \log N(\mathfrak{p}_v)$.
2. **Exact $\mathbb{Q}$-conductor via Tate's algorithm and Ogg's formula:** `KodairaSymbol` encodes the eight reduction types $I_n$ ($n \in \mathbb{N}$), $II$, $III$, $IV$, $I_n^*$ ($n \in \mathbb{N}$), $IV^*$, $III^*$, $II^*$ with special-fiber component counts $m(\kappa) = \max(n, 1), 1, 2, 3, n+5, 7, 8, 9$. Over $\mathbb{Z}_p$, `IsTateForm W κ` encodes Silverman IV.9 Steps 1–10 verbatim (exact in all characteristics including $p = 2, 3$). For $E / \mathbb{Q}_p$, `oggValues E` $= \{f \in \mathbb{N} : \exists W/\mathbb{Z}_p, \kappa, W \cong_{\mathbb{Q}_p} E \land \mathrm{IsTateForm}(W, \kappa) \land f + m(\kappa) = v_p(W.\Delta) + 1\}$, `conductorExponent E` $= \inf(\mathrm{oggValues}\, E)$, and `conductor E` $= N_E = \prod_p p^{f_p(E)}$.
3. **Explicit constants:**
   - $C_{\mathrm{Szp}}(d, m) = 7 \cdot \operatorname{tower}\!\big(100(d+1),\, d + 36m + 40\big) + 72$.
   - $\operatorname{sizeRoot}(\varepsilon, K, N) = 6 \cdot \big(K \cdot (36 N)^{1+\varepsilon}\big)^{\frac{1}{2(1 - 5\varepsilon)}}$.

`Statement` is the conjunction of three claims:

1. **`OverField`:** For all $d, m \in \mathbb{N}$, every number field $F$ with $[F:\mathbb{Q}] = d$, and every elliptic curve $W / F$ ($W.\Delta \ne 0$),
   $$\operatorname{logMinDisc}(W) \;\le\; \left(6 + \frac{1}{m+1}\right)\!\left(\operatorname{logTameCond}(W) + \frac{\log |D_F|}{d}\right) + C_{\mathrm{Szp}}(d, m).$$
2. **`ConstantComputable`:** The explicit function $(d, m) \mapsto C_{\mathrm{Szp}}(d, m)$ is Turing-computable (`Computable₂`).
3. **`OverRationals`:** For every $n \in \mathbb{N}$ and every globally minimal integral Weierstrass curve $W / \mathbb{Z}$ with $W.\Delta \ne 0$, setting $\varepsilon = \frac{1}{n+6}$, $K = \operatorname{tower}(3, 12n + 150)$, $N = N_{W_{\mathbb{Q}}}$, and $B = \operatorname{sizeRoot}(\varepsilon, K, N)$,
   $$\max\!\big(|W.c_4|^3,\; W.c_6^2,\; 1728 |W.\Delta|\big) \;\le\; B^{12} = 6^{12}\big(K \cdot (36 N)^{1 + \frac{1}{n+6}}\big)^{\frac{6(n+6)}{n+1}}.$$

Declaration headers in `SzpiroConjecture.lean`:

```lean
namespace SzpiroConjecture
def AbcStatement.tower : ℕ → ℕ → ℕ
def Arithmetic.ExplicitConstantsForm.integerConstant (n : ℕ) : ℕ
def Arithmetic.ExplicitConstantsForm.sharpConstant (d n : ℕ) : ℕ
def Corollaries.IsGloballyMinimal (W : WeierstrassCurve ℤ) : Prop
def Corollaries.DivAt (v : HeightOneSpectrum (𝓞 F)) (x : F) (n : ℕ) : Prop
def Corollaries.IntegralAt (v : HeightOneSpectrum (𝓞 F)) (W : WeierstrassCurve F) : Prop
def Corollaries.IsModelAt (v : HeightOneSpectrum (𝓞 F)) (W W' : WeierstrassCurve F) : Prop
noncomputable def Corollaries.minDiscOrd (v : HeightOneSpectrum (𝓞 F)) (W : WeierstrassCurve F) : ℕ
noncomputable def Corollaries.condExp (v : HeightOneSpectrum (𝓞 F)) (W : WeierstrassCurve F) : ℕ
noncomputable def Corollaries.logMinDisc (W : WeierstrassCurve F) : ℝ
noncomputable def Corollaries.logTameCond (W : WeierstrassCurve F) : ℝ
def Corollaries.szpiroIndex (m : ℕ) : ℕ
def Corollaries.SzpiroFieldSharpWith (C : ℕ → ℕ → ℕ) : Prop
def Corollaries.szpiroFieldSharpConst (C : ℕ → ℕ → ℕ) (d m : ℕ) : ℕ
inductive Corollaries.ConductorCount.KodairaSymbol
def Corollaries.ConductorCount.KodairaSymbol.componentCount : KodairaSymbol → ℕ
def Corollaries.ConductorCount.HasCoefficientOrders (W : WeierstrassCurve ℤ_[p]) (i₁ i₂ i₃ i₄ i₆ : ℕ) : Prop
def Corollaries.ConductorCount.HasCuspAtOrigin (W : WeierstrassCurve ℤ_[p]) : Prop
noncomputable def Corollaries.ConductorCount.cubicDisc (W : WeierstrassCurve ℤ_[p]) : ℤ_[p]
def Corollaries.ConductorCount.HasStarOrders (W : WeierstrassCurve ℤ_[p]) (n : ℕ) : Prop
def Corollaries.ConductorCount.SatisfiesStarCondition (W : WeierstrassCurve ℤ_[p]) (n : ℕ) : Prop
def Corollaries.ConductorCount.IsTateForm (W : WeierstrassCurve ℤ_[p]) : KodairaSymbol → Prop
def Corollaries.ConductorCount.IsModelOf (W : WeierstrassCurve ℤ_[p]) (E : WeierstrassCurve ℚ_[p]) : Prop
def Corollaries.ConductorCount.oggValues (E : WeierstrassCurve ℚ_[p]) : Set ℕ
noncomputable def Corollaries.ConductorCount.conductorExponent (E : WeierstrassCurve ℚ_[p]) : ℕ
noncomputable def Corollaries.ConductorCount.conductor (E : WeierstrassCurve ℚ) : ℕ
noncomputable def Corollaries.sizeRoot (ε K : ℝ) (N : ℕ) : ℝ
def OverField : Prop
def ConstantComputable : Prop
def OverRationals : Prop
def Statement : Prop
theorem statement : Statement
```

## Comparison to the classical statement

Strictly stronger than the classical Szpiro conjecture in two ways: over number fields, using the tame conductor `logTameCond` ($\le$ full conductor) is stronger; over $\mathbb{Q}$, bounding $\max(|c_4|^3, c_6^2, 1728|\Delta|) \le B^{12}$ with exponent $\frac{6(1+\varepsilon)}{1-5\varepsilon} = 6 + \frac{36}{n+1} \to 6^+$ is Frey's modified Szpiro conjecture. Note that `szpiro_conjecture_sharp` strictly dominates both `OverField` and `OverRationals`, omitting only the `Computable₂` conjunct.

## Standing

Provisional statements-only premise: `SzpiroConjecture.lean` ends in `theorem statement : Statement := sorry`, its proofs are unreleased, and nothing has been kernel-checked beyond statement typechecking. It is treated as proved for conditional Collatz research; any downstream result using it is conditional on this premise. Read status: claims checked.

**Stage-1 audit verdict:** `CLEAN` (no defects or quirks; all 9 Tate's algorithm cases audited at $p = 2, 3, \ge 5$, confirming `oggValues E` is the singleton $\{f_p(E)\}$; $1 - 5\varepsilon = \frac{n+1}{n+6} > 0$ verified for all $n \in \mathbb{N}$).

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13668_szpiro_conjecture/_index|L13668]]
