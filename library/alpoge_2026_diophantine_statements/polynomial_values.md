---
name: alpoge_2026_diophantine_statements/polynomial_values
title: "polynomial_values: Landau value-density bound and sector Fueter–Pólya theorems"
desc: |
  Provisional statements-only premise from Levent Alpöge's statements_only
  archive (PolynomialValues.lean). Conjunction of three bivariate polynomial
  theorems: O(N / sqrt(log N)) value density for polynomials bounded below on
  Z^2, degree-2 rigidity for bijections from any real lattice sector onto N,
  and rational-slope rigidity for sector packings y <= alpha x.
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# polynomial_values: Landau value-density bound and sector Fueter–Pólya theorems

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** File `PolynomialValues.lean` (58 lines) in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`).

**Read status.** Claims checked: all definitions and quantifiers were audited against Mathlib and typechecked in Lean 4; the archive contains only `theorem statement : Statement := sorry`, and no proof has been released or verified.

## Statement

`Statement` is the conjunction of three theorems for bivariate polynomials:

1. **`FewValues` (`FewIfBelow`):** For every polynomial $f \in \mathbb{Q}[X, Y]$ whose image $f(\mathbb{Z} \times \mathbb{Z}) \subset \mathbb{Q}$ is bounded below, there exists $C \in \mathbb{R}$ such that for every real $N \ge 2$ and every finite set $T \subset f(\mathbb{Z} \times \mathbb{Z})$ with $|r| \le N$ for all $r \in T$,
   $$|T| \;\le\; \frac{C N}{\sqrt{\log N}}.$$
2. **`AnySector.DegreeTwo`:** For all reals $s < t$, let $S_{s, t} = \{(r \cos\theta, r \sin\theta) : r \ge 0,\; s \le \theta \le t\} \subset \mathbb{R}^2$. If $f \in \mathbb{R}[X, Y]$ maps $\{(x, y) \in \mathbb{Z}^2 : (x, y) \in S_{s, t}\}$ bijectively onto $\mathbb{N} \subset \mathbb{R}$, then $\deg(f) = 2$.
3. **`SectorPacking.SectorPacking`:** For every real $\alpha > 0$, if $f \in \mathbb{R}[X, Y]$ maps $\{(x, y) \in \mathbb{N}^2 : y \le \alpha x\}$ bijectively onto $\mathbb{N} \subset \mathbb{R}$, then $\deg(f) = 2$ and $\alpha \in \mathbb{Q}$ (`¬ Irrational α`).

Declaration headers in `PolynomialValues.lean`:

```lean
namespace PolynomialValues
abbrev Arithmetic.Deduction.BinaryValues.BinaryPolynomial : Type
noncomputable def Arithmetic.Deduction.BinaryValues.evaluation (f : BinaryPolynomial) (z : ℚ × ℚ) : ℚ
noncomputable def Arithmetic.Deduction.BinaryValues.integerEvaluation (f : BinaryPolynomial) (z : ℤ × ℤ) : ℚ
def Arithmetic.Deduction.BinaryValues.LandauFew (f : BinaryPolynomial) : Prop
def Arithmetic.Deduction.BinaryValues.FewIfBelow : Prop
def Arithmetic.Deduction.SectorPacking.SectorPacking : Prop
def Arithmetic.Deduction.AnySector.sector (s t : ℝ) : Set (ℝ × ℝ)
def Arithmetic.Deduction.AnySector.DegreeTwo : Prop
def FewValues : Prop
def Sectors : Prop
def Statement : Prop
theorem statement : Statement
```

## Comparison to the classical statement

`FewIfBelow` generalizes Landau's (1908) and Bernays's (1912) $O(N/\sqrt{\log N})$ value-count theorem for positive definite binary quadratic forms to all bivariate rational polynomials bounded below on $\mathbb{Z}^2$ (with non-effective constant $C = C(f)$). `DegreeTwo` and `SectorPacking` generalize the Fueter–Pólya conjecture (1923) from $\mathbb{N}^2$ to arbitrary real lattice sectors, additionally proving that any polynomial packing of $\{(x, y) \in \mathbb{N}^2 : y \le \alpha x\}$ forces $\alpha \in \mathbb{Q}$.

## Standing

Provisional statements-only premise: `PolynomialValues.lean` ends in `theorem statement : Statement := sorry`, its proofs are unreleased, and nothing has been kernel-checked beyond statement typechecking. It is treated as proved for conditional Collatz research; any downstream result using it is conditional on this premise. Read status: claims checked.

**Stage-1 audit verdict:** `CLEAN` (no defects or quirks; $N \ge 2$ guards $\sqrt{\log N} > 0$, $s < t$ and $\alpha > 0$ exclude degenerate 1D rays; only a harmless `dupNamespace` linter warning on line 29).

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13662_polynomial_values/_index|L13662]]
