---
name: alpoge_2026_diophantine_statements/height_conjecture
title: "height_conjecture: Faltings height conjecture for abelian varieties with sharp slope g/2, a provisional premise"
desc: |
  A provisional statements-only premise from Alpöge's statements_only.tar.gz
  (HeightConjecture.lean, 312 lines, theorem statement : Statement := sorry;
  proofs unreleased). States the Faltings Height Conjecture (generalized Szpiro
  conjecture) for abelian varieties A/K of dimension g with sharp leading slope
  g/2 + 1/(n+1) and additive constant ack(28, g + n + d + 5), together with
  Néron-model stability, semiabelian stability, SlopeSharp, and
  AllVarietiesOccurInFamilies.
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# height_conjecture: Faltings height conjecture for abelian varieties with sharp slope g/2, a provisional premise

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** `HeightConjecture.lean` (312 lines) in Levent Alpöge's archive
`https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`), carded on
the [[alpoge_2026_diophantine_statements/_index|source card]].

**Read status.** Claims checked: all definitions (`TopFormModel`, `archSqNorm`,
`AbelianVariety`, `HasGoodReductionAt`, `smoothMultipliers`, `SmoothModel`,
`DegreeBelow`, `stableHeight`, `IsSemiabelian`, `SlopeSharp`) were verified
against Mathlib 4 (`Complex.volume_preserving_equiv_pi`, `FractionalIdeal.absNorm`,
`IsGLB`, `IsPullback`, `ack`); no proof was read
(`theorem statement : Statement := sorry` in the archive) and nothing was built
locally.

## Statement

- **Abelian varieties & good reduction:** An `AbelianVariety F` is a proper,
  geometrically integral group scheme $A \to \operatorname{Spec} F$ of
  dimension $g = \operatorname{dim}(A)$. For $K \subset \overline{\mathbb{Q}}$
  and a nonzero prime $w$ of $\mathcal{O}_K$, `HasGoodReductionAt A w` is
  formalized via the Néron–Ogg–Shafarevich criterion (inertia at $w$ acts
  trivially on all $n$-torsion $A(\overline{\mathbb{Q}})[n]$ for $n \notin w$).
- **Top forms & stable Faltings height:** A `TopFormModel L K g` represents a
  nonzero top differential $\omega = c\, dz_1 \wedge \dots \wedge dz_g \in \Omega^g_{K/L}$
  on a finitely generated $L$-subalgebra $R \subset K$ with $\operatorname{Frac}(R) = K$.
  Its archimedean $L^2$-norm squared at $s : L \hookrightarrow \mathbb{C}$ is
  $$\|\omega\|_{L^2, s}^2 = \int_{A_s(\mathbb{C})} \left(\frac{i}{2}\right)^g (-1)^{g(g-1)/2} \omega \wedge \bar{\omega},$$
  and `m.Regular` asserts $0 < \|\omega\|_{L^2, s}^2 < \infty$ for all $s$.
  For a multiplier set $\mathfrak{a} \subset L'$, `DegreeBelow m 𝔞 H` asserts
  that $\mathfrak{a}$ is the underlying set of a nonzero fractional ideal $I$
  of $\mathcal{O}_{L'}$ satisfying
  $$-\left(\frac{\log N_{L'/\mathbb{Q}}(I)}{[L':\mathbb{Q}]} + \frac{1}{[L:\mathbb{Q}]} \sum_{s : L \hookrightarrow \mathbb{C}} \frac{1}{2} \log \|\omega\|_{L^2, s}^2\right) \le H.$$
  `bounds m` is the set of $H \in \mathbb{R}$ for which `DegreeBelow` holds for
  `smoothMultipliers` over all extensions $L'$ above some finite $L_1/K$, and
  `stableHeight m := sInf (bounds m)` is the stable Faltings height $h_F(A)$
  (with Faltings' $(i/2)^g$ normalization).

Set $C(g, n, d) = \operatorname{ack}(28, g + n + d + 5)$. `Statement` is the
conjunction of five propositions:

1. **`StableHeightWith C`:** For all $n \in \mathbb{N}$, every number field
   $K \subset \overline{\mathbb{Q}}$ of degree $d$, every abelian variety $A/K$
   of dimension $g$ with good reduction outside a finite prime set $S$, and
   every regular `TopFormModel` $m$ of $A$, `stableHeight m` is the genuine
   `IsGLB` of `bounds m` and satisfies
   $$h_F(A) \le \left(\frac{g}{2} + \frac{1}{n + 1}\right) \frac{\sum_{w \in S} \log N(w) + \log |\Delta_K|}{[K:\mathbb{Q}]} + \operatorname{ack}(28, g + n + d + 5).$$
2. **`StableNeronHeightWith C`:** Under the same hypotheses, there exists a
   finite extension $L_1/K$ such that over every finite $L'/L_1$ and base
   change $A'/L'$, every smooth model $\mathcal{N}/\mathcal{O}_{L'}$ that is
   either Néron (`IsNeron`) or proper (`IsProper`) satisfies `DegreeBelow` for
   `𝒩.multipliers` with the same upper bound.
3. **`DegreeIsStable`:** Whenever a base change $A'/L$ admits a smooth model
   $\mathcal{G}/\mathcal{O}_L$ with semiabelian reduction, every model
   $\mathcal{N}$ that is Néron or equal to $\mathcal{G}$ satisfies
   `DegreeBelow m (𝒩.multipliers ...) H ↔ stableHeight m ≤ H` for all $H \in \mathbb{R}$.
4. **`SlopeSharp`:** For every $K \subset \overline{\mathbb{Q}}$, every $g > 0$,
   every $a < g/2$, and every $C \in \mathbb{R}$, there exist an abelian
   variety $A/K$ of dimension $g$, a finite set $S$ of primes of $\mathcal{O}_K$
   outside which $A$ has good reduction, and a regular `TopFormModel` $m$ with
   $$a \cdot \frac{\sum_{w \in S} \log N(w) + \log |\Delta_K|}{[K:\mathbb{Q}]} + C < h_F(A).$$
5. **`AllVarietiesOccurInFamilies`:** Every abelian variety $A/K$ has good
   reduction outside some finite $S$ and admits a regular `TopFormModel` $m$
   such that every other `TopFormModel` $m'$ is regular iff
   $m'.\mathrm{formIn} = a \cdot m.\mathrm{formIn}$ for some $a \in K$.

The declaration headers in `HeightConjecture.lean` read as follows; the prose
above states the definition bodies in mathematical form.

```lean
namespace HeightConjecture
structure Arithmetic.AbelianHeights.TopFormModel (L K : Type) [Field L] [Field K] [Algebra L K] (g : ℕ)
def Arithmetic.AbelianHeights.TopFormModel.archSqNorm (s : L →+* ℂ) : ENNReal
def Arithmetic.AbelianHeights.TopFormModel.Regular : Prop
def Arithmetic.AbelianHeights.TopFormModel.formIn (L' K' : Type) ... : ⋀[K']^g Ω[K'⁄L']
structure Arithmetic.AbelianHeights.AbelianVariety (F : Type) [Field F]
def Arithmetic.AbelianHeights.AbelianVariety.dim (A : AbelianVariety F) : ℕ
def Arithmetic.AbelianHeights.AbelianVariety.IsInertiaAt (w : HeightOneSpectrum (𝓞 K)) (γ : AlgebraicClosure ℚ ≃ₐ[ℚ] AlgebraicClosure ℚ) : Prop
def Arithmetic.AbelianHeights.AbelianVariety.HasGoodReductionAt (A : AbelianVariety K) (w : HeightOneSpectrum (𝓞 K)) : Prop
def Arithmetic.AbelianHeights.IsCompositum ... : Prop
def Arithmetic.AbelianHeights.Neron.RegularOn (R : Set K) (ω : ⋀[K]^g Ω[K⁄L]) : Prop
def Arithmetic.AbelianHeights.Neron.IsSmoothPlace (O : Subalgebra (𝓞 L) K) : Prop
def Arithmetic.AbelianHeights.Neron.smoothMultipliers (R : Type) [CommRing R] [Algebra R L] (ω : ⋀[K]^g Ω[K⁄L]) : Set L
structure Arithmetic.AbelianHeights.Neron.SmoothModel (A : AbelianVariety L) (R : Type) [CommRing R] [Algebra R L]
def Arithmetic.AbelianHeights.Neron.SmoothModel.IsNeron : Prop
def Arithmetic.AbelianHeights.Neron.SmoothModel.multipliers {g : ℕ} (ω : ⋀[A.functionField]^g Ω[A.functionField⁄L]) : Set L
def Arithmetic.AbelianHeights.Neron.DegreeBelow ... : Prop
def Arithmetic.AbelianHeights.Neron.Eventually ... : Prop
def Arithmetic.AbelianHeights.Dual.ForAllVarieties ... : Prop
def Arithmetic.AbelianHeights.Dual.StableNeronHeightWith (C : ℕ → ℕ → ℕ → ℕ) : Prop
def Arithmetic.AbelianHeights.Dual.AllVarietiesOccurInFamilies : Prop
def Arithmetic.AbelianHeights.Semiabelian.IsSemiabelian (G : GroupScheme k) : Prop
def Arithmetic.AbelianHeights.Semiabelian.HasSemiabelianReduction (𝒩 : SmoothModel A R) : Prop
def Arithmetic.AbelianHeights.Semiabelian.bounds ... : Set ℝ
def Arithmetic.AbelianHeights.Semiabelian.stableHeight ... : ℝ
def Arithmetic.AbelianHeights.Semiabelian.DegreeIsStable : Prop
def Arithmetic.AbelianHeights.Semiabelian.StableHeightWith (C : ℕ → ℕ → ℕ → ℕ) : Prop
def Arithmetic.AbelianHeights.Semiabelian.SlopeSharp : Prop
def Statement : Prop
theorem statement : Statement
end HeightConjecture
```

## Comparison to the classical statement

States the Faltings Height Conjecture (generalized Szpiro Conjecture for
abelian varieties, conjectured by Frey / Szpiro / Ullmo / Vojta) with sharp
leading slope $g/2 + \varepsilon$, plus `SlopeSharp` proving $g/2$ cannot be
improved over any number field $K$. Faltings' $(i/2)^g$ archimedean volume
normalization differs from Deligne's $(i/(2\pi))^g$ by $\frac{g}{2}\log \pi$
(or $\frac{g}{2}\log(2\pi)$), absorbed into the additive constant
$\operatorname{ack}(28, g + n + d + 5)$.

## Standing

**Provisional statements-only premise.** In `statements_only.tar.gz`,
`HeightConjecture.lean` ends in `theorem statement : Statement := sorry`; the
proofs are unreleased and nothing has been locally built or kernel-verified.
Read status: claims checked. For conditional Collatz research in this corpus,
the statement is treated as proved at tier 0, and any downstream result
consuming it is conditional on this premise.

**Fidelity audit verdict: `CLEAN`.** All classic Lean traps are guarded:
`IsGLB (bounds m) (stableHeight m)` prevents `sInf ∅ = 0` junk values;
`m.Regular` enforces $0 < \|\omega\|_{L^2, s}^2 < \infty$; scaling
$\omega \mapsto \lambda \omega$ cancels identically in `DegreeBelow`;
`IsSemiabelian` uses a scheme-theoretic `IsPullback` kernel against a smooth
torus $T$; `g = 0` works cleanly. No quirks or defects were found.

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13659_height_conjecture/_index|L13659]]
