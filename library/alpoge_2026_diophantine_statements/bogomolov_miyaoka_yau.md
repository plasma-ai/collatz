---
name: alpoge_2026_diophantine_statements/bogomolov_miyaoka_yau
title: "bogomolov_miyaoka_yau: Effective arithmetic Bogomolov–Miyaoka–Yau inequalities"
desc: |
  Provisional statements-only premise from Levent Alpöge's statements_only
  archive (BogomolovMiyaokaYau.lean). Effective arithmetic Bogomolov-Miyaoka-Yau
  and orbifold Miyaoka-Yau-Tan inequalities for smooth curves of genus g >= 2
  over number fields, with Turing-computable constant A(g, d, n) and six
  structural consistency/non-vacuity conjuncts.
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# bogomolov_miyaoka_yau: Effective arithmetic Bogomolov–Miyaoka–Yau inequalities

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** File `BogomolovMiyaokaYau.lean` (331 lines) in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`).

**Read status.** Claims checked: all definitions and quantifiers were audited against Mathlib and typechecked in Lean 4; the archive contains only `theorem statement : Statement := sorry`, and no proof has been released or verified.

## Statement

Let a `SmoothCurve F` over a field $F$ be a smooth proper geometrically integral scheme $C \to \operatorname{Spec} F$ of relative dimension $1$, with function field $K = F(C)$ and genus $g(C) = \dim_F H^0(C, \Omega^1_{C/F})$.

- **Nodal models and dualizing sheaf:** An integral model $(\mathcal{X}, f, i)$ of $C/E$ over $\operatorname{Spec} R$ (`IsModel`) is a proper, flat, geometrically reduced morphism $f : \mathcal{X} \to \operatorname{Spec} R$ with generic fiber $C$, covered by affine complete-intersection charts carrying dualizing nodal derivations (`IsDualising ∧ IsNodal`, ruling out cusps and higher singularities in all characteristics). It is **stable** (`IsStable`) if $\omega_{\mathcal{X}/R}$ is ample.
- **Determinant Arakelov degree:** Over $\mathcal{O}_E$ ($E$ a number field), let $M_m = H^0(\mathcal{X}, \omega_{\mathcal{X}/\mathcal{O}_E}^{\otimes m})$. For a frame $\xi : \mathrm{Fin}\,n \to M_m$ ($\xi_j = s_j (dt)^{\otimes m}$ with $t \in K$ transcendental over $E$), `detDegree` $\widehat{\deg}_a(\xi) = \log(\mathrm{wedgeIndex}(\xi)) - \sum_{\sigma : E \hookrightarrow \mathbb{C}} \log W_{a,\sigma,m}$ uses the $L^{2/m}$ covolume $W_{a,\sigma,m}$ on $M_m \otimes_\sigma \mathbb{C}$ with measure $a \cdot \mathrm{vol}$ ($a = 2$ gives $|i\,dz \wedge d\bar z|$).
- **Nodes and local invariants:** Over $\mathcal{O}_F$, `nodeSum f` $= \sum_P \sum_{q \in \mathrm{Node}(f, P)} m_q \log N(P)$ sums node thicknesses $m_q$. At each finite place $l$ of $F$:
  - $\nu(C, l) = \inf\{\#\mathrm{Node}(f, \mathfrak{m}_l) : \text{nodal model over } \mathcal{O}_{F,l}\} \in \mathbb{N} \cup \{\infty\}$;
  - $\rho(g, s) = 3s$ if $3s \le g - 1$, and $2g - 2 - \frac{(g-1)^2}{3s}$ if $3s > g - 1$;
  - $\tau(C, l) = \inf\big(\{2g - 2\} \cup \{\rho(g, \sum_{q \in \mathrm{Node}(f, \mathfrak{m}_l)} 1/m_q) : \text{nodal model over } \mathcal{O}_{F,l}\}\big)$.

`Statement` is the conjunction of seven propositions:

1. **`ComputableBounds`:** There exists a Turing-computable function $A : \mathbb{N}^3 \to \mathbb{N}$ such that for all $g, d, n \in \mathbb{N}$ and $\varepsilon \in \mathbb{R}$ with $g \ge 2$ and $\varepsilon \ge \frac{1}{n+1}$, for every number field $F$ with $[F:\mathbb{Q}] \le d$, every smooth curve $C/F$ of genus $g$, every finite extension $E/F$ over which $C_E$ has a stable model $f : \mathcal{X} \to \operatorname{Spec} \mathcal{O}_E$, and any frames $\xi_1$ for $M_1$ and $\xi_2$ for $M_2$, setting $\kappa = (\widehat{\deg}_2(\xi_2) - \widehat{\deg}_2(\xi_1))/[E:F]$, $\delta = \mathrm{nodeSum}(f)/[E:F]$, $\Delta = \log|\Delta_F|$, and $N(l) = \log N(l)$, the bad locus $\{l : \nu(C, l) \ne 0\}$ is finite and:
   $$\kappa \le (2g - 2 + \varepsilon)\Delta + (1 + \varepsilon)\sum_l \min(2g - 2,\, 3\nu(C, l))\, N(l) + A(g, d, n),$$
   $$\delta \le (4g + 2 + \varepsilon)\Big(\Delta + \sum_{\nu(C, l) \ne 0} N(l)\Big) + A(g, d, n),$$
   $$\kappa \le (2g - 2 + \varepsilon)\Delta + \sum_{\nu(C, l) \ne 0} (\tau(C, l) + \varepsilon)\, N(l) + A(g, d, n),$$
   $$\delta \le (4g + 2 + \varepsilon)\Delta + \sum_{\nu(C, l) \ne 0} \Big(\frac{2g+1}{g-1}\,\tau(C, l) + \varepsilon\Big) N(l) + A(g, d, n).$$
2. **`SectionIdentities`:** Local dualizing generators, finite generation of `GlobalSections`, and spanning of $H^0(C, \omega_C^{\otimes m})$ over $E$.
3. **`DegreeIdentities`:** Frame existence, positive finite `wedgeIndex`/`wedgeNorm`, frame-independence of `detDegree`, and exact scaling $\widehat{\deg}_1(\xi') = \widehat{\deg}_a(\xi) + [E:\mathbb{Q}]\frac{nm}{2}\log a$.
4. **`NodeIdentities`:** Non-formally-smooth points are thick nodes, thicknesses are positive, unique, and uniformizer-independent, and total geometric nodes are finite.
5. **`RankEq`:** For $g(C) \ge 2$, $\operatorname{rank}_{\mathcal{O}_E} M_1 = g$ and $\operatorname{rank}_{\mathcal{O}_E} M_m = (2m-1)(g-1)$ for $m \ge 2$.
6. **`FibreIdentities`:** Equivalence of `IsModel` with proper, flat, generic fiber $C$, and geometric fibers smooth or étale-locally $xy = 0$.
7. **`GlobalModel`:** Existence of a smooth curve $C/\mathbb{Q}$ of genus $\ge 2$ admitting a stable model over $\operatorname{Spec}\mathbb{Z}$ (non-vacuity witness).

Declaration headers in `BogomolovMiyaokaYau.lean`:

```lean
namespace BogomolovMiyaokaYau
structure Arithmetic.SmoothCurve (F : Type) [Field F] : Type 1
def Arithmetic.SmoothCurve.genus {F : Type} [Field F] (C : SmoothCurve F) : ℕ
def Arithmetic.SmoothCurve.IsDualising {A B : Type} [CommRing A] [CommRing B] [Algebra A B] (δ : Derivation A B B) : Prop
def Arithmetic.SmoothCurve.IsNodal {A B : Type} [CommRing A] [CommRing B] [Algebra A B] (δ : Derivation A B B) : Prop
structure Arithmetic.Parshin.SchemeSetting.IsModel {E : Type} [Field E] (C : SmoothCurve E) {R : Type} [CommRing R] [Algebra R E] {𝒳 : Scheme.{0}} (f : 𝒳 ⟶ Spec (.of R)) (i : C.X ⟶ 𝒳) : Prop
def Arithmetic.Parshin.SchemeSetting.IsStable {E : Type} [Field E] (C : SmoothCurve E) {R : Type} [CommRing R] [Algebra R E] {𝒳 : Scheme.{0}} (f : 𝒳 ⟶ Spec (.of R)) (i : C.X ⟶ 𝒳) : Prop
def Arithmetic.Parshin.SchemeSetting.GlobalSections {E : Type} [Field E] (C : SmoothCurve E) [NumberField E] {𝒳 : Scheme.{0}} (f : 𝒳 ⟶ Spec (.of (𝓞 E))) (i : C.X ⟶ 𝒳) (m : ℕ) : Submodule (𝓞 E) (⨂[C.field]^m Ω[C.field⁄E])
def Arithmetic.Parshin.SchemeSetting.detDegree ... : ℝ
def Arithmetic.Parshin.SchemeSetting.nu {F : Type} [Field F] [NumberField F] (C : SmoothCurve F) (l : IsDedekindDomain.HeightOneSpectrum (𝓞 F)) : ℕ∞
def Arithmetic.Parshin.SchemeSetting.rho (g : ℕ) (s : ℝ) : ℝ
def Arithmetic.Parshin.SchemeSetting.tau {F : Type} [Field F] [NumberField F] (C : SmoothCurve F) (l : IsDedekindDomain.HeightOneSpectrum (𝓞 F)) : ℝ
def Arithmetic.Parshin.SchemeSetting.nodeSum {F : Type} [Field F] [NumberField F] {𝒳 : Scheme.{0}} (f : 𝒳 ⟶ Spec (.of (𝓞 F))) : ℝ
def Arithmetic.Parshin.SchemeSetting.BoundsWith (g d : ℕ) (ε A : ℝ) : Prop
def Arithmetic.Parshin.SchemeSetting.ComputableBounds : Prop
def Arithmetic.Parshin.SchemeSetting.SectionIdentities : Prop
def Arithmetic.Parshin.SchemeSetting.DegreeIdentities : Prop
def Arithmetic.Parshin.SchemeSetting.NodeIdentities : Prop
def Arithmetic.Parshin.SchemeSetting.RankEq : Prop
def Arithmetic.Parshin.SchemeSetting.FibreIdentities : Prop
def Arithmetic.Parshin.SchemeSetting.GlobalModel : Prop
def Statement : Prop
theorem statement : Statement
```

## Comparison to the classical statement

Matches Parshin's arithmetic Bogomolov–Miyaoka–Yau conjecture (Parshin 1988; Moret-Bailly 1990) and sharpens it to the base-change-optimized orbifold Miyaoka–Yau–Tan inequality via the exact piecewise $C^1$ function $\rho(g, s)$ and Cornalba–Harris/Xiao's slope $(2g+1)/(g-1)$. Uses Mumford's identity $\kappa_1 = \lambda_2 - \lambda_1$ with $L^1$ and $L^2$ covolumes (equivalent to Arakelov $\omega^2$ up to $O_g(\log\log)$ absorbed into $\varepsilon, A$). `ComputableBounds` asserts Turing computability of $A(g, d, n)$ without a closed-form tower or Ackermann bound.

## Standing

Provisional statements-only premise: `BogomolovMiyaokaYau.lean` ends in `theorem statement : Statement := sorry`, its proofs are unreleased, and nothing has been kernel-checked beyond statement typechecking. It is treated as proved for conditional Collatz research; any downstream result using it is conditional on this premise. Read status: claims checked.

**Stage-1 audit verdict:** `CLEAN` (no defects or quirks; `IsDualising ∧ IsNodal` verified in char 2, real division verified in all four inequalities and `rho`, and `GlobalModel` is non-vacuous).

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13640_bogomolov_miyaoka_yau/_index|L13640]]
