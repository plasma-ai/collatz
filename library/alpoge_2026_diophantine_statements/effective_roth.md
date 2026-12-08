---
name: alpoge_2026_diophantine_statements/effective_roth
title: "effective_roth: Effective Roth theorem with quasi-polynomial degree dependence"
desc: |
  Provisional statements-only premise from Levent Alpöge's statements_only
  archive (EffectiveRoth.lean). Effective Roth theorem for real algebraic
  irrationals of degree e >= 2 with single-exponential threshold
  rothExplicitThreshold(e, n) = 2^(2^64 * (n+1)^6 * (floor(log_2(e(n+1))) + 2)^5).
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# effective_roth: Effective Roth theorem with quasi-polynomial degree dependence

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** File `EffectiveRoth.lean` (29 lines) in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`).

**Read status.** Claims checked: all definitions and quantifiers were audited against Mathlib (`Nat.log`, `Polynomial`) and typechecked in Lean 4; the archive contains only `theorem statement : Statement := sorry`, and no proof has been released or verified.

## Statement

For $e, n \in \mathbb{N}$ define
$$T(e, n) = \operatorname{rothExplicitThreshold}(e, n) = 2^{2^{64} (n+1)^6 (\lfloor \log_2(e(n+1)) \rfloor + 2)^5}.$$

`Statement` asserts: for every integer $n \ge 0$, every polynomial $f \in \mathbb{Z}[X]$ of degree $e \ge 2$ irreducible over $\mathbb{Q}$, every real root $\alpha \in \mathbb{R}$ of $f$, and all integers $x, y \in \mathbb{Z}$ with $y > 0$ satisfying
$$T(e, n) \cdot \left(1 + \log \sum_{i \in \operatorname{supp}(f)} |f_i|\right) \le \log y,$$
one has
$$y^{-2 - \frac{1}{n+1}} \;<\; \left|\alpha - \frac{x}{y}\right|.$$

Declaration headers in `EffectiveRoth.lean`:

```lean
namespace EffectiveRoth
def ExplicitBounds.RothTheorem.rothExplicitThreshold (e n : ℕ) : ℕ
def ExplicitBounds.RothTheorem.rpow_lt_abs_sub_of_rothExplicitThreshold : Prop
def Statement : Prop
theorem statement : Statement
```

## Comparison to the classical statement

Classical Roth's theorem (1955) is completely ineffective. Here the threshold $T(e, n)$ is single-exponential in $(n+1)^6 (\log(e(n+1)))^5$ and quasi-polynomial in the degree $e$ ($2^{O((\log e)^5)}$), sharply improving on `effective_ridout` at $S = \emptyset$ and on `effective_subspace` at $r = 2$ in degree dependence. Coprimality $\gcd(x, y) = 1$ is not assumed; scaling any rational $x'/y'$ up to the threshold gives $|\alpha - x'/y'| > \max(y', Y_0)^{-2 - \frac{1}{n+1}}$ unconditionally.

## Standing

Provisional statements-only premise: `EffectiveRoth.lean` ends in `theorem statement : Statement := sorry`, its proofs are unreleased, and nothing has been kernel-checked beyond statement typechecking. It is treated as proved for conditional Collatz research; any downstream result using it is conditional on this premise. Read status: claims checked.

**Stage-1 audit verdict:** `CLEAN` (no defects or quirks; `|α - x / y|` verified as real division, `e >= 2` and irreducibility force $\alpha \notin \mathbb{Q}$ and $\|f\|_1 \ge 2$).

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13651_effective_roth/_index|L13651]]
