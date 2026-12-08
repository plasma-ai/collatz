---
name: alpoge_2026_diophantine_statements/effective_subspace
title: "effective_subspace: Effective Subspace Theorem with explicit hyperplane height bound"
desc: |
  Provisional statements-only premise from Levent Alpöge's statements_only
  archive (EffectiveSubspace.lean). Effective Schmidt Subspace Theorem with
  single-exponential height threshold singleBound(r, R, d, n) and explicit
  hyperplane height bound h_proj(y) <= 4^r (r+1)^2 (1 + h(L)) independent of
  T, D_K, and n.
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# effective_subspace: Effective Subspace Theorem with explicit hyperplane height bound

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** File `EffectiveSubspace.lean` (77 lines) in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`).

**Read status.** Claims checked: all definitions and quantifiers were audited against Mathlib (`NumberField.InfinitePlace`, `NumberField.FinitePlace`, `NumberField.discr`) and typechecked in Lean 4; the archive contains only `theorem statement : Statement := sorry`, and no proof has been released or verified.

## Statement

Let $K$ be a number field (in `Type 0`) of degree $d = [K:\mathbb{Q}]$. For $x \in K^r \setminus \{0\}$ ($r \ge 2$):

- `infiniteNorm w x` $= \|x\|_w = \max_{i \in \mathrm{Fin}\,r} |x_i|_w$ and `finiteNorm v x` $= \|x\|_v = \max_{i \in \mathrm{Fin}\,r} |x_i|_v$.
- `relativeLogHeight x` is the **multiplicative** relative projective height
  $$H_K(x) = \left(\prod_{w \mid \infty} \|x\|_w^{w.\mathrm{mult}}\right) \cdot \prod_{v \nmid \infty} \|x\|_v \ge 1.$$
- `affineHeight x` is the **projective** absolute logarithmic height
  $$h_{\mathrm{proj}}(x) = \frac{1}{d} \log H_K(x) \ge 0.$$
- `formHeight l` is the true **affine** absolute logarithmic height $h_{\mathrm{aff}}(l) = h_{\mathrm{proj}}(1, l_0, \dots, l_{r-1}) \ge 0$.
- For a list $L : \mathrm{Fin}\,R \to K^r$ of $R$ linear forms, `listHeight L` $= h(L) = \max_{j \in \mathrm{Fin}\,R} h_{\mathrm{aff}}(L_j)$.
- Given a finite set $T$ of finite places of $K$ and index selections $f_I : M_K^\infty \to (\mathrm{Fin}\,r \to \mathrm{Fin}\,R)$ and $f_F : M_K^0 \to (\mathrm{Fin}\,r \to \mathrm{Fin}\,R)$:
  - `Frames L T fI fF` holds iff $\{L_{f_I(w, i)}\}_{i=0}^{r-1}$ is $K$-linearly independent for every infinite place $w$ and $\{L_{f_F(v, i)}\}_{i=0}^{r-1}$ is $K$-linearly independent for every $v \in T$.
  - `leftHandSide L T fI fF x` is the Schmidt product
    $$\Lambda(x) = \left(\prod_{w \mid \infty} \prod_{i=0}^{r-1} \left(\frac{|L_{f_I(w,i)} \cdot x|_w}{\|x\|_w}\right)^{w.\mathrm{mult}}\right) \cdot \prod_{v \in T} \prod_{i=0}^{r-1} \frac{|L_{f_F(v,i)} \cdot x|_v}{\|x\|_v}.$$
- Define the single-exponential threshold function (`singleBound`, with parameters `(r, R, d, n)`):
  $$B(r, R, d, n) = 2^{(16(r + R + 1))^{3r + 70} (d + 1)^7 (n + 1)^6 (\lfloor \log_2((d+1)(n+1)) \rfloor + 1)^7}.$$

`Statement` asserts: for all $r, R, n \in \mathbb{N}$ with $r \ge 2$, every number field $K$ of degree $d = [K:\mathbb{Q}]$, every $L : \mathrm{Fin}\,R \to K^r$, every finite set $T$ of finite places of $K$, every pair of frame maps $(f_I, f_F)$ satisfying `Frames L T fI fF`, and every $x \in K^r \setminus \{0\}$ such that:

1. $\Lambda(x) \le \exp\!\left(-\big(r + \frac{1}{n+1}\big) d \, h_{\mathrm{proj}}(x)\right) = H_K(x)^{-(r + \frac{1}{n+1})}$, and
2. $B(r, R, d, n) \cdot \left(1 + h(L) + \log |D_K| + \sum_{v \in T} \log N(\mathfrak{p}_v)\right) < h_{\mathrm{proj}}(x)$,

there exists $y \in K^r \setminus \{0\}$ such that
$$y \cdot x = 0 \qquad \text{and} \qquad h_{\mathrm{proj}}(y) \le 4^r (r + 1)^2 (1 + h(L)).$$

Declaration headers in `EffectiveSubspace.lean`:

```lean
namespace EffectiveSubspace
noncomputable def Arithmetic.Roth.Subspace.infiniteNorm (w : InfinitePlace K) (x : Fin n → K) : ℝ
noncomputable def Arithmetic.Roth.Subspace.finiteNorm (v : FinitePlace K) (x : Fin n → K) : ℝ
noncomputable def Arithmetic.Roth.Subspace.relativeLogHeight (x : Fin n → K) : ℝ
noncomputable def Arithmetic.Roth.Subspace.affineHeight (x : Fin n → K) : ℝ
noncomputable def Arithmetic.Roth.Subspace.formHeight (l : Fin n → K) : ℝ
noncomputable def Arithmetic.Roth.Subspace.listHeight {R : ℕ} (L : Fin R → Fin n → K) : ℝ
noncomputable def Arithmetic.Roth.Subspace.leftHandSide {R : ℕ} (L : Fin R → Fin n → K)
    (T : Finset (FinitePlace K)) (fI : InfinitePlace K → Fin n → Fin R)
    (fF : FinitePlace K → Fin n → Fin R) (x : Fin n → K) : ℝ
def Arithmetic.Roth.Subspace.Frames {R : ℕ} (L : Fin R → Fin n → K) (T : Finset (FinitePlace K))
    (fI : InfinitePlace K → Fin n → Fin R) (fF : FinitePlace K → Fin n → Fin R) : Prop
def Arithmetic.Roth.Subspace.singleBound (n R d t : ℕ) : ℕ
def ExplicitBounds.SubspaceTheorem.exists_hyperplane_of_singleBound : Prop
def Statement : Prop
theorem statement : Statement
```

## Comparison to the classical statement

Classical Schmidt's Subspace Theorem (1972) and Evertse–Schlickewei (2002) are completely ineffective: they bound the number of exceptional hyperplanes but neither the height of those hyperplanes nor the height threshold for points outside them. This statement supplies both an explicit single-exponential height threshold linear in $1 + h(L) + \log |D_K| + \sum_{v \in T} \log N(\mathfrak{p}_v)$ and an explicit hyperplane height bound $h_{\mathrm{proj}}(y) \le 4^r (r+1)^2 (1 + h(L))$ independent of $T$, $D_K$, and $n$. At $r = 2$, $y \cdot x = 0$ forces $h_{\mathrm{proj}}(y) = h_{\mathrm{proj}}(x) > B(2, R, d, n)(1 + h(L)) > 144(1 + h(L))$, ruling out any solution and recovering an effective 2-variable Ridout/Subspace Theorem.

## Standing

Provisional statements-only premise: `EffectiveSubspace.lean` ends in `theorem statement : Statement := sorry`, its proofs are unreleased, and nothing has been kernel-checked beyond statement typechecking. It is treated as proved for conditional Collatz research; any downstream result using it is conditional on this premise. Read status: claims checked.

**Stage-1 audit notes (`MINOR QUIRK`):**

- **Misleading identifier names (IMPORTANT):** `relativeLogHeight` is *multiplicative* ($H_K(x)$, not $\log H_K(x)$), and `affineHeight` is *projective* ($h_{\mathrm{proj}}(x)$, scale-invariant, not $h(1, x)$). Only `formHeight` prepends `1` via `Fin.cons 1 l` to produce a true affine height.
- **Parameter renaming:** `singleBound (n R d t)` uses `n` for dimension `r` and `t` for precision index `n`.

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]]
