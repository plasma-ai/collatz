---
name: alpoge_2026_diophantine_statements/effective_mordell
title: "effective_mordell: effective Mordell height bound for affine plane curves of genus >= 2 and genus equivalence, a provisional premise"
desc: |
  A provisional statements-only premise from Alpöge's statements_only.tar.gz
  (EffectiveMordell.lean, 123 lines, theorem statement : Statement := sorry;
  proofs unreleased). States the Effective Mordell Conjecture for arbitrary
  (possibly singular) geometrically irreducible affine plane curves G(X, Y) = 0
  of geometric genus >= 2 over number fields K of degree d, with explicit
  coordinate height bound (15 delta d)^(2*10^9 d)(1 + H + log |Delta_K|) +
  (15 delta d)^(4*10^16 d), together with equivalence of valuation-theoretic
  and scheme-theoretic genus.
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# effective_mordell: effective Mordell height bound for affine plane curves of genus >= 2 and genus equivalence, a provisional premise

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** `EffectiveMordell.lean` (123 lines) in Levent Alpöge's archive
`https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`), carded on
the [[alpoge_2026_diophantine_statements/_index|source card]].

**Read status.** Claims checked: all definitions (`absoluteLogHeight`,
`PlaneModel.Place`, `PlaneModel.Genus`, `HasLargeHeight`, `SmoothCurve`,
`PlaneGenus`) were verified against Mathlib 4 (`Height.logHeight₁`,
`NumberField.discr`, `WithZero.exp`, `Finsupp.degree`, `SmoothOfRelativeDimension`);
no proof was read (`theorem statement : Statement := sorry` in the archive) and
nothing was built locally.

## Statement

Let $\overline{\mathbb{Q}} = \operatorname{AlgebraicClosure}(\mathbb{Q})$, and
for $x \in K$ (a number field) let $h(x) = h_K(x)/[K:\mathbb{Q}] \ge 0$ denote
the Weil absolute logarithmic height (`AbcStatement.absoluteLogHeight x`).

- **Valuation-theoretic genus (`PlaneModel.Genus`):** For a field extension
  $\Omega/\overline{\mathbb{Q}}$, let $\operatorname{Place}(\Omega)$ be the set
  of surjective valuations $v : \Omega \to \mathbb{Z}^{m0}$ trivial on
  $\overline{\mathbb{Q}}^\times$. Then $\Omega$ has genus $g \in \mathbb{N}$ iff
  there exists $N \in \mathbb{Z}$ such that for every divisor
  $D : \operatorname{Place}(\Omega) \to_0 \mathbb{Z}$ with
  $\deg(D) = \sum_v D(v) \ge N$, the space
  $L(D) = \{f \in \Omega : \forall v,\; v(f) \le \exp(D(v))\}$ satisfies
  $$\dim_{\overline{\mathbb{Q}}} L(D) + g = \deg(D) + 1.$$
- **Geometrically irreducible plane curve of genus $\ge 2$ (`PlaneModel.HasLargeHeight`):**
  For $G \in \overline{\mathbb{Q}}[X_0, X_1]$, `HasLargeHeight G` holds iff $G$
  is irreducible in $\overline{\mathbb{Q}}[X_0, X_1]$ and there exist a field
  extension $\Omega/\overline{\mathbb{Q}}$, $x, y \in \Omega$, and $g \in \mathbb{N}$
  with $x$ transcendental over $\overline{\mathbb{Q}}$,
  $\overline{\mathbb{Q}}(x, y) = \Omega$, $G(x, y) = 0$, $g \ge 2$, and
  $\operatorname{Genus}(\Omega, g)$.
- **Scheme-theoretic smooth projective curve (`SmoothCurve F`):** A scheme $X$
  (universe `0`) with a smooth (relative dimension $1$), proper, geometrically
  integral morphism $X \to \operatorname{Spec} F$; its space of regular
  1-forms is $H^0(X, \Omega^1_{X/F}) = \bigcap_{x \in X} \operatorname{span}_F \{c\,du : c, u \in \mathcal{O}_{X, x}\} \subseteq \Omega^1_{F(X)/F}$,
  and its genus is $g(C) = \dim_F H^0(X, \Omega^1_{X/F})$.

`Statement` is the conjunction of two propositions:

1. **`Arithmetic.CurveHeights.Plane` (Effective Mordell for affine plane curves):**
   For all $d, \delta \in \mathbb{N}$, every number field $K$ with
   $[K:\mathbb{Q}] = d$, every ring embedding $i : K \hookrightarrow \overline{\mathbb{Q}}$,
   every $G \in K[X_0, X_1]$ with $\deg_{\mathrm{tot}}(G) \le \delta$ such that
   $i(G)$ satisfies `HasLargeHeight`, and every $H \in \mathbb{R}$ with
   $h(G_\alpha) \le H$ for every monomial $\alpha$, every $P = (x, y) \in K^2$
   with $G(P) = 0$ satisfies, for $j \in \{0, 1\}$,
   $$h(P_j) \le (15 \delta d)^{2 \cdot 10^9 d}\bigl(1 + H + \log |\Delta_K|\bigr) + (15 \delta d)^{4 \cdot 10^{16} d}.$$
2. **`Arithmetic.SmoothCurve.PlaneGenus` (Equivalence of genus definitions):**
   For every $G \in \overline{\mathbb{Q}}[X_0, X_1]$, `HasLargeHeight G` holds
   iff $G$ is irreducible and there exist a `SmoothCurve` $C/\overline{\mathbb{Q}}$
   and $x, y \in \overline{\mathbb{Q}}(C)$ with $x$ transcendental over
   $\overline{\mathbb{Q}}$, $\overline{\mathbb{Q}}(x, y) = \overline{\mathbb{Q}}(C)$,
   $G(x, y) = 0$, and $g(C) \ge 2$.

(`JointStatement`, defined outside `Statement`, substitutes `HasModel` for
`HasLargeHeight` and follows immediately from `Statement`.)

The declaration headers in `EffectiveMordell.lean` read as follows; the prose
above states the definition bodies in mathematical form.

```lean
namespace EffectiveMordell
noncomputable def AbcStatement.absoluteLogHeight (x : F) : ℝ
abbrev Arithmetic.PlaneModel.AlgebraicNumbers
def Arithmetic.PlaneModel.Place
def Arithmetic.PlaneModel.Genus (g : ℕ) : Prop
def Arithmetic.PlaneModel.HasLargeHeight (G : MvPolynomial (Fin 2) AlgebraicNumbers) : Prop
def Arithmetic.CurveHeights.Plane : Prop
structure Arithmetic.SmoothCurve (F : Type) [Field F] : Type 1
def Arithmetic.SmoothCurve.forms : Submodule F Ω[C.field⁄F]
def Arithmetic.SmoothCurve.genus : ℕ
def Arithmetic.SmoothCurve.PlaneGenus : Prop
def Statement : Prop
def HasModel (G : MvPolynomial (Fin 2) AlgebraicNumbers) : Prop
def JointStatement : Prop
theorem statement : Statement
end EffectiveMordell
```

## Comparison to the classical statement

States the Effective Mordell Conjecture (strengthening Faltings' 1983
ineffective finiteness theorem) for arbitrary (possibly singular) affine plane
curves of geometric genus $\ge 2$ over number fields. The height bound is
linear in $H$ and $\log |\Delta_K|$ and polynomial in $\delta$ at fixed $d$
(strictly sharper polylogarithmic-in-$d$ bounds appear in
[[alpoge_2026_diophantine_statements/effective_mordell_sharp|effective_mordell_sharp]]).
The first conjunct `Plane` is logically identical to
[[alpoge_2026_diophantine_statements/mordell_plane_curves|mordell_plane_curves]].

## Standing

**Provisional statements-only premise.** In `statements_only.tar.gz`,
`EffectiveMordell.lean` ends in `theorem statement : Statement := sorry`; the
proofs are unreleased and nothing has been locally built or kernel-verified.
Read status: claims checked. For conditional Collatz research in this corpus,
the statement is treated as proved at tier 0, and any downstream result
consuming it is conditional on this premise.

**Fidelity audit verdict: `CLEAN`.** All edge cases were verified: $d \ge 1$
and irreducibility with $g \ge 2$ force $\delta \ge 4$ ($15 \delta d \ge 60 > 1$);
`Transcendental AlgebraicNumbers x` excludes no genus $\ge 2$ curve; singular
affine points are covered harmlessly; $\forall m,\, h(G_m) \le H$ forces
$H \ge 0$; the generic point contributes `⊤` to `C.forms`. Cosmetic notes (not
defects): `HasLargeHeight` is a misnomer (it asserts geometric irreducibility
and geometric genus $\ge 2$), and `JointStatement` sits outside `Statement`
though immediately implied by it.

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13648_effective_mordell/_index|L13648]]
