---
name: alpoge_2026_diophantine_statements/abc_inequality_fields
title: "abc_inequality_fields: Effective number-field abc inequalities"
desc: |
  Provisional statements-only premise from Levent Alpöge's statements_only
  archive (AbcInequalityFields.lean). Conjunction of three effective
  number-field abc inequalities: all-degree and fixed-degree sharp forms
  with explicit tower constants, plus an all-degree form with radical slope
  1 + 1/(t+1) and polylogarithmic degree error.
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# abc_inequality_fields: Effective number-field abc inequalities

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** File `AbcInequalityFields.lean` (89 lines) in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`).

**Read status.** Claims checked: all definitions and quantifiers were audited against Mathlib (`Height.logHeight₁`, `NumberField.FinitePlace`, `NumberField.discr`) and typechecked in Lean 4; the archive contains only `theorem statement : Statement := sorry`, and no proof has been released or verified.

## Statement

Let $F$ be a number field (in `Type 0`) of degree $d = [F:\mathbb{Q}] \ge 1$ with ring of integers $\mathcal{O}_F$ and absolute discriminant $D_F \in \mathbb{Z} \setminus \{0\}$. For $x \in F$:

- The absolute logarithmic Weil height is
  $$h(x) = \frac{1}{d} \operatorname{logHeight}_1(x).$$
- The normalized logarithmic truncated radical of $(x, x - 1, 1)$ is
  $$\operatorname{rad}_F(x) = \frac{1}{d} \sum_{\substack{v \in M_F^0 \\ |x|_v \ne 1 \text{ or } |x-1|_v \ne 1}} \log N(\mathfrak{p}_v),$$
  where the finite sum runs over all maximal ideals $\mathfrak{p}_v$ of $\mathcal{O}_F$ at which $x$ and $x - 1$ are not both $v$-adic units.
- The iterated power-of-$2$ tower function is defined recursively by $\operatorname{tower}(0, m) = m$ and $\operatorname{tower}(h + 1, m) = 2^{\operatorname{tower}(h, m)}$.
- For $d \in \mathbb{N}$ and $\varepsilon, C \in \mathbb{R}$, `SharpInequalityAt d ε C` asserts that for every number field $F$ with $[F:\mathbb{Q}] = d$ and every $x \in F \setminus \{0, 1\}$,
  $$h(x) \le (1 + \varepsilon)\left(\operatorname{rad}_F(x) + \frac{\log |D_F|}{d}\right) + C.$$

`Statement` is the conjunction of three inequalities:

1. **`SharpInequalityAllDegrees`:** For all integers $d, n \ge 0$, `SharpInequalityAt` holds at $(d, \varepsilon, C_1(d, n))$ with $\varepsilon = \frac{1}{n+1}$ and
   $$C_1(d, n) = 2^{2^{2^{((d+3)!)^{80(d+1)} (n+2)^{d+1}}}}.$$
2. **`SharpInequalityFixedDegree`:** For all integers $d, n \ge 0$, `SharpInequalityAt` holds at $(d, \varepsilon, C_2(d, n))$ with $\varepsilon = \frac{1}{n+1}$ and
   $$C_2(d, n) = 2^{2^{((d+3)!)^{160} (n+2)^2}}.$$
3. **`InequalityFixedDegree` (all degrees uniform in radical slope):** For every integer $t \ge 0$, every number field $F$ (of any degree $d = [F:\mathbb{Q}]$), and every $x \in F \setminus \{0, 1\}$,
   $$h(x) \le \left(1 + \frac{1}{t+1}\right)\operatorname{rad}_F(x) + \operatorname{tower}\!\big(2,\, 2^{16}(t+2)\big)\!\left(\frac{\log |D_F|}{d} + (1 + \log d)^{2^{2^{13}(t+2)}}\right).$$

Declaration headers in `AbcInequalityFields.lean`:

```lean
namespace AbcInequalityFields
noncomputable def AbcStatement.absoluteLogHeight (x : F) : ℝ
noncomputable def AbcStatement.logarithmicRadical (x : F) : ℝ
def AbcStatement.tower : ℕ → ℕ → ℕ
def AbcStatement.SharpInequalityAt (d : ℕ) (ε C : ℝ) : Prop
def AbcStatement.SharpInequalityAllDegrees : Prop
def Arithmetic.FixedDegree.SharpInequalityFixedDegree : Prop
def Arithmetic.AllDegreesForm.BoundedDegree.InequalityFixedDegree : Prop
def Statement : Prop
theorem statement : Statement
```

## Comparison to the classical statement

Writing $x = a/c$ for $a + b = c$ gives $x - 1 = -b/c$, so the condition $|x|_v \ne 1$ or $|x-1|_v \ne 1$ selects the finite places where $|a|_v, |b|_v, |c|_v$ are not all equal. The coefficient $1$ on $\frac{\log |D_F|}{d}$ matches the sharp Elkies–Vojta–Masser–Oesterlé number-field $abc$ conjecture on $\mathbb{P}^1 \setminus \{0, 1, \infty\}$. Conjuncts 1 and 2 upgrade this to explicit doubly/triply exponential constants in $d$ and $n$, while Conjunct 3 removes the degree dependence from the radical slope $1 + \frac{1}{t+1}$ at the cost of a $\operatorname{tower}(2, 2^{16}(t+2))$ multiplier on $\frac{\log |D_F|}{d}$ and a polylogarithmic-in-$d$ error term.

## Standing

Provisional statements-only premise: `AbcInequalityFields.lean` ends in `theorem statement : Statement := sorry`, its proofs are unreleased, and nothing has been kernel-checked beyond statement typechecking. It is treated as proved for conditional Collatz research; any downstream result using it is conditional on this premise. Read status: claims checked.

**Stage-1 audit notes (`MINOR QUIRK`):**

- **Strict redundancy:** For every $d \ge 1$ and $n \ge 0$, $C_2(d, n) < C_1(d, n)$ (at $d = 1$, $C_1(1, n) = 2^{C_2(1, n)} > C_2(1, n)$; for $d \ge 2$, the inner exponent is already strictly larger), and at $d = 0$ both are vacuous since $[F:\mathbb{Q}] \ge 1$. Hence Conjunct 2 strictly implies Conjunct 1.
- **Misleading declaration name:** Conjunct 3 is named `Arithmetic.AllDegreesForm.BoundedDegree.InequalityFixedDegree`, even though it quantifies over all number fields $F$ without a degree bound.

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13636_abc_inequality_fields/_index|L13636]]
