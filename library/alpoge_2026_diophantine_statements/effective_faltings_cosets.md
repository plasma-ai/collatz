---
name: alpoge_2026_diophantine_statements/effective_faltings_cosets
title: "effective_faltings_cosets: Effective semi-abelian Vojta/Faltings bounds and coset decompositions"
desc: |
  Provisional statements-only premise from Levent Alpöge's statements_only
  archive (EffectiveFaltingsCosets.lean). Effective integral-point height
  bounds off cosets (CosetsUniform, <= ack 16), explicit coset decomposition
  with height-bounded basepoints (CosetListWith, <= ack 18), and
  single-exponential coset-defining degree bounds (g + 2)^(2(g + 2)^2) for abelian
  and semi-abelian varieties (including tori G_m^d).
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# effective_faltings_cosets: Effective semi-abelian Vojta/Faltings bounds and coset decompositions

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** File `EffectiveFaltingsCosets.lean` (433 lines) in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`).

**Read status.** Claims checked: all definitions (including the `LogForms` simple-pole exclusion of $\mathbb{G}_a$ and `vojtaConst` Ackermann levels) were audited against Mathlib and typechecked in Lean 4; the archive contains only `theorem statement : Statement := sorry`, and no proof has been released or verified.

## Statement

- **Logarithmic cotangent / semi-abelian framework (`LogForms` & `GroupLaw`):** Given homogeneous equations $\rho : \iota \to k[X_0, \dots, X_r]$ and boundary-pole sets $\Lambda$, a `LogForms ρ` specifies $\omega.g$ closed, spanning global $1$-forms on the interior having at most simple (logarithmic) poles along the boundary. A `GroupLaw` equips the interior with an `AddCommGroup` structure with polynomial difference laws leaving every $\omega_a$ translation-invariant. Simple poles admit all semi-abelian varieties (abelian varieties and tori $\mathbb{G}_m^d$) while excluding $\mathbb{G}_a$. `ω.boundaryCount z` sums $\log N(v)$ over finite places $v$ where $z \bmod v$ hits the boundary.
- **Explicit constant `vojtaConst`:** Built from doubly-exponential `auxiliaryConstant m = 2^{2^{100000 m + 100000}}` composed into `baseBound`, then iterated 7 times under `jump G b := G^[G^[99] b] b`.

`Statement` is the conjunction `ExplicitWith vojtaConst ∧ AckermannBounds ∧ CutOutInWeight`:

1. **`ExplicitWith vojtaConst`:**
   - For all $j \in \mathbb{N}$, `jump^[j] vojtaConst` is `Computable` and satisfies `jump^[j] vojtaConst b ≤ ack (12 + j) (b + 5)`.
   - `AbelianSetting.AdditionLawsExist` and `AbelianSetting.OffCosetsWith` at $a = \mathrm{jump}^{[5]}(\mathrm{vojtaConst})$ ($\le \operatorname{ack}(17, \cdot + 5)$).
   - **`CosetsUniform`** at $A = \mathrm{jump}^{[4]}(\mathrm{vojtaConst})$ ($\le \operatorname{ack}(16, \cdot + 5)$): for every $g$, number field $F$, `ρ`, `ω : LogForms ρ`, `G : ω.GroupLaw` (`Spanning`, `Closed`), homogeneous `σ` with $|\iota| + |\iota'| + r + \omega.M + \omega.g \le g$ and $\deg \rho_i, \deg \sigma_i \le g$, and every $P \in G(\bar F)$ with $F$-coordinates $z$ on $V(\sigma)$: either there exists an infinite subgroup $H \le G(\bar F)$ with $P + H \subseteq V(\sigma)$, or
     $$\log H_F(z) \le A(g)\!\left(\omega.\mathrm{boundaryCount}(z) + \sum \mathrm{coeffHeight}(\rho) + \sum \mathrm{coeffHeight}(\sigma) + \sum \mathrm{coeffHeight}(\omega.c)\right) + A(g + [F:\mathbb{Q}])\big(1 + \log|\Delta_F|\big).$$
   - **`CosetListWith`** at $A = \mathrm{jump}^{[6]}(\mathrm{vojtaConst})$ ($\le \operatorname{ack}(18, \cdot + 5)$): given sized data and an irreducible generic point, every $P \in V(\sigma)$ with $F$-coordinates $z$ lies in a coset $Q + H \subseteq V(\sigma)$ of a connected algebraic subgroup $H$ of complexity `SizedSubgroup (A g) H` with basepoint $Q$ defined over an extension $F'/F$ of degree $[F':F] \le A(g)$ and coordinates $y$ satisfying $\log H_{F'}(y) \le A(g)\,\omega.\mathrm{boundaryCount}(z) + A(g + [F:\mathbb{Q}])(1 + \log|\Delta_F|)$.
2. **`AckermannBounds`:** `OffCosetsWith` at $\operatorname{ack}(17, \cdot + 5)$ and `CosetListWith` at $\operatorname{ack}(18, \cdot + 5)$.
3. **`CutOutInWeight` (`OffCutCosetsWith`):** Same as `OffCosetsWith` at $\operatorname{ack}(17, \cdot + 5)$, additionally guaranteeing that when $P \cdot H \subseteq X$ is an infinite coset, both $H$ and $P \cdot H$ are cut out over $\overline{\mathbb{Q}}$ by homogeneous polynomials of single-exponential degree at most $(g + 2)^{2(g + 2)^2}$.

Declaration headers in `EffectiveFaltingsCosets.lean`:

```lean
namespace EffectiveFaltingsCosets
def Arithmetic.VojtaInequality.EffectiveForm.jump (G : ℕ → ℕ) (b : ℕ) : ℕ
structure Corollaries.LogCotangent.LogForms {k : Type} [Field k] {r : ℕ} {ι : Type} (ρ : ι → MvPolynomial (Fin (r + 1)) k)
structure Corollaries.LogCotangent.LogForms.GroupLaw {k : Type} [Field k] {r : ℕ} {ι : Type} {ρ : ι → MvPolynomial (Fin (r + 1)) k} (ω : LogForms ρ)
def Corollaries.LogCotangent.LogForms.boundaryCount ... : ℝ
def Corollaries.LogCotangent.LogForms.GroupLaw.SizedSubgroup ... : Prop
def Corollaries.LogCotangent.CosetListWith (A : ℕ → ℕ) (B : ℕ → ℕ → ℕ) : Prop
def Corollaries.LogCotangent.CosetsUniform (A : ℕ → ℕ) (B : ℕ → ℕ → ℕ) : Prop
def Arithmetic.VojtaEffective.vojtaConst : ℕ → ℕ
def AbelianSetting.AbelianVariety.Charts.IsCutOut ... : Prop
def AbelianSetting.OffCutCosetsWith (a : ℕ → ℕ) (B : ℕ → ℕ → ℕ) (e : ℕ → ℕ) : Prop
def ExplicitWith (V : ℕ → ℕ) : Prop
def AckermannBounds : Prop
def CutOutInWeight : Prop
def Statement : Prop
theorem statement : Statement
```

## Comparison to the classical statement

Effective, quantitative, uniform version of Vojta's integral-point theorem for semi-abelian varieties (Vojta 1996/1999; Faltings 1991/1994), adding explicit height bounds off cosets (`CosetsUniform`), explicit finite-degree coset decomposition with height-bounded basepoints (`CosetListWith`), and explicit single-exponential coset-defining degree bounds $(g+2)^{2(g+2)^2}$ (`OffCutCosetsWith`).

## Standing

Provisional statements-only premise: `EffectiveFaltingsCosets.lean` ends in `theorem statement : Statement := sorry`, its proofs are unreleased, and nothing has been kernel-checked beyond statement typechecking. It is treated as proved for conditional Collatz research; any downstream result using it is conditional on this premise. Read status: claims checked.

**Stage-1 audit verdict:** `CLEAN` (no defects or quirks; $\mathbb{G}_a$ mathematically excluded by simple-pole gluing; `boundaryCount` always has finite support on interior points; Ackermann levels `ack 12 + j` verified).

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13647_effective_faltings_cosets/_index|L13647]]
