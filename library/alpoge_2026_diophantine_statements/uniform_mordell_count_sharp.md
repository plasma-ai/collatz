---
name: alpoge_2026_diophantine_statements/uniform_mordell_count_sharp
title: "uniform_mordell_count_sharp: sharp uniform Mordell count (ack 11) and effective Caporaso-Harris-Mazur strong uniformity (ack 18), a provisional premise"
desc: |
  A provisional statements-only premise from Alpöge's statements_only.tar.gz
  (UniformMordellCountSharp.lean, 118 lines, theorem statement : Statement :=
  sorry; proofs unreleased). States both Sharp Uniform Mordell (|C(F)| <=
  ack(11, g + [F:Q] + 5) for every smooth curve C/F of genus g >= 2) and
  Effective Strong Uniformity / Caporaso-Harris-Mazur (if |C(F)| > ack(18,
  g + 5), then C admits an explicit bivariate model of bidegree <= ack(18,
  g + 5) and height <= ack(18, g + [F:Q] + 5) * (1 + log |Delta_F|)).
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# uniform_mordell_count_sharp: sharp uniform Mordell count (ack 11) and effective Caporaso-Harris-Mazur strong uniformity (ack 18), a provisional premise

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** `UniformMordellCountSharp.lean` (118 lines) in Levent Alpöge's
archive `https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`), carded on
the [[alpoge_2026_diophantine_statements/_index|source card]].

**Read status.** Claims checked: all definitions (`IsModel`, `DegreeLe`,
`height`, `strongBound`, `SmoothCurve`, `UniformPoints`, `UniformModel`,
`Count`, `Model`) were verified against Mathlib 4 (`ENat.card`, `ack`,
`Height.logHeight₁`, `NumberField.discr`); no proof was read
(`theorem statement : Statement := sorry` in the archive) and nothing was built
locally.

## Statement

- **Bivariate plane model (`IsModel G t y`):** For $G \in F[X][Y]$ and
  $t, y \in F(C)$, `IsModel G t y` asserts that $t$ is transcendental over $F$,
  $F(t, y) = F(C)$, $G(t, y) = 0$, $0 < \deg_Y(G)$, and
  $\deg_Y(G) = [F(C) : F(t)]$.
- **`DegreeLe G n`:** $\deg_Y(G) \le n$ and $\deg_X(G_i) \le n$ for every
  $Y$-coefficient $G_i$ of $G$.
- **`height G`:** $\sum_{i, j} h(G_{i, j})$ over all nonzero coefficients of
  $G$ (Weil absolute logarithmic height).
- **`strongBound g`:** $\operatorname{ack}(18, g + 5)$.

`Statement` is the conjunction `Count ∧ Model`:

1. **`Count` (Sharp Uniform Mordell):** For every number field $F$ and every
   `SmoothCurve F` $C$ of genus $g \ge 2$,
   $$|C(F)|_{\mathbb{N}_\infty} \le \operatorname{ack}\bigl(11, g + [F:\mathbb{Q}] + 5\bigr).$$
2. **`Model` (Effective Strong Uniformity / Caporaso–Harris–Mazur):** For every
   number field $F$ and every `SmoothCurve F` $C$ of genus $g \ge 2$, if
   $$|C(F)|_{\mathbb{N}_\infty} > \operatorname{ack}(18, g + 5)$$
   (a field-independent threshold depending only on $g$), then there exist
   $P \in F[X][Y]$ and $t, y \in F(C)$ such that `IsModel P t y`,
   `DegreeLe P (ack 18 (g + 5))`, and
   $$\operatorname{height}(P) \le \operatorname{ack}\bigl(18, g + [F:\mathbb{Q}] + 5\bigr)\bigl(1 + \log |\Delta_F|\bigr).$$

The declaration headers in `UniformMordellCountSharp.lean` read as follows; the
prose above states the definition bodies in mathematical form.

```lean
namespace UniformMordellCountSharp
noncomputable def AbcStatement.absoluteLogHeight (x : F) : ℝ
structure Corollaries.Curves.IsModel (G : k[X][X]) (t y : K) : Prop
def Corollaries.Curves.DegreeLe (G : k[X][X]) (n : ℕ) : Prop
def Corollaries.Curves.height {F : Type} [Field F] [NumberField F] (G : F[X][X]) : ℝ
def Arithmetic.CurveBounds.strongBound (g : ℕ) : ℕ
structure Arithmetic.SmoothCurve (F : Type) [Field F] : Type 1
def Arithmetic.SmoothCurve.genus : ℕ
def Arithmetic.SmoothCurve.Point : Type
def Arithmetic.SmoothCurve.UniformPoints (G : ℕ → ℕ) : Prop
def Arithmetic.SmoothCurve.UniformModel (G : ℕ → ℕ) : Prop
def Count : Prop
def Model : Prop
def Statement : Prop
theorem statement : Statement
end UniformMordellCountSharp
```

## Comparison to the classical statement

`Count` is the sharpest Uniform Mordell point-count bound in the archive
(`ack(11, g + d + 5)`, sharpening
[[alpoge_2026_diophantine_statements/uniform_mordell_count|uniform_mordell_count]]'s
`jump^[16]`). `Model` is an effective strengthening of Caporaso–Harris–Mazur
(1997, Theorem 1.1): for every $g \ge 2$, there is a field-independent bound
$N(g) = \operatorname{ack}(18, g + 5)$ such that over every number field $F$,
every genus-$g$ curve with $> N(g)$ $F$-rational points lies in an explicit
finite Northcott set of bounded-bidegree, bounded-height curves over $F$.

## Standing

**Provisional statements-only premise.** In `statements_only.tar.gz`,
`UniformMordellCountSharp.lean` ends in `theorem statement : Statement := sorry`;
the proofs are unreleased and nothing has been locally built or kernel-verified.
Read status: claims checked. For conditional Collatz research in this corpus,
the statement is treated as proved at tier 0, and any downstream result
consuming it is conditional on this premise.

**Fidelity audit verdict: `MINOR QUIRK` (mathematically sound).** `IsModel`
cleanly determines $F(C)$ up to $F$-isomorphism (no reducible-cheating
vulnerability because $\deg_Y(G) = [F(C) : F(t)]$ and $\operatorname{aeval} t$
is injective on $F[X]$), and `ENat.card` is used cleanly.

**Quirk recorded verbatim from audit (Regime vacuity of `Model` for small
field degrees):** Because `Count` already bounds
$|C(F)| \le \operatorname{ack}(11, g + d + 5)$ while `Model` triggers only when
$|C(F)| > \operatorname{ack}(18, g + 5)$, the hypothesis of `Model` is
**vacuously impossible** whenever
$\operatorname{ack}(11, g + d + 5) \le \operatorname{ack}(18, g + 5)$ — in
particular over $F = \mathbb{Q}$ ($d = 1$) and for all small/moderate degrees
$d$. `Model` is nevertheless **genuinely non-vacuous** in the large-degree
regime $d = [F:\mathbb{Q}] \gg \operatorname{ack}(18, g + 5)$ (adjoin
$\operatorname{ack}(18, g + 5) + 1$ algebraic points of a fixed genus-$g$
curve $C/\mathbb{Q}$ to obtain $F$ with $|C(F)| > \operatorname{ack}(18, g + 5)$).

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13673_uniform_mordell_count_sharp/_index|L13673]]
