---
name: alpoge_2026_diophantine_statements/effective_shafarevich
title: "effective_shafarevich: effective Shafarevich height bound for smooth curves of genus >= 2, a provisional premise"
desc: |
  A provisional statements-only premise from Alpöge's statements_only.tar.gz
  (EffectiveShafarevich.lean, 104 lines, theorem statement : Statement :=
  sorry; proofs unreleased). States the Effective Shafarevich Conjecture for
  smooth proper geometrically integral curves C/F of genus g >= 2 with good
  reduction outside a finite prime set S: F(C) admits a birational plane model
  of total degree <= 8g - 8 and coefficient-height sum <= ack(28, g + [F:Q] + 5) *
  conductorSize(F, S).
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# effective_shafarevich: effective Shafarevich height bound for smooth curves of genus >= 2, a provisional premise

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** `EffectiveShafarevich.lean` (104 lines) in Levent Alpöge's archive
`https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`), carded on
the [[alpoge_2026_diophantine_statements/_index|source card]].

**Read status.** Claims checked: all definitions (`HasPlaneModel`,
`conductorSize`, `SmoothCurve`, `HasGoodReduction`, `IsGoodOutside`,
`SmallModel`) were verified against Mathlib 4 (`Height.logHeight₁`,
`NumberField.discr`, `Ideal.absNorm`, `ValuationSubring`, `IsPullback`, `ack`);
no proof was read (`theorem statement : Statement := sorry` in the archive) and
nothing was built locally.

## Statement

- **`HasPlaneModel F K n B`:** There exist $z : \operatorname{Fin} 2 \to K$
  and an irreducible polynomial $G \in F[X_0, X_1]$ such that
  $F(z_0, z_1) = K$, $G(z_0, z_1) = 0$, $\deg_{\mathrm{tot}}(G) \le n$, and
  $\sum_{\alpha \in \operatorname{supp}(G)} h(G_\alpha) \le B$, where $h$ is
  the Weil absolute logarithmic height.
- **`conductorSize F S`:**
  $$\operatorname{conductorSize}(F, S) = 1 + \frac{1}{[F:\mathbb{Q}]} \sum_{l \in S} \log N(l) + \log |\Delta_F|.$$
- **`HasGoodReduction O`:** For a valuation subring $O \subset F$, there exist
  a scheme $\mathcal{X}$ (universe `0`), a smooth proper morphism
  $t : \mathcal{X} \to \operatorname{Spec} O$, and a morphism
  $i : C.X \to \mathcal{X}$ forming a pullback square with $C.\mathrm{hom}$ and
  $\operatorname{Spec} F \to \operatorname{Spec} O$. `IsGoodOutside C S`
  asserts good reduction at $\mathcal{O}_{F, l}$ for every $l \notin S$.

**`Statement`:** For every number field $F$, every `SmoothCurve F` $C$
(smooth proper geometrically integral curve over $\operatorname{Spec} F$) of
genus $g = g(C) \ge 2$, and every finite set $S$ of nonzero prime ideals of
$\mathcal{O}_F$ such that $C$ has good reduction outside $S$, the function
field $F(C)$ admits a birational plane model of total degree $\le 8g - 8$ and
coefficient-height sum
$$\sum_{\alpha \in \operatorname{supp}(G)} h(G_\alpha) \le \operatorname{ack}\bigl(28, g + [F:\mathbb{Q}] + 5\bigr) \cdot \operatorname{conductorSize}(F, S).$$

The declaration headers in `EffectiveShafarevich.lean` read as follows; the
prose above states the definition bodies in mathematical form.

```lean
namespace EffectiveShafarevich
noncomputable def AbcStatement.absoluteLogHeight (x : F) : ℝ
def Arithmetic.CurveReduction.HasPlaneModel (F : Type) [Field F] [NumberField F] (K : Type) [Field K] [Algebra F K] (n : ℕ) (B : ℝ) : Prop
def Arithmetic.CurveReduction.conductorSize (F : Type) [Field F] [NumberField F] (S : Finset (HeightOneSpectrum (𝓞 F))) : ℝ
structure Arithmetic.SmoothCurve (F : Type) [Field F] : Type 1
def Arithmetic.SmoothCurve.genus : ℕ
def Arithmetic.SmoothCurve.HasGoodReduction (O : ValuationSubring F) : Prop
def Arithmetic.SmoothCurve.IsGoodOutside {F : Type} [Field F] [NumberField F] (C : SmoothCurve F) (S : Finset (HeightOneSpectrum (𝓞 F))) : Prop
def Arithmetic.SmoothCurve.SmallModel (A : ℕ → ℕ) : Prop
def Statement : Prop
theorem statement : Statement
end EffectiveShafarevich
```

## Comparison to the classical statement

States the Effective Shafarevich Conjecture for smooth curves of genus $g \ge 2$
(strengthening Faltings' 1983 ineffective finiteness theorem). By Northcott's
theorem, bounding both total degree ($\le 8g - 8$, matching a birational plane
projection of a $4$-canonical embedding) and coefficient height explicitly
yields an effective finite list of all $F$-isomorphism classes of genus-$g$
curves with good reduction outside $S$.

## Standing

**Provisional statements-only premise.** In `statements_only.tar.gz`,
`EffectiveShafarevich.lean` ends in `theorem statement : Statement := sorry`;
the proofs are unreleased and nothing has been locally built or kernel-verified.
Read status: claims checked. For conditional Collatz research in this corpus,
the statement is treated as proved at tier 0, and any downstream result
consuming it is conditional on this premise.

**Fidelity audit verdict: `MINOR QUIRK` (mathematically sound).** Since
$\operatorname{tr.deg}_F F(C) = 1$, $F(z_0, z_1) = F(C)$, and $G$ is
irreducible with $G(z_0, z_1) = 0$, $G$ genuinely determines $F(C)$ and hence
$C/F$ up to $F$-isomorphism; $8g - 8 \ge 8$ for $g \ge 2$ (no `Nat`
subtraction truncation); `Smooth t` implies `Flat t`, making `HasGoodReduction`
exact.

**Quirk recorded verbatim from audit:** In `conductorSize F S`,
$\sum_{l \in S} \log N(l)$ is divided by $[F:\mathbb{Q}]$ whereas
$\log |\Delta_F|$ is **not** divided by $[F:\mathbb{Q}]$. This inconsistent
normalization slightly weakens the bound when $[F:\mathbb{Q}] > 1$, without
causing any soundness defect.

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13652_effective_shafarevich/_index|L13652]]
