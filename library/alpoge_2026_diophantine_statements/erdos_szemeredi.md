---
name: alpoge_2026_diophantine_statements/erdos_szemeredi
title: "erdos_szemeredi: Effective Erdős–Szemerédi sum-product bounds over number fields"
desc: |
  Provisional statements-only premise from Levent Alpöge's statements_only
  archive (ErdosSzemeredi.lean). Effective 3-set asymmetric and h-fold
  Erdős-Szemerédi sum-product inequalities over number fields of degree <= d,
  with explicit tower-9 thresholds and constants.
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# erdos_szemeredi: Effective Erdős–Szemerédi sum-product bounds over number fields

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** File `ErdosSzemeredi.lean` (65 lines) in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`).

**Read status.** Claims checked: all definitions and quantifiers were audited against Mathlib and typechecked in Lean 4; the archive contains only `theorem statement : Statement := sorry`, and no proof has been released or verified.

## Statement

For a finite set $A \subset F$ and $h \in \mathbb{N}$, let $\mathrm{sums}_h(A) = \{a_1 + \dots + a_h : a_i \in A\}$ and $\mathrm{prods}_h(A) = \{a_1 \cdots a_h : a_i \in A\}$. Let $\operatorname{tower}(0, x) = x$ and $\operatorname{tower}(k+1, x) = 2^{\operatorname{tower}(k, x)}$.

`Statement` is the conjunction of two inequalities:

1. **`ThreeSets`:** For all integers $d, n \ge 0$, every number field $F$ (in `Type 0`) with $[F:\mathbb{Q}] \le d$, all nonempty finite sets $A, B, C \subset F$ with $0 \notin A$ and $0 \notin C$, and every integer $N \in \mathbb{N}$ satisfying $|A|, |B|, |C| \le N$ and $N \ge \operatorname{tower}(9,\, 10^9(n+1)^2 + d)$,
   $$|A|\cdot|B|\cdot N^{-\frac{1}{n+1}} < |A + B| \qquad \text{or} \qquad |A|\cdot|C|\cdot N^{-\frac{1}{n+1}} < |A \cdot C|.$$
2. **`ManyTerms`:** For all integers $h \ge 2$ and $d, n \ge 0$, every number field $F$ (in `Type 0`) with $[F:\mathbb{Q}] \le d$, and every nonempty finite set $A \subset F$,
   $$|A|^{h - \frac{1}{n+1}} \;\le\; \operatorname{tower}\!\big(9,\, 10^9 h^4 (n+1)^2 + d + 1\big) \cdot \max\big(|\mathrm{sums}_h(A)|,\; |\mathrm{prods}_h(A)|\big).$$

Declaration headers in `ErdosSzemeredi.lean`:

```lean
namespace ErdosSzemeredi
noncomputable def Corollaries.SumProduct.sums {F : Type} [AddCommMonoid F] (h : ℕ) (A : Finset F) : Finset F
noncomputable def Corollaries.SumProduct.prods {F : Type} [CommMonoid F] (h : ℕ) (A : Finset F) : Finset F
def AbcStatement.tower : ℕ → ℕ → ℕ
def Corollaries.SumProduct.ExplicitConstantsForm.SumProductWith (N₀ : ℕ → ℕ → ℕ) : Prop
def Corollaries.SumProduct.ExplicitConstantsForm.ManyFoldWith (c : ℕ → ℕ → ℕ → ℕ) : Prop
def Corollaries.SumProduct.ExplicitConstantsForm.ThreeSets : Prop
def Corollaries.SumProduct.ExplicitConstantsForm.ManyTerms : Prop
def Statement : Prop
theorem statement : Statement
```

## Comparison to the classical statement

Matches the 1983 Erdős–Szemerédi sum-product conjecture (both the 3-set asymmetric generalization and the $h$-fold version) over number fields of bounded degree $[F:\mathbb{Q}] \le d$, upgraded to effective `tower 9` thresholds and constants. The $d$-dependence naturally controls roots of unity $\mu_M \subset F$ via $\varphi(M) \le d$.

## Standing

Provisional statements-only premise: `ErdosSzemeredi.lean` ends in `theorem statement : Statement := sorry`, its proofs are unreleased, and nothing has been kernel-checked beyond statement typechecking. It is treated as proved for conditional Collatz research; any downstream result using it is conditional on this premise. Read status: claims checked.

**Stage-1 audit verdict:** `CLEAN` (no defects or quirks; $0 \notin A, C$ properly blocks trivial collapse in `ThreeSets`; omitting $0 \notin A$ in `ManyTerms` is harmless; real division verified in both exponents).

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13654_erdos_szemeredi/_index|L13654]]
