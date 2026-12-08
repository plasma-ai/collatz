---
name: alpoge_2026_diophantine_statements/sharp_mordell_conjecture
title: "sharp_mordell_conjecture: Vojta's sharp Mordell and psi-class height inequality with slope 1 + eps, a provisional premise"
desc: |
  A provisional statements-only premise from Alpöge's statements_only.tar.gz
  (SharpMordellConjecture.lean, 787 lines, theorem statement : Statement :=
  sorry; proofs unreleased). States Vojta's Sharp Mordell Conjecture /
  Arakelov-Vojta psi-class discriminant-height inequality across 8 packages
  with sharp leading slope 1 + eps and explicit Ackermann constants ack(16,
  s + 5) (genus 0, including sharp ABC over number fields via LineHeightWith 3)
  and ack(19, s + 5) (genus >= 1).
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# sharp_mordell_conjecture: Vojta's sharp Mordell and psi-class height inequality with slope 1 + eps, a provisional premise

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** `SharpMordellConjecture.lean` (787 lines) in Levent Alpöge's archive
`https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`), carded on
the [[alpoge_2026_diophantine_statements/_index|source card]].

**Read status.** Claims checked: all 787 lines (four equivalent height models:
embedded adelic discs, $L^{2/m}$-pluricanonical forms, projective difference
height on $\mathbb{P}^1$, and Weil heights of $\omega_{X/T}(Z)$ on compactified
nodal curve families) were verified against Mathlib 4 (`Height.logHeight`,
`HahnSeries.order`, `IsGLB`, `FormallyUnramified`, `ack`); no proof was read
(`theorem statement : Statement := sorry` in the archive) and nothing was built
locally.

## Statement

- **Pointed marked curves (`Pair F`):** A smooth proper geometrically integral
  curve $C/F$ of genus $g$, a rational point $x \in C(F)$, and a finite set
  $\Delta \subset C$ of closed points disjoint from $x$, of total degree
  $m = \deg(\Delta) = \sum_{y \in \Delta} [\kappa(y) : F]$ (total marked
  points $n = m + 1$; $\omega_C(\Delta)$ is ample iff $2g + m > 2 \iff 2\gamma + n > 3$).
- **Bad reduction & conductor:** $P$ has good étale reduction at $l$
  (`HasEtaleReduction`) if there exist a smooth proper model
  $\mathcal{X}/\mathcal{O}_{F, l}$ of $C$ and a closed subscheme
  $Z \hookrightarrow \mathcal{X}$ étale over $\mathcal{O}_{F, l}$ pulling back
  to $\{x\} \cup \Delta$ on the generic fiber. With $P.\mathrm{bad}$ the set
  of primes failing this, define
  $$P.\mathrm{conductor} = \frac{1}{[F:\mathbb{Q}]}\left(\sum_{l \in P.\mathrm{bad}} \log N(l) + \log |\Delta_F|\right),$$
  and $\operatorname{bound}(S, a, b, B) = a \sum_{l \in S} \log N(l) + b \log |\Delta_F| + B$.
- **Embedded-disc / difference height (`Pair.DiscLe` and `discHeight`):**
  For $g = 0$ ($C \cong \mathbb{P}^1_F$ with coordinate $u$ having pole at
  $x = \infty$ and monic $f$ cutting out $\Delta$ with roots $\alpha_1, \dots, \alpha_m \in E$),
  `diffHeight α` is the relative projective log height of $(\alpha_i - \alpha_j)_{i, j}$
  and `Pair.DiscLe P h` requires $\operatorname{diffHeight}(\alpha) \le [E:\mathbb{Q}] h$.
  For $g > 0$, `Pair.DiscLe P h` bounds the adelic disc height at $x$ avoiding
  $\Delta$ across every local Laurent expansion $j : F(C) \hookrightarrow F((X))$.
  Set `discHeight F P := sInf {h | P.DiscLe h}`.
- **Nodal families & $\psi$-class Weil heights (`WeilFamily`, `IsHeightOfPsi`):**
  A `WeilFamily` is a proper geometrically connected nodal curve family
  $\pi : X \to T$ over a proper $\mathbb{Q}$-scheme $T$ with étale marked
  subscheme $Z \hookrightarrow X$, relatively ample log-canonical bundle
  $\omega_{X/T}(Z)$, and a projective presentation of $\omega_{X/T}(Z)^{\otimes k}$
  ($k > 0$), assigning each split pair $P$ the normalized Weil height
  $w = (\operatorname{logHeight}(a) - \operatorname{logHeight}(b)) / (k [E:\mathbb{Q}])$
  at $x$. `IsHeightOfPsi γ n h` means $h$ agrees up to $O_\Phi(1)$ with every
  `WeilFamily` height on pairs of genus $\gamma$ and $\deg \Delta = n - 1$.

Define `jump G b = G^[G^[99] b] b` and
`nestedBound k = jump^[k] (fun b => ack (4 * b + 21) (b + 5))`. `Statement` is
the conjunction of 8 packages:

1. **`ExplicitInequalities`:**
   - `SharpMordellExplicit (fun s => ack 19 (s + 5))`: For all $\gamma, n \in \mathbb{N}$
     with $n \ge 1$ and $2\gamma + n > 3$, `IsHeightOfPsi γ n discHeight` holds,
     and for all $r, s \in \mathbb{N}$ and $\varepsilon \in \mathbb{R}$ with
     $r \le s$, $\gamma + n \le s + 1$, and $\varepsilon(s + 1) \ge 1$, every
     number field $F$ with $[F:\mathbb{Q}] \le r$ and every `Pair F` $P$ with
     $g(P.C) = \gamma$ and $\deg(P.\Delta) = n - 1$ satisfies
     $$\operatorname{discHeight}(F, P) \le (1 + \varepsilon)\, P.\mathrm{conductor} + \operatorname{ack}(19, s + 5).$$
   - `SharpMordellAllWith (fun s => ack 19 (s + 5))`: For every $\psi$-height
     $h$ (`IsHeightOfPsi γ n h`), there exists $c \in \mathbb{R}$ such that for
     all $s$, $[F:\mathbb{Q}] \le s$, $\gamma + n \le s + 1$,
     $$h(F, P) \le \left(1 + \frac{1}{s + 1}\right) P.\mathrm{conductor} + \operatorname{ack}(19, s + 5) + c.$$
2. **`SharpInequality`:** `PsiExists` (existence and $O_{\gamma, n}(1)$-uniqueness
   of $\psi$-heights for $n \ge 1, 2\gamma + n > 3$), `SharpMordellAll`
   (qualitative $(1 + \varepsilon)$ bound for all $\varepsilon > 0$), and
   `FiniteBad` (finiteness of $P.\mathrm{bad}$).
3. **`Comparisons`:** `Complete`, `Comparable`, `PsiOfOne`, and
   `SharpMordellAllWith (nestedBound 24)`.
4. **`ExplicitConstantsForm`:** `DiscIsPsi`, `SharpMordellDisc (nestedBound 24)`,
   `DiscsOfWeil`, and `Least` (`IsGLB {h | P.DiscLe h} (discHeight F P)` for
   all $2g + \deg\Delta > 2$).
5. **`AckermannBounds`:** `SharpMordellWith (ack 19)`, `DiscMordell (ack 19)`
   (including $\mathcal{M}_{1, 1}$), `HeightAckermannBounds` (including
   `LineHeightWith n s` with constant `ack 16 (s + 5)` for $g = 0$ and
   `DiscHeightAt`/`HeightWith`/`PairHeightAt`/`PoleHeightAt` with `ack 19 (s + 5)`
   for $g > 0$), `CanonicalAckermannBounds` (`ack 19`), and
   `DivisorAckermannBounds` (`ack 16` for $g = 0, n \ge 2$ and `ack 19` for $g > 0$).
6. **`AuxiliaryInequalities`:** `WeilOfDiscs`, `PsiFibre`, and `SharpMordell`.
7. **`Families`:** `PointedHeight g n` ($2g + n > 2$), `DivisorForms`
   (`nestedBound 24`/`23`), and `SplittingProperties`.
8. **`Rings`:** `PointHeightDiagonal` (`nestedBound 22`, computable) and
   `PairHeightDiagonal` (`nestedBound 23`, computable) in purely algebraic
   Laurent-series form.

The key declaration headers in `SharpMordellConjecture.lean` read as follows;
the prose above states the definition bodies in mathematical form.

```lean
namespace SharpMordellConjecture
def Arithmetic.VojtaInequality.EffectiveForm.jump (G : ℕ → ℕ) (b : ℕ) : ℕ
def Arithmetic.MilnorWood.diffHeight {d : ℕ} (y : Fin d → F) : ℝ
structure Arithmetic.SmoothCurve (F : Type) [Field F] : Type 1
structure Arithmetic.SmoothCurve.Pair (F : Type) [Field F] : Type 1
def Arithmetic.SmoothCurve.Pair.conductor ... : ℝ
def Arithmetic.SmoothCurve.LineHeightWith ... : Prop
structure Arithmetic.SmoothCurve.WeilFamily : Type 1
def Arithmetic.SmoothCurve.IsHeightOfPsi (γ n : ℕ) (h : PairFunction) : Prop
def Arithmetic.SmoothCurve.discHeight : PairFunction
def Arithmetic.SmoothCurve.SharpMordellExplicit (G : ℕ → ℕ) : Prop
def ExplicitInequalities : Prop
def SharpInequality : Prop
def Comparisons : Prop
def ExplicitConstantsForm : Prop
def AckermannBounds : Prop
def AuxiliaryInequalities : Prop
def Families : Prop
def Rings : Prop
def Statement : Prop
theorem statement : Statement
end SharpMordellConjecture
```

## Comparison to the classical statement

States Vojta's Sharp Mordell Conjecture (Arakelov–Vojta discriminant-height
inequality $h_\psi(C; x, \Delta) \le (1 + \varepsilon)\operatorname{cond}(C; x, \Delta) + O(1)$
on $\overline{\mathcal{M}}_{g, n}$) with explicit Ackermann constants `ack 16`
($g = 0$) and `ack 19` ($g \ge 1$). At $\gamma = 0, n = 4$ ($m = 3$, via
`LineHeightWith 3 s`), it yields explicit sharp $(1 + \frac{1}{s+1})$ ABC over
every number field of degree $\le s$ with additive constant `ack(16, s + 5)`;
at $\gamma \ge 2, n = 1$ ($\Delta = \emptyset$), it gives Vojta's sharp
canonical-height bound on rational points of curves of genus $\ge 2$.

## Standing

**Provisional statements-only premise.** In `statements_only.tar.gz`,
`SharpMordellConjecture.lean` ends in `theorem statement : Statement := sorry`;
the proofs are unreleased and nothing has been locally built or kernel-verified.
Read status: claims checked. For conditional Collatz research in this corpus,
the statement is treated as proved at tier 0, and any downstream result
consuming it is conditional on this premise.

**Fidelity audit verdict: `CLEAN`.** All sign conventions
(`logHeight a - logHeight b` gives $+k \cdot h_{\omega(Z)}(x)$), degree
scalings, `0 < g` guards on `IsDisc`/`IsDivisorDisc`, `FiniteBad` guards on
`∑ᶠ`, `Least` (`IsGLB`) guards on `sInf`, and nodal `FormallyUnramified`
distinction from cusps were verified. Harmless minor observations (not defects):
`DivisorForms` and `DivisorAckermannBounds` allow `g = 0, n = 2` (vacuous) and
`LineHeightWith n s` allows `n ≤ 2` (trivial $0 \le \mathrm{bound}$); all main
statements enforce $2\gamma + n > 3$ ($2g + m > 2$), and `DiscMordell`
additionally covers $\mathcal{M}_{1, 1}$.

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13665_sharp_mordell_conjecture/_index|L13665]]
