---
name: alpoge_2026_diophantine_statements/serre_uniformity_question
title: "serre_uniformity_question: explicit Serre uniformity for mod-p Galois images of non-CM elliptic curves, a provisional premise"
desc: |
  A provisional statements-only premise from Alpöge's statements_only.tar.gz
  (SerreUniformityQuestion.lean, 113 lines, theorem statement : Statement :=
  sorry; proofs unreleased). States four explicit uniformity bounds for the
  mod-p Galois representation of non-CM elliptic curves over number fields F:
  SL_2(F_p) containment (and GL_2(F_p) surjectivity when p does not divide D_F)
  above 2^(2^(2^20)) * d^4, a doubly-exponential-in-d^2 strong uniformity
  bound, a discriminant-dependent bound, and GL_2(F_p) surjectivity over Q for
  all primes p > 2^(2^161).
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# serre_uniformity_question: explicit Serre uniformity for mod-p Galois images of non-CM elliptic curves, a provisional premise

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** `SerreUniformityQuestion.lean` (113 lines) in Levent Alpöge's
archive `https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`), carded on
the [[alpoge_2026_diophantine_statements/_index|source card]].

**Read status.** Claims checked: all definitions and Weierstrass-invariant
normalizations (`c₄ / 12`, `c₆ / 216`, `arithmeticAction`) were verified
against Mathlib 4 (`WeierstrassCurve`, `EllipticCurve/Affine/Point`); no proof
was read (`theorem statement : Statement := sorry` in the archive) and nothing
was built locally.

## Statement

For a field $F$ of characteristic $0$ and a Weierstrass curve $W/F$ with
nonzero discriminant $W.\Delta \ne 0$ (equivalently `[W.IsElliptic]`):

- `Points W` is the additive group $E(\overline{F})$ of nonsingular affine
  points (including $\mathcal{O}$) of $W_{\overline{F}}$, and
  `arithmeticAction W σ` is the induced left Galois action of
  $\sigma \in \operatorname{Gal}(\overline{F}/F)$ on $E(\overline{F})$.
- **`WithoutComplexMultiplication W`** asserts: for every embedding
  $\sigma : F \hookrightarrow \mathbb{C}$ and every $\mathbb{R}$-linearly
  independent `PeriodPair` $L = (\omega_1, \omega_2)$ spanning a lattice
  $\Lambda = \mathbb{Z}\omega_1 + \mathbb{Z}\omega_2 \subset \mathbb{C}$ whose
  Weierstrass invariants satisfy
  $$g_2(L) = \frac{c_4(W^\sigma)}{12}, \qquad g_3(L) = \frac{c_6(W^\sigma)}{216},$$
  every $\alpha \in \mathbb{C}$ with $\alpha \Lambda \subseteq \Lambda$ lies
  in $\mathbb{Z}$ (i.e., $\operatorname{End}_{\mathbb{C}}(W^\sigma) = \mathbb{Z}$).
- **`ContainsSpecialLinear W p`** (resp. **`Full W p`**) asserts: there exists
  an additive group isomorphism
  $e : (\mathbb{Z}/p\mathbb{Z})^2 \xrightarrow{\sim} E(\overline{F})[p]$
  (injective with range containing all $T$ with $p \cdot T = 0$) such that for
  every $g \in \operatorname{SL}_2(\mathbb{F}_p)$ (resp. every
  $g \in \operatorname{GL}_2(\mathbb{F}_p)$), there exists
  $\sigma \in \operatorname{Gal}(\overline{F}/F)$ with
  $\sigma(e(v)) = e(g v)$ for all $v \in (\mathbb{Z}/p\mathbb{Z})^2$.

`Statement` is the conjunction of four explicit uniformity bounds:

1. **`LargeImageAbove (2 ^ 2 ^ 2 ^ 20)`:** For every number field $F$ (`Type 0`,
   degree $d = [F:\mathbb{Q}]$), every elliptic Weierstrass curve $W/F$ without
   CM, and every prime $p > 2^{2^{2^{20}}} d^4$:
   - $\operatorname{im}(\bar{\rho}_{W, p}) \supseteq \operatorname{SL}_2(\mathbb{F}_p)$
     (`ContainsSpecialLinear W p`);
   - if $p \nmid D_F$, then $\operatorname{im}(\bar{\rho}_{W, p}) = \operatorname{GL}_2(\mathbb{F}_p)$
     (`Full W p`).
2. **`StrongUniformity`:** For every number field $F$ (`Type 0`, degree
   $d = [F:\mathbb{Q}]$), every Weierstrass curve $W/F$ with $W.\Delta \ne 0$
   and without CM, and every prime $p > 2^{2^{2^{360 d^2 + 13}}}$, there exists
   an isomorphism $e : (\mathbb{Z}/p\mathbb{Z})^2 \xrightarrow{\sim} E(\overline{F})[p]$
   realizing every $g \in \operatorname{GL}_2(\mathbb{F}_p)$ with
   $\det(g) = 1 \lor p \nmid D_F$.
3. **`SerreUniformity`:** For every number field $F$ (`Type 0`, degree
   $d = [F:\mathbb{Q}]$), every Weierstrass curve $W/F$ with $W.\Delta \ne 0$
   and without CM, and every prime $p$ with $p \nmid D_F$ and
   $$p > 2^{2^{252500 \cdot 2^d + 8}} \cdot \big(2 + \lfloor \log_2 |D_F| \rfloor\big)^{120},$$
   $\operatorname{im}(\bar{\rho}_{W, p}) = \operatorname{GL}_2(\mathbb{F}_p)$.
4. **`SerreUniformityRatAbove (2 ^ 2 ^ 161)`:** For every elliptic curve
   $W/\mathbb{Q}$ ($W.\Delta \ne 0$) without CM and every prime
   $p > 2^{2^{161}}$, $\operatorname{im}(\bar{\rho}_{W, p}) = \operatorname{GL}_2(\mathbb{F}_p)$.

The declaration headers in `SerreUniformityQuestion.lean` read as follows; the
prose above states the definition bodies in mathematical form.

```lean
namespace SerreUniformityQuestion
namespace GaloisImages
abbrev Points (W : WeierstrassCurve F)
noncomputable def arithmeticAction (W : WeierstrassCurve F) (σ : AlgebraicClosure F ≃ₐ[F] AlgebraicClosure F) : Points W →+ Points W
def WithoutComplexMultiplication (W : WeierstrassCurve F) : Prop
def ContainsSpecialLinear (W : WeierstrassCurve F) (p : ℕ) : Prop
def Full (W : WeierstrassCurve F) (p : ℕ) : Prop
end GaloisImages

def StrongUniformity : Prop
def SerreUniformity : Prop
def SerreUniformityRatAbove (B : ℕ) : Prop
def LargeImageAbove (c : ℕ) : Prop
def Statement : Prop
theorem statement : Statement
end SerreUniformityQuestion
```

## Comparison to the classical statement

Resolves Serre's Uniformity Question (1972) over $\mathbb{Q}$
(`SerreUniformityRatAbove`, classically conjectured with bound $37$, here
$2^{2^{161}}$) and its strong uniform generalization over all number fields $F$
of degree $d$ (`LargeImageAbove`, with polynomial $O(d^4)$ dependence on $d$
and no dependence on $|D_F|$). The condition $p \nmid D_F$ for
$\operatorname{GL}_2(\mathbb{F}_p)$ surjectivity is arithmetically necessary
because $\det \circ \bar{\rho}_{W, p} = \chi_p$ can have index-$2$ image when
$p \mid D_F$ (e.g. $F = \mathbb{Q}(\sqrt{p^*})$), whereas
$\operatorname{SL}_2(\mathbb{F}_p) \subseteq \operatorname{im}(\bar{\rho}_{W, p})$
holds without $p \nmid D_F$.

## Standing

**Provisional statements-only premise.** In `statements_only.tar.gz`,
`SerreUniformityQuestion.lean` ends in `theorem statement : Statement := sorry`;
the proofs are unreleased and nothing has been locally built or kernel-verified.
Read status: claims checked. For conditional Collatz research in this corpus,
the statement is treated as proved at tier 0, and any downstream result
consuming it is conditional on this premise.

**Fidelity audit verdict: `CLEAN`.** Weierstrass normalizations $g_2 = c_4/12$
and $g_3 = c_6/216$ match Mathlib's conventions identically
($g_2^3 - 27 g_3^2 = (c_4^3 - c_6^2)/1728 = \Delta$); `arithmeticAction` is a
left action matching matrix-vector multiplication `g *ᵥ v`; over a field,
`IsUnit W.Δ ↔ W.Δ ≠ 0`. Benign redundancy: `LargeImageAbove (2^2^2^20)`
strictly implies `StrongUniformity` for every $d \ge 1$ ($360 d^2 + 13 \ge 373 > 20$),
while `SerreUniformityRatAbove (2^2^161)` gives the sharpest bound over
$\mathbb{Q}$. No quirks or defects were found.

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13663_serre_uniformity_question/_index|L13663]]
