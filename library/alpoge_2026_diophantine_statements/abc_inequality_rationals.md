---
name: alpoge_2026_diophantine_statements/abc_inequality_rationals
title: "abc_inequality_rationals: Effective abc inequality over the rationals"
desc: |
  Provisional statements-only premise from Levent Alpöge's statements_only
  archive (AbcInequalityRationals.lean). Effective Masser-Oesterlé abc
  inequality over Z with explicit triple-exponential constant
  tower(3, 12n + 90) at exponent 1 + 1/(n+1).
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# abc_inequality_rationals: Effective abc inequality over the rationals

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** File `AbcInequalityRationals.lean` (51 lines) in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`).

**Read status.** Claims checked: all definitions and quantifiers were audited against Mathlib and typechecked in Lean 4; the archive contains only `theorem statement : Statement := sorry`, and no proof has been released or verified.

## Statement

For $m \in \mathbb{N}$, define the radical `naturalRadical m` $= \operatorname{rad}(m) = \prod_{p \in \mathrm{primeFactors}(m)} p$ (with $\operatorname{rad}(0) = \operatorname{rad}(1) = 1$), and define $\operatorname{tower}(0, x) = x$, $\operatorname{tower}(h + 1, x) = 2^{\operatorname{tower}(h, x)}$.

`Statement` asserts: for every integer $n \ge 0$ and all positive integers $a, b, c \in \mathbb{N}$ with $a > 0$, $b > 0$, $\gcd(a, b) = 1$, and $a + b = c$,
$$c \;\le\; \operatorname{tower}(3,\, 12n + 90) \cdot \operatorname{rad}(abc)^{1 + \frac{1}{n+1}},$$
where $\operatorname{tower}(3, 12n + 90) = 2^{2^{2^{12n+90}}}$.

Declaration headers in `AbcInequalityRationals.lean`:

```lean
namespace AbcInequalityRationals
def AbcStatement.naturalRadical (m : ℕ) : ℕ
def AbcStatement.NaturalInequalityAt (ε K : ℝ) : Prop
def AbcStatement.tower : ℕ → ℕ → ℕ
def AbcStatement.AbcInequality : Prop
def Statement : Prop
theorem statement : Statement
```

## Comparison to the classical statement

This is an exact match to the classical Masser–Oesterlé $abc$ conjecture over $\mathbb{Z}$, upgraded to an effective bound with explicit triple-exponential constant $K(n) = 2^{2^{2^{12n+90}}}$. Quantifying $\varepsilon = \frac{1}{n+1}$ over $n \in \mathbb{N}$ implies the inequality for every real $\varepsilon > 0$ (take $n = \lfloor 1/\varepsilon \rfloor$, valid since $\operatorname{rad}(abc) \ge 2$). Positive-integer triples $a + b = c$ are equivalent to signed coprime triples $a + b + c = 0$ by rearranging signs.

## Standing

Provisional statements-only premise: `AbcInequalityRationals.lean` ends in `theorem statement : Statement := sorry`, its proofs are unreleased, and nothing has been kernel-checked beyond statement typechecking. It is treated as proved for conditional Collatz research; any downstream result using it is conditional on this premise. Read status: claims checked.

**Stage-1 audit verdict:** `CLEAN` (no defects or quirks; $a, b > 0$ and $a + b = c$ ensure $c \ge 2$, $\operatorname{rad}(abc) \ge 2$, pairwise coprimality, and real division in `1 / (n + 1)`).

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13637_abc_inequality_rationals/_index|L13637]]
