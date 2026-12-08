---
name: alpoge_2026_diophantine_statements/four_term_equation
title: "four_term_equation: Uniform height bound for four-term diagonal Fermat equations"
desc: |
  Provisional statements-only premise from Levent Alpöge's statements_only
  archive (FourTermEquation.lean). Uniform effective height bound for
  sum_{i=0}^3 c_i x_i^N = 0 off the trivial lines over any number field F
  for all N >= 7 with N != 8, using Ackermann level-13 constants.
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# four_term_equation: Uniform height bound for four-term diagonal Fermat equations

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** File `FourTermEquation.lean` (39 lines) in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`).

**Read status.** Claims checked: all definitions and quantifiers were audited against Mathlib (`Height.logHeight`, `Computability.ack`, `NumberField.discr`) and typechecked in Lean 4; the archive contains only `theorem statement : Statement := sorry`, and no proof has been released or verified.

## Statement

For a number field $F$ (in `Type 0`) of degree $d = [F:\mathbb{Q}]$ and a predicate $P$ on finite primes $v$ of $\mathcal{O}_F$, define $\operatorname{count}(P) = \sum_{v : P(v)} \log N(\mathfrak{p}_v)$ (unnormalized by $d$). Let $\operatorname{logHeight}(x) = d \cdot h_{\mathrm{proj}}(x)$ be Mathlib's relative projective logarithmic height, and let $c^{-1} = (c_0^{-1}, c_1^{-1}, c_2^{-1}, c_3^{-1})$ be the pointwise inverse.

`Statement` asserts: for every number field $F$ of degree $d = [F:\mathbb{Q}]$, every integer $N \ge 7$ with $N \ne 8$, and all quadruples $c, x \in F^4$ such that:

1. $c_i \ne 0$ for all $i \in \{0, 1, 2, 3\}$,
2. $\sum_{i=0}^3 c_i x_i^N = 0$, and
3. $c_i x_i^N + c_j x_j^N \ne 0$ for all $i \ne j$ ("off the trivial lines"),

one has
$$N \cdot \operatorname{logHeight}(x) \;\le\; \operatorname{logHeight}(c^{-1}) + \operatorname{ack}(13, 28) \cdot \sum_{\substack{v \in M_F^0 \\ \exists i,\, |c_i|_v \ne 1}} \log N(\mathfrak{p}_v) + \operatorname{ack}(13, d + 29) \cdot \big(1 + \log |D_F|\big).$$

Declaration headers in `FourTermEquation.lean`:

```lean
namespace FourTermEquation
noncomputable def Arithmetic.LevelSeven.NumberFieldForm.count {F : Type} [Field F] [NumberField F]
    (P : HeightOneSpectrum (𝓞 F) → Prop) : ℝ
def Arithmetic.PlaneOctic.HeightLe {F : Type} [Field F] [NumberField F] (n N : ℕ) (c x : Fin 4 → F) : Prop
def Arithmetic.PlaneOctic.OffLines : Prop
def Bound : Prop
def Statement : Prop
theorem statement : Statement
```

## Comparison to the classical statement

This is an effective Bombieri–Lang / Vojta height bound for diagonal Fermat surfaces $S_N: \sum_{i=0}^3 c_i x_i^N = 0$ off the trivial lines, uniform in all $N \ge 7$ with $N \ne 8$. The term $\operatorname{logHeight}(c^{-1})$ with exact coefficient $1$ is mathematically essential (from $x^N = c^{-1} \cdot (c x^N)$); replacing $c^{-1}$ by $c$ with coefficient $1$ would be false. Hypothesis (3) allows at most one coordinate $x_i = 0$, so the statement also covers the 3-term generalized Fermat equation $c_0 x_0^N + c_1 x_1^N + c_2 x_2^N = 0$. For $c = (1, 1, 1, -1)$ over $\mathbb{Q}$, it implies asymptotic Euler's 4-term sum-of-powers conjecture for $N > \operatorname{ack}(13, 30) / \log 2$.

## Standing

Provisional statements-only premise: `FourTermEquation.lean` ends in `theorem statement : Statement := sorry`, its proofs are unreleased, and nothing has been kernel-checked beyond statement typechecking. It is treated as proved for conditional Collatz research; any downstream result using it is conditional on this premise. Read status: claims checked.

**Stage-1 audit notes (`MINOR QUIRK`):**

- **Omitted degree $N = 8$:** The hypothesis `7 ≤ N → N ≠ 8` leaves a single-degree hole at $N = 8$, despite living in `namespace Arithmetic.PlaneOctic`.
- **Ackermann level 13:** `ack 13 28` and `ack 13 (d + 29)` are non-primitive-recursive, making explicit thresholds purely theoretical.

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13656_four_term_equation/_index|L13656]]
