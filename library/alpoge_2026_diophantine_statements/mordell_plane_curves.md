---
name: alpoge_2026_diophantine_statements/mordell_plane_curves
title: "mordell_plane_curves: effective Mordell max-coordinate height bound for affine plane curves, a provisional premise"
desc: |
  A provisional statements-only premise from Alpöge's statements_only.tar.gz
  (MordellPlaneCurves.lean, 72 lines, theorem statement : Statement := sorry;
  proofs unreleased). States the Effective Mordell coordinate height bound
  max(h(x), h(y)) <= (15 delta [K:Q])^(2*10^9 [K:Q])(1 + eta + log |Delta_K|) +
  (15 delta [K:Q])^(4*10^16 [K:Q]) for geometrically irreducible affine plane
  curves of valuation-theoretic genus >= 2 over number fields K.
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# mordell_plane_curves: effective Mordell max-coordinate height bound for affine plane curves, a provisional premise

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** `MordellPlaneCurves.lean` (72 lines) in Levent Alpöge's archive
`https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`), carded on
the [[alpoge_2026_diophantine_statements/_index|source card]].

**Read status.** Claims checked: all definitions (`absoluteLogHeight`,
`PlaneModel.Place`, `PlaneModel.Genus`, `HasLargeHeight`,
`mordell_height_max_le`) were verified against Mathlib 4 (`Height.logHeight₁`,
`NumberField.discr`, `WithZero.exp`, `Finsupp.degree`); no proof was read
(`theorem statement : Statement := sorry` in the archive) and nothing was built
locally.

## Statement

Let $\overline{\mathbb{Q}} = \operatorname{AlgebraicClosure}(\mathbb{Q})$, let
$h(x) = h_K(x)/[K:\mathbb{Q}] \ge 0$ be the Weil absolute logarithmic height,
and let `HasLargeHeight G` for $G \in \overline{\mathbb{Q}}[X_0, X_1]$ assert
that $G$ is irreducible in $\overline{\mathbb{Q}}[X_0, X_1]$ and defines a
function field $\Omega = \overline{\mathbb{Q}}(x, y)$ ($x$ transcendental over
$\overline{\mathbb{Q}}$, $G(x, y) = 0$) of valuation-theoretic Riemann–Roch
genus $g \ge 2$.

`Statement` (`ExplicitBounds.CurveHeights.mordell_height_max_le`) asserts: for
every $\delta \in \mathbb{N}$, every number field $K$, every ring embedding
$i : K \hookrightarrow \overline{\mathbb{Q}}$, every $G \in K[X_0, X_1]$ with
$\deg_{\mathrm{tot}}(G) \le \delta$ such that $i(G)$ satisfies `HasLargeHeight`,
every $\eta \in \mathbb{R}$ with $h(G_\alpha) \le \eta$ for all monomials
$\alpha$, and all $x, y \in K$ with $G(x, y) = 0$,
$$\max\bigl(h(x), h(y)\bigr) \le \bigl(15 \delta [K:\mathbb{Q}]\bigr)^{2 \cdot 10^9 [K:\mathbb{Q}]}\bigl(1 + \eta + \log |\Delta_K|\bigr) + \bigl(15 \delta [K:\mathbb{Q}]\bigr)^{4 \cdot 10^{16} [K:\mathbb{Q}]}.$$

The declaration headers in `MordellPlaneCurves.lean` read as follows; the prose
above states the definition bodies in mathematical form.

```lean
namespace MordellPlaneCurves
noncomputable def AbcStatement.absoluteLogHeight (x : F) : ℝ
abbrev Arithmetic.PlaneModel.AlgebraicNumbers
def Arithmetic.PlaneModel.Place
def Arithmetic.PlaneModel.Genus (g : ℕ) : Prop
def Arithmetic.PlaneModel.HasLargeHeight (G : MvPolynomial (Fin 2) AlgebraicNumbers) : Prop
def ExplicitBounds.CurveHeights.mordell_height_max_le : Prop
def Statement : Prop
theorem statement : Statement
end MordellPlaneCurves
```

## Comparison to the classical statement

Logically identical to the first conjunct (`Arithmetic.CurveHeights.Plane`) of
[[alpoge_2026_diophantine_statements/effective_mordell|effective_mordell]],
with $d$ inlined as $[K:\mathbb{Q}]$, $P : \operatorname{Fin} 2 \to K$ unpacked
as $x, y \in K$, $\forall j,\, h(P_j) \le B$ written as
$\max(h(x), h(y)) \le B$, and the scheme-theoretic equivalence `PlaneGenus`
omitted. Strictly dominated in degree dependence by
[[alpoge_2026_diophantine_statements/effective_mordell_sharp|effective_mordell_sharp]].

## Standing

**Provisional statements-only premise.** In `statements_only.tar.gz`,
`MordellPlaneCurves.lean` ends in `theorem statement : Statement := sorry`; the
proofs are unreleased and nothing has been locally built or kernel-verified.
Read status: claims checked. For conditional Collatz research in this corpus,
the statement is treated as proved at tier 0, and any downstream result
consuming it is conditional on this premise.

**Fidelity audit verdict: `CLEAN`.** Identical edge-case verification to
[[alpoge_2026_diophantine_statements/effective_mordell|effective_mordell]]
(same cosmetic misnomer `HasLargeHeight` for geometric irreducibility and
genus $\ge 2$). No quirks or defects were found.

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13661_mordell_plane_curves/_index|L13661]]
