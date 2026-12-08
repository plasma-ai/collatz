---
name: alpoge_2026_diophantine_statements/shafarevich_varieties
title: "shafarevich_varieties: effective Shafarevich for smooth hypersurfaces (d >= 3) and general-type / rigid projective varieties, a provisional premise"
desc: |
  A provisional statements-only premise from Alpöge's statements_only.tar.gz
  (ShafarevichVarieties.lean, 245 lines, theorem statement : Statement :=
  sorry; proofs unreleased). States effective Shafarevich height and count
  bounds for smooth projective hypersurfaces of degree d >= 3
  (Javanpeykar-Loughran) and higher-dimensional projective varieties of general type
  (birational finiteness, plus isomorphism finiteness for canonically polarized
  varieties and minimal surfaces of general type), with existential computable
  exponent G.
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# shafarevich_varieties: effective Shafarevich for smooth hypersurfaces (d >= 3) and general-type / rigid projective varieties, a provisional premise

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** `ShafarevichVarieties.lean` (245 lines) in Levent Alpöge's archive
`https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`), carded on
the [[alpoge_2026_diophantine_statements/_index|source card]].

**Read status.** Claims checked: all definitions (`IsSmoothForm`,
`GoodReduction`, `cond`, `GeneralType`, `SmoothCase.IsSmooth`, `GoodOutside`,
`IsGeneral`, `IsCanonicallyPolarised`, `IsMinimalSurface`, `IsRigid`) and both
parts (`Hypersurfaces`, `Varieties`) were verified against Mathlib 4
(`Height.logHeight₁`, `Computable`, `Derivation`, `Ideal`); no proof was read
(`theorem statement : Statement := sorry` in the archive) and nothing was built
locally.

## Statement

Let $\operatorname{cond}(S) = 1 + \sum_{v \in S} \log N(v) + \log |\Delta_K|$
(unnormalized by $[K:\mathbb{Q}]$), and let $h_K$ denote the relative
logarithmic height (`Height.logHeight₁`).

`Statement` is the conjunction `Hypersurfaces ∧ Varieties`:

### Part I — `Hypersurfaces` (`Count ∧ Szpiro`)

For a homogeneous polynomial $F \in K[X_0, \dots, X_{n-1}]$ of degree $d$,
`GoodReduction v F` means there exist $a \in K^\times$, $g \in \mathrm{GL}_n(K)$,
and $F_0 \in \mathcal{O}_{K, v}[X_0, \dots, X_{n-1}]$ lifting $a \cdot (F \circ g)$
such that for every field $k$ and $\varphi : \mathcal{O}_{K, v} \to k$, the
system $F_0(x) = 0$ and $\partial_i F_0(x) = 0$ ($\forall i$) has only $x = 0$
(`IsSmoothForm F₀`, exact Jacobian smoothness even when $\operatorname{char}(k) \mid d$).

1. **`Szpiro`:** There exists a computable $G : \mathbb{N} \to \mathbb{N}$ such
   that for all $n, d \in \mathbb{N}$ with $d \ge 3$, every number field $K$,
   every finite prime set $S$, and every degree-$d$ homogeneous
   $F \in K[X_0, \dots, X_{n-1}]$ with good reduction outside $S$, there exist
   $a \in K^\times$ and $g \in \mathrm{GL}_n(K)$ such that every coefficient
   of $a \cdot (F \circ g)$ satisfies
   $$h_K\bigl((a \cdot (F \circ g))_\alpha\bigr) \le (2[K:\mathbb{Q}])^{G(n + d)} \operatorname{cond}(S).$$
2. **`Count`:** There exists a computable $G : \mathbb{N} \to \mathbb{N}$ such
   that for all $n, d$ ($d \ge 3$), $K$, $S$, there exists a finite set $T$ of
   polynomials in $K[X_0, \dots, X_{n-1}]$ with
   $|T| \le \exp\bigl((2[K:\mathbb{Q}])^{G(n + d)} \operatorname{cond}(S)\bigr)$
   containing a $(K^\times \times \mathrm{GL}_n(K))$-representative of every
   degree-$d$ homogeneous $F$ with good reduction outside $S$.

### Part II — `Varieties` (`ProjectiveVarieties.GeneralCase.General`)

- `SmoothCase.IsSmooth n I` requires that for every field $k$ and
  $\varphi : K \to k$, the saturation $P = (I \otimes k)^{\mathrm{sat}}$ is
  prime, contains no nonzero linear form (linearly nondegenerate in
  $\mathbb{P}^{N-1}$), and has affine cone tangent space of dimension $n + 1$
  at every nonzero zero of $I$.
- `GoodOutside n S I` means that for every $v \notin S$, there exists
  $g \in \mathrm{GL}_N(K)$ such that $(g \cdot I) \cap \mathcal{O}_{K, v}[X_0, \dots, X_{N-1}]$
  has $(n+1)$-dimensional affine cone tangent spaces over every residue field.
- `IsGeneral n d I`: `IsSmooth n I`, $I$ is the saturation of its degree-$d$
  part, and its function field is of general type (`BirationalTypes.GeneralType`,
  Kodaira dimension $\kappa = n$).
- `IsRigid n d I`: `IsCanonicallyPolarised n d I` ($K_X$ ample via base-point
  free $m$-canonical system inducing `SameModel`) or
  `n = 2 ∧ IsMinimalSurface d I` (base-point free $m$-canonical system on a
  surface of general type).

`General` asserts: there exists a computable $G : \mathbb{N} \to \mathbb{N}$
such that for all $N, n, d \in \mathbb{N}$, every number field $K$, and every
finite prime set $S$, putting $\kappa = (2[K:\mathbb{Q}])^{G(N + d)}$:

1. *(Effective hypersurface model after bounded base change)* For every
   `IsGeneral n d I` with `GoodOutside n S I`, there exist a finite extension
   $L/K$ with $[L:\mathbb{Q}] \le \kappa$, a function field $R/L$ of
   $I \otimes_K L$, generators $t_0, \dots, t_n \in R$ with
   $L(t_0, \dots, t_n) = R$, and a nonzero $\chi \in K[T_0, \dots, T_n]$ with
   $\chi(t) = 0$, $\deg_{\mathrm{tot}}(\chi) \le \kappa$, and
   $h_K(\chi_\alpha) \le \kappa \cdot \operatorname{cond}(S)$.
2. *(Birational finiteness & count)* There exists a finite set $T$ of ideals
   with $|T| \le \exp(\kappa \cdot \operatorname{cond}(S))$ such that every
   `IsGeneral n d I` with `GoodOutside n S I` is $K$-birational to some
   $J \in T$.
3. *(Isomorphism finiteness & count for rigid varieties)* There exists a finite
   set $T$ of ideals with $|T| \le \exp(\kappa \cdot \operatorname{cond}(S))$
   such that every `IsRigid n d I` with `GoodOutside n S I` is $K$-isomorphic
   (`SameModel`) to some $J \in T$.

The declaration headers in `ShafarevichVarieties.lean` read as follows; the
prose above states the definition bodies in mathematical form.

```lean
namespace ShafarevichVarieties
def SmoothHypersurfaces.IsSmoothForm {A : Type} [CommRing A] {n : ℕ} (F : MvPolynomial (Fin n) A) : Prop
def SmoothHypersurfaces.subst {A : Type} [CommRing A] {n : ℕ} (g : Matrix (Fin n) (Fin n) A) (F : MvPolynomial (Fin n) A) : MvPolynomial (Fin n) A
def SmoothHypersurfaces.Quantitative.GoodReduction {n : ℕ} {K : Type} [Field K] [NumberField K] (v : HeightOneSpectrum (𝓞 K)) (F : MvPolynomial (Fin n) K) : Prop
def SmoothHypersurfaces.EffectiveCase.cond {K : Type} [Field K] [NumberField K] (S : Finset (HeightOneSpectrum (𝓞 K))) : ℝ
def SmoothHypersurfaces.EffectiveCase.Szpiro : Prop
def SmoothHypersurfaces.EffectiveCase.Count : Prop
def BirationalTypes.Regular {n : ℕ} (D : Fin n → Derivation k K K) (m : ℕ) (g : K) : Prop
def BirationalTypes.GeneralType : Prop
def ProjectiveVarieties.IsSaturated (I : Ideal (MvPolynomial (Fin N) A)) (f : MvPolynomial (Fin N) A) : Prop
def ProjectiveVarieties.tangent (I : Ideal (MvPolynomial (Fin N) A)) {k : Type} [Field k] (φ : A →+* k) (x : Fin N → k) : Set (Fin N → k)
def ProjectiveVarieties.move (g : GL (Fin N) A) (I : Ideal (MvPolynomial (Fin N) A)) : Ideal (MvPolynomial (Fin N) A)
structure ProjectiveVarieties.SmoothCase.IsSmooth (n : ℕ) (I : Ideal (MvPolynomial (Fin N) A)) : Prop
def ProjectiveVarieties.BirationalCase.IsFunctionField ... : Prop
def ProjectiveVarieties.BirationalCase.Birational ... : Prop
def ProjectiveVarieties.FieldCase.Smooth ... : Prop
def ProjectiveVarieties.FieldCase.GoodOutside ... : Prop
def ProjectiveVarieties.FieldCase.IsGeneral ... : Prop
def ProjectiveVarieties.GeneralTypeCase.Local ... : Set R
def ProjectiveVarieties.GeneralTypeCase.SameModel ... : Prop
def ProjectiveVarieties.GeneralTypeCase.Generate ... : Prop
def ProjectiveVarieties.GeneralTypeCase.Isomorphic ... : Prop
def ProjectiveVarieties.GeneralTypeCase.IsCanonicallyPolarised ... : Prop
def ProjectiveVarieties.GeneralTypeCase.IsMinimalSurface ... : Prop
def ProjectiveVarieties.GeneralTypeCase.IsRigid ... : Prop
def ProjectiveVarieties.GeneralCase.General : Prop
def Hypersurfaces : Prop
def Varieties : Prop
def Statement : Prop
theorem statement : Statement
end ShafarevichVarieties
```

## Comparison to the classical statement

Part I states the Effective Javanpeykar–Loughran Shafarevich Conjecture for
smooth projective hypersurfaces of degree $d \ge 3$ in $\mathbb{P}^{n-1}$ (at
$n = 2, d \ge 3$, this gives effective Birch–Merriman / Evertse–Győry for
binary forms). Part II states the Effective Shafarevich Conjecture for
higher-dimensional varieties of general type (birational finiteness in general;
isomorphism finiteness for canonically polarized varieties and minimal surfaces
of general type).

## Standing

**Provisional statements-only premise.** In `statements_only.tar.gz`,
`ShafarevichVarieties.lean` ends in `theorem statement : Statement := sorry`;
the proofs are unreleased and nothing has been locally built or kernel-verified.
Read status: claims checked. For conditional Collatz research in this corpus,
the statement is treated as proved at tier 0, and any downstream result
consuming it is conditional on this premise.

**Fidelity audit verdict: `MINOR QUIRK` (mathematically sound).** All core
soundness checks passed ($N = 0$ excluded by `P.IsPrime`; `IsCanonicallyPolarised`
excludes $\kappa < n$ via `SameModel`; in Part II conjunct 1, $F_{\min}$ is an
irreducible factor of $\chi$ over $L$). Three non-fatal scope/formulation
quirks were recorded verbatim:

1. `SmoothCase.IsSmooth` requires **linear nondegeneracy** in
   $\mathbb{P}^{N-1}$ (`∀ f ∈ P, f.IsHomogeneous 1 → f = 0`), excluding
   varieties embedded in a hyperplane (one simply passes to their linear span
   $\mathbb{P}^{N'-1}$).
2. `FieldCase.GoodOutside` requires **embedded** smooth reduction in
   $\mathbb{P}^{N-1}_{\mathcal{O}_v}$ up to $\mathrm{GL}_N(K)$ (i.e. good
   reduction of the pair $(X, \mathcal{O}_X(1))$) rather than abstract good
   reduction of $X$.
3. In `GeneralCase.General` conjunct 1, `χ` is only required to be `χ ≠ 0`
   (not irreducible over $K$ or $L$), so `χ = 0` cuts out a hypersurface of
   bounded degree/height containing a birational model of $V(I)_L$ as one of
   its $\le \kappa$ irreducible components rather than uniquely specifying
   $V(I)_L$. Additionally, all three bounds use an existential `Computable G`
   with no explicit formula.

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13664_shafarevich_varieties/_index|L13664]]
