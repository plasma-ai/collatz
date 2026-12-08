---
name: alpoge_2026_diophantine_statements/vojta_conjecture
title: "vojta_conjecture: Effective 1-truncated Vojta conjecture with elementary tower bounds"
desc: |
  Provisional statements-only premise from Levent Alpöge's statements_only
  archive (VojtaConjecture.lean). Effective 1-truncated Vojta conjecture for
  smooth proper varieties with reduced normal-crossings boundary and big
  divisor, giving elementary tower-5 / tower-3 constants (no Ackermann
  functions), sharp coefficient 1 on d(F) for bounded degree, and an
  all-degree inequality with a single F-independent exceptional locus.
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# vojta_conjecture: Effective 1-truncated Vojta conjecture with elementary tower bounds

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** File `VojtaConjecture.lean` (390 lines) in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`).

**Read status.** Claims checked: all definitions (including Weil functions, reduced normal-crossings divisors, and normalized heights/truncated counting functions) were audited against Mathlib and typechecked in Lean 4; the archive contains only `theorem statement : Statement := sorry`, and no proof has been released or verified.

## Statement

- **Towers and constants:** $\operatorname{tower}(0, x) = x$, $\operatorname{tower}(h+1, x) = 2^{\operatorname{tower}(h, x)}$.
  $$G(b) = \mathrm{fiveExponentials}(b) = \operatorname{tower}\!\left(5,\, 10^{16}(b+1)^5\right),$$
  $$T(b, j) = \mathrm{threeFold}(b, j) = \operatorname{tower}\!\left(3,\, (j+2)^{2^{2 \cdot 10^{15}(b+1)^5}}\right).$$
- **Varieties, divisors, and normalized heights:** A `Variety k` is an integral, proper, smooth scheme $V \to \operatorname{Spec} k$. A triple $(K, D, A)$ of Cartier divisors satisfies `K.IsCanonical` ($K = \operatorname{div}(\omega)$ for a nonzero top form $\omega$), `D.IsNormalCrossings` (effective reduced normal crossings), and `A.IsBig` ($\dim_k H^0(V, mA) \ge c\, m^{\dim V}$ for arbitrarily large $m$). Given Weil functions $l_K, l_D, l_A$ for $K, D, A$, finite place set $S \subset \mathrm{Place}(k)$, and $P \in V(F)$:
  $$h_D(P) = \frac{1}{[F:\mathbb{Q}]} \sum_w l_D(F, P, w), \qquad N^{(1)}_S(D, P) = \frac{1}{[F:\mathbb{Q}]} \sum_{w \nmid S} \min\big(l_D(F, P, w),\, w.\mathrm{logNorm}\big),$$
  $$d(F) = \frac{\log|\Delta_F|}{[F:\mathbb{Q}]}, \qquad \mathrm{weilTerm}(S, \varepsilon, N) = (8 + \varepsilon)\log N + 2\Big(\log 2 + \sum_{v \in S} v.\mathrm{logNorm}\Big).$$

`Statement` is the conjunction `vojtaExplicit ∧ vojtaBothDegrees`:

1. **`vojtaExplicit` (`VojtaExplicitWith fiveExponentials threeFold`):** For every number field $k$, every `V : Variety k`, and every $(K, D, A)$ with `K.IsCanonical`, `D.IsNormalCrossings`, and `A.IsBig`:
   - There exist $g \in \mathbb{N}$ and explicit atlas/divisor data `Δ : Data K D A g`.
   - For every `Δ : Data K D A g`, every $e \in \mathbb{N}$ yields a closed proper exceptional set `Δ.exceptional e ⊂neq V.X`; every $\varepsilon > 0$ and Weil functions $l_K, l_D, l_A$ admit a modulus $N \in \mathbb{N}^+$ satisfying `Δ.IsModulus (G g) ε lK lD lA N`; and for every finite $S \subset \mathrm{Place}(k)$, every number field $F/k$, and every $P \in V(F)$ with $P.\mathrm{pt} \notin \Delta.\mathrm{exceptional}(\max(G(g), B))$:
     - **(Bounded degree):** If $[F:k] \le r$ and $B = T(g + r[k:\mathbb{Q}],\, \lfloor \varepsilon^{-1} \rfloor)$, then
       $$h_K(P) + h_D(P) \le N^{(1)}_S(D, P) + \varepsilon\, h_A(P) + d(F) + B + \mathrm{weilTerm}(S, \varepsilon, N).$$
     - **(All degrees simultaneously):** If $B = T(g,\, \lfloor \varepsilon^{-1} \rfloor)$ (independent of $F$), then
       $$h_K(P) + h_D(P) \le N^{(1)}_S(D, P) + \varepsilon\, h_A(P) + 2^B\big(B + \mathrm{weilTerm}(S, \varepsilon, N)\big)\big(\log(2[F:\mathbb{Q}])\big)^B \big(1 + d(F)\big).$$
2. **`vojtaBothDegrees`:** Qualitative (existential proper closed $Z$ and constant $C$) form of both the bounded-degree inequality (coefficient `1` on $d(F)$, $Z$ depending on $r$) and the all-degree inequality (single $Z$ and $B$ independent of $F$, error $C(\log(2[F:\mathbb{Q}]))^B (1 + d(F))$).

Declaration headers in `VojtaConjecture.lean`:

```lean
namespace VojtaConjecture
def AbcStatement.tower : ℕ → ℕ → ℕ
abbrev Arithmetic.CompleteVarieties.Place (F : Type) [Field F] [NumberField F] : Type
def Arithmetic.CompleteVarieties.HasNormalCrossings {A : Type} [CommRing A] [IsLocalRing A] (h : A) : Prop
structure Arithmetic.CompleteVarieties.Variety (k : Type) [Field k] : Type 1
structure Arithmetic.CompleteVarieties.Variety.Divisor {k : Type} [Field k] (V : Variety k)
def Arithmetic.CompleteVarieties.Variety.Divisor.IsBig {k : Type} [Field k] {V : Variety k} (D : V.Divisor) : Prop
def Arithmetic.CompleteVarieties.Variety.Divisor.IsCanonical {k : Type} [Field k] {V : Variety k} (D : V.Divisor) : Prop
def Arithmetic.CompleteVarieties.Variety.Divisor.IsNormalCrossings {k : Type} [Field k] {V : Variety k} (D : V.Divisor) : Prop
def Arithmetic.CompleteVarieties.Variety.Divisor.IsWeilFunction {k : Type} [Field k] {V : Variety k} (D : V.Divisor) (l : V.LocalHeight) : Prop
def Arithmetic.CompleteVarieties.Variety.LocalHeight.height ... : ℝ
def Arithmetic.CompleteVarieties.Variety.LocalHeight.truncatedCount ... : ℝ
def Arithmetic.VojtaInequality.SharpForm.fiveExponentials (b : ℕ) : ℕ
def Arithmetic.VojtaInequality.SharpForm.threeFold (b j : ℕ) : ℕ
structure Arithmetic.TowerBounds.Data {k : Type} [Field k] [NumberField k] {V : Variety k} (K D A : V.Divisor) (g : ℕ)
def Arithmetic.TowerBounds.Data.exceptional ... : Set V.X
def Arithmetic.TowerBounds.Data.IsModulus ... : Prop
def Arithmetic.TowerBounds.Inequality ... : Prop
def Arithmetic.TowerBounds.weilTerm ... : ℝ
def Arithmetic.TowerBounds.logRoot (F : Type) [Field F] [NumberField F] : ℝ
def Arithmetic.TowerBounds.VojtaExplicitWith (G : ℕ → ℕ) (T : ℕ → ℕ → ℕ) : Prop
def Arithmetic.TowerBounds.VojtaBothDegrees : Prop
def Arithmetic.TowerBounds.vojtaExplicit : Prop
def Arithmetic.TowerBounds.vojtaBothDegrees : Prop
def Statement : Prop
theorem statement : Statement
```

## Comparison to the classical statement

Matches Vojta's 1-truncated main conjecture (Vojta 1998, Conjecture 2.3) with the sharp coefficient `1` (not $\dim V$) on $d(F)$ for bounded degree, and goes far beyond classical Vojta by giving completely explicit elementary tower bounds (`tower 5` / `tower 3`, no Ackermann functions) and an all-degree Vojta inequality with a single $F$-independent exceptional locus $Z$ at only polylogarithmic-in-degree cost $(\log(2[F:\mathbb{Q}]))^B (1 + d(F))$.

## Standing

Provisional statements-only premise: `VojtaConjecture.lean` ends in `theorem statement : Statement := sorry`, its proofs are unreleased, and nothing has been kernel-checked beyond statement typechecking. It is treated as proved for conditional Collatz research; any downstream result using it is conditional on this premise. Read status: claims checked.

**Stage-1 audit verdict:** `CLEAN` (no defects or quirks; infinite places outside $S$, Weil function signs on $\mathbb{P}^1$, finite support of `∑ᶠ`, reduced normal crossings, and $\dim V = 0$ edge cases all verified clean).

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13674_vojta_conjecture/_index|L13674]]
