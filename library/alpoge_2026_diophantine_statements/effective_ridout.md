---
name: alpoge_2026_diophantine_statements/effective_ridout
title: "effective_ridout: Effective S-adic Ridout theorem"
desc: |
  Provisional statements-only premise from Levent Alpöge's statements_only
  archive (EffectiveRidout.lean). Effective Ridout bound for S-adic
  rational approximation to real algebraic irrationals of degree d >= 2,
  with explicit threshold ridoutExplicit(d, t).
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# effective_ridout: Effective S-adic Ridout theorem

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** File `EffectiveRidout.lean` (55 lines) in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`).

**Read status.** Claims checked: all definitions and quantifiers were audited against Mathlib (`padicNorm`, `Polynomial`) and typechecked in Lean 4; the archive contains only `theorem statement : Statement := sorry`, and no proof has been released or verified.

## Statement

For $f \in \mathbb{Z}[X]$ define $\|f\|_1 = \sum_{i \in \operatorname{supp}(f)} |f_i|$ (`coefficientNorm f`), and for a finite set $S$ of natural numbers define $\operatorname{logSum}(S) = \sum_{\ell \in S} \log \ell$. Define the explicit threshold
$$C(d, t) = \operatorname{ridoutExplicit}(d, t) = 2^{\left((d + t + 2)^{(2d + 4)^{24(t+1)^2 + 2}} + 2\right)^{16000}}.$$

`Statement` asserts: for all integers $d \ge 2$ and $t \ge 0$, every polynomial $f \in \mathbb{Z}[X]$ of degree $d$ whose image in $\mathbb{Q}[X]$ is irreducible, every real root $\alpha \in \mathbb{R}$ of $f$, every finite set $S$ of primes, and all coprime integers $x, y \in \mathbb{Z}$ with $x \ne 0$ and $y > 0$ satisfying
$$C(d, t) \cdot \left(1 + \log \|f\|_1 + \sum_{\ell \in S} \log \ell\right) \le \log y,$$
one has
$$y^{-2 - \frac{1}{t+1}} \;<\; \left|\alpha - \frac{x}{y}\right| \cdot \prod_{\ell \in S} |x|_\ell |y|_\ell,$$
where $|q|_\ell = \operatorname{padicNorm}\;\ell\;q = \ell^{-v_\ell(q)}$ for $q \in \mathbb{Q}^\times$.

Declaration headers in `EffectiveRidout.lean`:

```lean
namespace EffectiveRidout
noncomputable def Arithmetic.Roth.coefficientNorm (f : Polynomial ℤ) : ℝ
noncomputable def Arithmetic.Roth.logSum (S : Finset ℕ) : ℝ
def Arithmetic.Roth.RidoutBound (d : ℕ) (ε C : ℝ) : Prop
def Arithmetic.Roth.RidoutWith (C : ℕ → ℕ → ℕ) : Prop
def Arithmetic.Roth.ridoutExplicit (d t : ℕ) : ℕ
def Arithmetic.Roth.ridoutWith_explicit : Prop
def Statement : Prop
theorem statement : Statement
```

## Comparison to the classical statement

Classical Ridout (1957) gives an ineffective constant $c(\alpha, S, \varepsilon) > 0$ such that $|\alpha - x/y| \prod_{p \in P} |x|_p \prod_{q \in Q} |y|_q > c \max(|x|, y)^{-2-\varepsilon}$. This statement upgrades it to an effective threshold `ridoutExplicit d t` with strict inequality and multiplicative constant $1$ above the threshold, using a single prime set $S$ for both $x$ and $y$ (which strictly implies the two-set form since $|x|_q, |y|_p \le 1$ for $x, y \in \mathbb{Z}$). Using $y^{-2-\varepsilon}$ instead of $\max(|x|, y)^{-2-\varepsilon}$ is equivalent above the threshold because the threshold forces $y^\varepsilon > |\alpha| + 1$.

## Standing

Provisional statements-only premise: `EffectiveRidout.lean` ends in `theorem statement : Statement := sorry`, its proofs are unreleased, and nothing has been kernel-checked beyond statement typechecking. It is treated as proved for conditional Collatz research; any downstream result using it is conditional on this premise. Read status: claims checked.

**Stage-1 audit verdict:** `CLEAN` (no defects or quirks; `|α - x / y|` verified as real division, `x ≠ 0` excludes `padicNorm l 0 = 0`, `S = ∅` recovers effective Roth).

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13650_effective_ridout/_index|L13650]]
