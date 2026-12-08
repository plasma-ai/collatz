---
name: alpoge_2026_diophantine_statements/effective_mordell_sharp
title: "effective_mordell_sharp: sharp effective Mordell and all-degree effective Siegel bounds, a provisional premise"
desc: |
  A provisional statements-only premise from Alpöge's statements_only.tar.gz
  (EffectiveMordellSharp.lean, 126 lines, theorem statement : Statement :=
  sorry; proofs unreleased). States four sharp effective height theorems:
  SmoothPlane, Superelliptic, AllDegrees.Mordell, and AllDegrees.Siegel
  (2g + n > 2), with elementary polynomial-in-delta (delta^(2^420)),
  polylogarithmic-in-degree ((1 + log [K:Q])^(2^55)), and linear-in-S/H bounds.
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# effective_mordell_sharp: sharp effective Mordell and all-degree effective Siegel bounds, a provisional premise

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** `EffectiveMordellSharp.lean` (126 lines) in Levent Alpöge's archive
`https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`), carded on
the [[alpoge_2026_diophantine_statements/_index|source card]].

**Read status.** Claims checked: all definitions (`Smooth`,
`SuperellipticCondition`, `hP`, `hU`, `Type'`, `fieldTerm`) and all four
theorems were verified against Mathlib 4 (`Height.logHeight₁`,
`NumberField.discr`, `Ideal.absNorm`, `Squarefree`); no proof was read
(`theorem statement : Statement := sorry` in the archive) and nothing was built
locally.

## Statement

For a number field $K$, let $h(x)$ denote the Weil absolute logarithmic height
(`AbcStatement.absoluteLogHeight x`), let
$h_P(G) = \sum_{\alpha \in \operatorname{supp}(G)} h(G_\alpha)$ for
multivariate $G$, let $h_U(f) = \sum_{i \in \operatorname{supp}(f)} h(f_i)$ for
univariate $f$, and define
$$\operatorname{fieldTerm}(K) = \frac{\log |\Delta_K|}{[K:\mathbb{Q}]} + \bigl(1 + \log [K:\mathbb{Q}]\bigr)^{2^{55}}.$$
For $G \in \overline{\mathbb{Q}}[X_0, X_1]$ and $g, n \in \mathbb{N}$,
`Type' G g n` asserts that $G$ is irreducible in $\overline{\mathbb{Q}}[X_0, X_1]$
and there exist a field extension $\Omega/\overline{\mathbb{Q}}$ and
$x, y \in \Omega$ with $x$ transcendental over $\overline{\mathbb{Q}}$,
$\overline{\mathbb{Q}}(x, y) = \Omega$, $G(x, y) = 0$, valuation-theoretic
genus $\operatorname{Genus}(\Omega, g)$, and exact pole-place count
$$\#\{v \in \operatorname{Place}(\Omega) : v(x) > 1 \;\lor\; v(y) > 1\} = n.$$

`Statement` is the conjunction `Special ∧ AllDegrees`, comprising four theorems:

1. **`SmoothPlane`:** For all $N, d \in \mathbb{N}$ with $N \ge 4$, every
   number field $F$ with $[F:\mathbb{Q}] = d$, every homogeneous degree-$N$
   polynomial $G \in F[X_0, X_1, X_2]$ whose partial derivatives have no common
   nonzero zero over $\overline{F}$ (`Smooth N G`), every $P \in F^3$ with
   $G(P) = 0$, and all $i, j \in \operatorname{Fin} 3$ with $P_i \ne 0$,
   $$h(P_j / P_i) \le (15 N d)^{2 \cdot 10^8 d}\bigl(1 + h_P(G) + \log |\Delta_F|\bigr) + (15 N d)^{4 \cdot 10^{15} d}.$$
2. **`Superelliptic`:** For all $N, m, d \in \mathbb{N}$ satisfying
   `SuperellipticCondition N m` ($N \ge 2$ and $\exists a \in \mathbb{N}$ with
   $a(N - 1) \ge 3$ and either $m = aN$ or $m + 1 = aN$), every number field $F$
   with $[F:\mathbb{Q}] = d$, every squarefree $f \in F[X]$ with $\deg f = m$,
   and all $s, t \in F$ with $s^N = f(t)$,
   $$h(t) \le \bigl(15(m + 1) d\bigr)^{2 \cdot 10^8 d}\bigl(1 + h_U(f) + \log |\Delta_F|\bigr) + \bigl(15(m + 1) d\bigr)^{4 \cdot 10^{15} d}.$$
3. **`AllDegrees.Mordell`:** For all $\delta \in \mathbb{N}$, every number
   field $K$, every embedding $i : K \hookrightarrow \overline{\mathbb{Q}}$,
   every $G \in K[X_0, X_1]$ with $\deg_{\mathrm{tot}}(G) \le \delta$ such that
   $i(G)$ satisfies `HasLargeHeight` (geometrically irreducible, geometric
   genus $\ge 2$), and every $H \in \mathbb{R}$ with $h(G_\alpha) \le H$ for
   all $\alpha$, every $P \in K^2$ with $G(P) = 0$ satisfies, for $j \in \{0, 1\}$,
   $$h(P_j) \le \delta^{2^{420}}\bigl(H + \operatorname{fieldTerm}(K)\bigr).$$
4. **`AllDegrees.Siegel`:** For all $\delta, g, n \in \mathbb{N}$, every number
   field $K$, every embedding $i : K \hookrightarrow \overline{\mathbb{Q}}$,
   every $G \in K[X_0, X_1]$ with $\deg_{\mathrm{tot}}(G) \le \delta$,
   `Type' (map i G) g n`, and $2g + n > 2$, every $H \in \mathbb{R}$ with
   $h(G_\alpha) \le H$ for all $\alpha$, and every finite set $S$ of nonzero
   prime ideals of $\mathcal{O}_K$, every $S$-integral point $P \in K^2$
   ($G(P) = 0$ and $v(P_j) \le 1$ for all $v \notin S$ and $j \in \{0, 1\}$)
   satisfies, for $j \in \{0, 1\}$,
   $$h(P_j) \le \delta^{2^{420}}\left(H + \frac{1}{[K:\mathbb{Q}]} \sum_{v \in S} \log N(v) + \operatorname{fieldTerm}(K)\right).$$

The declaration headers in `EffectiveMordellSharp.lean` read as follows; the
prose above states the definition bodies in mathematical form.

```lean
namespace EffectiveMordellSharp
noncomputable def AbcStatement.absoluteLogHeight (x : F) : ℝ
def Arithmetic.D.Smooth (N : ℕ) (G : MvPolynomial (Fin 3) F) : Prop
def Arithmetic.D.SuperellipticCondition (N m : ℕ) : Prop
def Arithmetic.D.hP {σ : Type} (P : MvPolynomial σ F) : ℝ
def Arithmetic.D.hU (f : F[X]) : ℝ
def Arithmetic.PlaneModel.Place
def Arithmetic.PlaneModel.Genus (g : ℕ) : Prop
def Arithmetic.PlaneModel.HasLargeHeight (G : MvPolynomial (Fin 2) AlgebraicNumbers) : Prop
def Arithmetic.CurveHeights.Superelliptic : Prop
def Arithmetic.CurveHeights.SmoothPlane : Prop
def Arithmetic.IntegralPoints.Type' (G : MvPolynomial (Fin 2) AlgebraicNumbers) (g n : ℕ) : Prop
def Arithmetic.IntegralPoints.AllDegrees.fieldTerm (K : Type) [Field K] [NumberField K] : ℝ
def Arithmetic.IntegralPoints.AllDegrees.Mordell : Prop
def Arithmetic.IntegralPoints.AllDegrees.Siegel : Prop
def Special : Prop
def AllDegrees : Prop
def Statement : Prop
theorem statement : Statement
end EffectiveMordellSharp
```

## Comparison to the classical statement

`SmoothPlane` and `Superelliptic` sharpen the exponents of
[[alpoge_2026_diophantine_statements/effective_mordell|effective_mordell]] by a
factor of $10$. `AllDegrees.Mordell` and `AllDegrees.Siegel` are elementary
(no tower or Ackermann function), polynomial in $\delta$ (exponent $2^{420}$),
polylogarithmic in $[K:\mathbb{Q}]$ (exponent $2^{55}$), and linear in $H$,
$\frac{1}{[K:\mathbb{Q}]}\sum_{v \in S} \log N(v)$, and
$\frac{\log |\Delta_K|}{[K:\mathbb{Q}]}$. Setting $G(X, Y) = X(X-1)Y - 1$
($\delta = 3, g = 0, n = 3, H = 0$) in `AllDegrees.Siegel` yields explicit
polynomial ABC over every number field $K$. Note that `SuperellipticCondition`
covers $m \equiv 0, -1 \pmod N$ with $a(N-1) \ge 3$, omitting intermediate
residue classes such as $s^3 = f_4(t)$ ($g = 3$).

## Standing

**Provisional statements-only premise.** In `statements_only.tar.gz`,
`EffectiveMordellSharp.lean` ends in `theorem statement : Statement := sorry`;
the proofs are unreleased and nothing has been locally built or kernel-verified.
Read status: claims checked. For conditional Collatz research in this corpus,
the statement is treated as proved at tier 0, and any downstream result
consuming it is conditional on this premise.

**Fidelity audit verdict: `CLEAN`.** Euler's identity in char $0$ ($N \ge 4$)
makes `Smooth N G` exact; `Squarefree f` guarantees $m \ge 3$ distinct roots;
$2g + n > 2$ forces $\delta \ge 3$ and transcendence of $x$;
$\operatorname{fieldTerm}(\mathbb{Q}) = 1$ prevents collapse to $0$; Lean 4
right-associative `^` gives $\delta^{(2^{420})}$ and $(1 + \log d)^{(2^{55})}$.
No quirks or defects were found.

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13649_effective_mordell_sharp/_index|L13649]]
