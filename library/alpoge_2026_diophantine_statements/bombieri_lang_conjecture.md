---
name: alpoge_2026_diophantine_statements/bombieri_lang_conjecture
title: "bombieri_lang_conjecture: Bombieri–Lang, Lang–Vojta, and Brody hyperbolic finiteness"
desc: |
  Provisional statements-only premise from Levent Alpöge's statements_only
  archive (BombieriLangConjecture.lean). Conjunction of four theorems: weak
  Bombieri-Lang, effective Bombieri-Lang with ack(17, g+5) height and
  exceptional-locus bounds, strong Lang-Vojta over finitely generated rings
  of characteristic 0, and Lang's finiteness conjecture for Brody-hyperbolic
  projective varieties.
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# bombieri_lang_conjecture: Bombieri–Lang, Lang–Vojta, and Brody hyperbolic finiteness

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** File `BombieriLangConjecture.lean` (228 lines) in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`).

**Read status.** Claims checked: all definitions and quantifiers were audited against Mathlib and typechecked in Lean 4; the archive contains only `theorem statement : Statement := sorry`, and no proof has been released or verified.

## Statement

- **Size primitives:** $P \in \mathbb{Z}[\sigma]$ satisfies `Bounded g P` if $\deg P \le g$ and $\|P\|_1 = \sum_\alpha |c_\alpha| \le 2^g$. A tuple $t : \sigma \to F$ is `Exceptional e t` if some nonzero $H$ with `Bounded e H` vanishes at $t$. `AlgOfSize g y x` means `Exceptional g (x, y)`; `QuotOfSize g w x` means $x = a(w)/b(w)$ with `Bounded g a`, `Bounded g b`, $b(w) \ne 0$.
- **Projective general type:** A `ProjVariety k` is a homogeneous prime ideal $I \subset k[X_0, \dots, X_M]$ not containing all $X_b$, with function field $K$. A valuation subring $O \subsetneq K$ containing $k$ is `IsDivisorial k n O` if $n - 1$ elements of $O$ have algebraically independent residues over $k$. `IsGeneralType k K n` asserts $\operatorname{tr.deg}_k K = n$ and existence of $m \in \mathbb{N}$ and $\omega_0, \dots, \omega_n \in (\bigwedge^n \Omega^1_{K/k})^{\otimes m}$ regular on every divisorial $O$, with $\omega_0 \ne 0$ and $\omega_1/\omega_0, \dots, \omega_n/\omega_0$ algebraically independent over $k$; `BigDivisorial k m t f` asserts this for $\omega_i = f_i (dt_1 \wedge \dots \wedge dt_n)^{\otimes m}$.
- **Logarithmic general type:** Given a `Model k K` ($x : \mathrm{Fin}(M+1) \to K^\times$ with $x_0 = 1$ generating $K/k$) and homogeneous degree-$d$ boundary polynomials $g_0, \dots, g_{s-1} \in k[X_0, \dots, X_M]$, `IsLogGeneralType g d x n` requires $\operatorname{tr.deg}_k K = n$ and $n+1$ pluriforms with independent ratios that are logarithmic (`IsLogOn`) at every valuation subring $O \supseteq k$.

`Statement` is the conjunction of four propositions:

1. **`BombieriLang`:** For every number field $k$, every `V : ProjVariety k` of dimension $n > 0$ with `IsGeneralType k V.functionField n`, and every number field $F / k$, $V(F)$ is not Zariski dense in $V$.
2. **`BombieriLangWith (fun g => ack 17 (g + 5))`:** For every $g \in \mathbb{N}$, number field $k = \mathbb{Q}(\theta)$, `V : ProjVariety k`, $b$ with $X_b \notin V.\mathrm{ideal}$, $n, m \in \mathbb{N}$ with $V.M + m \le g$, coordinate subset $T : \mathrm{Fin}\,n \to \mathrm{Fin}(V.M+1)$ with $t_l = X_{T(l)}/X_b$ algebraically independent over $\mathbb{Q}$, $w = (\theta, X_0/X_b, \dots, X_M/X_b)$ satisfying `AlgOfSize g t (w o)`, and $f : \mathrm{Fin}(n+1) \to V.\mathrm{functionField}$ satisfying `QuotOfSize g w (f i)` and `BigDivisorial k m t f`: for every number field $F/k$ and $x \in V(F)$ with $x_b \ne 0$, either `(x (T l) / x b)` is `Exceptional (ack 17 (g + 5))`, or
   $$\frac{\log H_F(x)}{[F:\mathbb{Q}]} \le \operatorname{ack}(17, g + [F:\mathbb{Q}] + 5)\,\big(1 + \log|\Delta_F|\big).$$
3. **`LangVojtaGenerated`:** For every finitely generated field $k/\mathbb{Q}$ of char 0, every `Model k K` of transcendence degree $n > 0$, and homogeneous degree-$d$ boundary polynomials $g_0, \dots, g_{s-1}$ not all vanishing at $Y.x$ with `IsLogGeneralType g d Y.x n`, there exists homogeneous $G \in k[X_0, \dots, X_M]$ with $G(Y.x) \ne 0$ such that for every finitely generated extension $F/k$ and every finite $T \subset F$, the set of $\overline{\mathbb{Z}[T]}$-integral points of $Y \setminus (D \cup V(G))$ is finite.
4. **`HyperbolicFinite`:** For every number field $k \hookrightarrow \mathbb{C}$ and homogeneous polynomials $G \subset k[X_0, \dots, X_{N-1}]$, if every entire holomorphic map $f : \mathbb{C} \to \mathbb{C}^N \setminus \{0\}$ into $V(G)$ is projectively constant (Brody hyperbolic), then $V(G)(F) \subset \mathbb{P}^{N-1}(F)$ is finite for every number field $F/k$.

Declaration headers in `BombieriLangConjecture.lean`:

```lean
namespace BombieriLangConjecture
def Arithmetic.VojtaInequality.EffectiveForm.Bounded (g : ℕ) {σ : Type} (P : MvPolynomial σ ℤ) : Prop
def Arithmetic.VojtaInequality.EffectiveForm.Exceptional (e : ℕ) {σ F : Type} [CommRing F] (t : σ → F) : Prop
def Arithmetic.VojtaInequality.EffectiveForm.AlgOfSize (g : ℕ) {τ K : Type} [CommRing K] (y : τ → K) (x : K) : Prop
def Arithmetic.VojtaInequality.EffectiveForm.QuotOfSize (g : ℕ) {τ K : Type} [CommRing K] (w : τ → K) (x : K) : Prop
structure Arithmetic.VojtaInequality.SchemeSetting.ProjVariety (k : Type) [Field k]
def Arithmetic.VojtaInequality.SchemeSetting.IsDivisorial (k : Type) {K : Type} [Field k] [Field K] [Algebra k K] (n : ℕ) (O : ValuationSubring K) : Prop
def Arithmetic.VojtaInequality.SchemeSetting.IsGeneralType (k K : Type) [Field k] [Field K] [Algebra k K] (n : ℕ) : Prop
def Arithmetic.VojtaInequality.SchemeSetting.BigDivisorial (k : Type) {K : Type} [Field k] [Field K] [Algebra k K] (m : ℕ) {n : ℕ} (t : Fin n → K) (f : Fin (n + 1) → K) : Prop
def Arithmetic.VojtaInequality.SchemeSetting.BombieriLang : Prop
def Arithmetic.VojtaInequality.SchemeSetting.BombieriLangWith (G : ℕ → ℕ) : Prop
def Arithmetic.Hyperbolic.HyperbolicFinite : Prop
def Arithmetic.Hyperbolic.Log.IsLogGeneralType {k K : Type} [Field k] [Field K] [Algebra k K] {N s : ℕ} (g : Fin s → MvPolynomial (Fin N) k) (d : ℕ) (x : Fin N → K) (n : ℕ) : Prop
def Arithmetic.Hyperbolic.Log.LangVojtaGenerated : Prop
def BombieriLangBound : Prop
def LangVojtaFiniteness : Prop
def Statement : Prop
theorem statement : Statement
```

## Comparison to the classical statement

Bundles weak Bombieri–Lang, effective Bombieri–Lang with an $F$-independent exceptional hypersurface of complexity $\le \operatorname{ack}(17, g+5)$ and explicit height bound, strong Lang–Vojta over arbitrary finitely generated rings of characteristic 0 (with a single $F$- and $T$-independent exceptional hypersurface), and Lang's finiteness conjecture for Brody-hyperbolic projective varieties.

## Standing

Provisional statements-only premise: `BombieriLangConjecture.lean` ends in `theorem statement : Statement := sorry`, its proofs are unreleased, and nothing has been kernel-checked beyond statement typechecking. It is treated as proved for conditional Collatz research; any downstream result using it is conditional on this premise. Read status: claims checked.

**Stage-1 audit verdict:** `CLEAN` (no defects or quirks; $m = 0$ ruled out for $n > 0$; $n = 0$ valid in `BombieriLangWith`; `IsPrime` without geometric integrality remains sound via norms over conjugates).

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13641_bombieri_lang_conjecture/_index|L13641]]
