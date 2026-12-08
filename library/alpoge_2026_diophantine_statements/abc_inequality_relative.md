---
name: alpoge_2026_diophantine_statements/abc_inequality_relative
title: "abc_inequality_relative: Relative and all-degree effective abc inequalities"
desc: |
  Provisional statements-only premise from Levent Alpöge's statements_only
  archive (AbcInequalityRelative.lean). Conjunction of three number-field abc
  inequalities: fixed-relative-degree form over a base field k, all-degree
  slope 2 + 1/(t+1) form with single-exponential additive constant, and
  all-degree slope 1 + 1/(t+1) form with doubly exponential discriminant slope.
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# abc_inequality_relative: Relative and all-degree effective abc inequalities

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** File `AbcInequalityRelative.lean` (72 lines) in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`).

**Read status.** Claims checked: all definitions and quantifiers were audited against Mathlib and typechecked in Lean 4; the archive contains only `theorem statement : Statement := sorry`, and no proof has been released or verified.

## Statement

With the absolute logarithmic Weil height $h(x)$ and normalized logarithmic truncated radical $\operatorname{rad}_F(x)$ defined identically to `abc_inequality_fields`, `Statement` is the conjunction of three inequalities:

1. **`RelativeForm` (`AbcRelativeFixedDegree`):** For all integers $r, n \ge 0$, all number fields $k$ and $F$ (in `Type 0`) with an algebra structure $[F : k] = r$, and every $x \in F \setminus \{0, 1\}$,
   $$h(x) \le \left(1 + \frac{1}{n+1}\right)\!\left(\operatorname{rad}_F(x) + \frac{\log |D_F|}{[F:\mathbb{Q}]}\right) + C(r, n)\!\left(\frac{\log |D_k|}{[k:\mathbb{Q}]} + \big(1 + \log [k:\mathbb{Q}]\big)^{E(r, n)}\right),$$
   where $E(r, n) = 2^{((r+3)!)^{160}(n+2)^2}$ and $C(r, n) = 2^{E(r, n)} = 2^{2^{((r+3)!)^{160}(n+2)^2}}$.
2. **`SlopeTwoExplicit`:** For every integer $t \ge 0$, every number field $F$ of degree $d = [F:\mathbb{Q}]$, and every $x \in F \setminus \{0, 1\}$,
   $$h(x) \le \left(2 + \frac{1}{t+1}\right)\!\left(\operatorname{rad}_F(x) + \frac{\log |D_F|}{d}\right) + 2^{(4096(t+1))^{864}} (1 + \log d)^{2^{60}}.$$
3. **`SlopeOneExplicit`:** For every integer $t \ge 0$, every number field $F$ of degree $d = [F:\mathbb{Q}]$, and every $x \in F \setminus \{0, 1\}$,
   $$h(x) \le \left(1 + \frac{1}{t+1}\right)\operatorname{rad}_F(x) + 2^{2^{13}(t+2)} \frac{\log |D_F|}{d} + 2^{2^{2^{16}(t+2)}} (1 + \log d)^{2^{2^{13}(t+2)}}.$$

Declaration headers in `AbcInequalityRelative.lean`:

```lean
namespace AbcInequalityRelative
noncomputable def AbcStatement.absoluteLogHeight (x : F) : ℝ
noncomputable def AbcStatement.logarithmicRadical (x : F) : ℝ
def Arithmetic.RelativeForm.RelativeAt (r n C E : ℕ) : Prop
def Arithmetic.FixedDegree.AbcRelativeFixedDegree : Prop
def Arithmetic.ConstantSlope.AllFieldsAt (A B : ℝ) (C E : ℕ) : Prop
def Arithmetic.ConstantSlope.SlopeTwoWith (C : ℕ → ℕ) (E : ℕ) : Prop
def Arithmetic.ConstantSlope.SlopeOneWith (B C E : ℕ → ℕ) : Prop
def Arithmetic.ConstantSlope.SlopeTwoExplicit : Prop
def Arithmetic.ConstantSlope.SlopeOneExplicit : Prop
def RelativeForm : Prop
def AllDegrees : Prop
def Statement : Prop
theorem statement : Statement
```

## Comparison to the classical statement

Specializing `RelativeForm` to $k = \mathbb{Q}$ ($\log |D_\mathbb{Q}| = 0$, $\log 1 = 0$) recovers `SharpInequalityFixedDegree` from `abc_inequality_fields` verbatim. Over an arbitrary base field $k$, it isolates the dependence on $k$ while retaining the sharp slope $1 + \frac{1}{n+1}$ on $\operatorname{rad}_F(x) + \frac{\log|D_F|}{[F:\mathbb{Q}]}$. `SlopeOneExplicit` strictly dominates Conjunct 3 of `abc_inequality_fields` by reducing the discriminant coefficient from $2^{2^{2^{16}(t+2)}}$ to $2^{2^{13}(t+2)}$. `SlopeTwoExplicit` trades radical slope $1 + \varepsilon$ for $2 + \varepsilon$ to achieve a single-exponential additive constant $2^{(4096(t+1))^{864}}$ and fixed log-degree exponent $2^{60}$.

## Standing

Provisional statements-only premise: `AbcInequalityRelative.lean` ends in `theorem statement : Statement := sorry`, its proofs are unreleased, and nothing has been kernel-checked beyond statement typechecking. It is treated as proved for conditional Collatz research; any downstream result using it is conditional on this premise. Read status: claims checked.

**Stage-1 audit verdict:** `CLEAN` (no defects or quirks; `[Algebra k F]` forces $r = [F:k] \ge 1$ so $r = 0$ is vacuous; real division and right-associativity of `^` verified).

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13638_abc_inequality_relative/_index|L13638]]
