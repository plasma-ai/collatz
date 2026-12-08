---
name: alpoge_2026_diophantine_statements/uniform_mordell_count
title: "uniform_mordell_count: explicit uniform Mordell point-count bound depending only on genus and field degree, a provisional premise"
desc: |
  A provisional statements-only premise from Alpöge's statements_only.tar.gz
  (UniformMordellCount.lean, 75 lines, theorem statement : Statement := sorry;
  proofs unreleased). States the Effective Uniform Mordell Conjecture: for
  every number field F and every smooth proper geometrically integral curve C/F
  of genus g >= 2, |C(F)| in N_infty is bounded by degreeBound(g + [F:Q]),
  where degreeBound = jump^[16] (fun b => ack (4*b + 21) (b + 5)).
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# uniform_mordell_count: explicit uniform Mordell point-count bound depending only on genus and field degree, a provisional premise

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** `UniformMordellCount.lean` (75 lines) in Levent Alpöge's archive
`https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`), carded on
the [[alpoge_2026_diophantine_statements/_index|source card]].

**Read status.** Claims checked: all definitions (`jump`, `degreeBound`,
`SmoothCurve`, `Point`, `UniformPoints`) were verified against Mathlib 4
(`ENat.card`, `ack`, `Function.Iterate`); no proof was read
(`theorem statement : Statement := sorry` in the archive) and nothing was built
locally.

## Statement

Define `jump G b = G^[G^[99] b] b` and
`degreeBound = jump^[16] (fun b => ack (4 * b + 21) (b + 5))`. For a
`SmoothCurve F` $C$ (smooth proper geometrically integral curve over
$\operatorname{Spec} F$), let $C.\mathrm{Point}$ be the type of sections
$\operatorname{Spec} F \to C.X$ of $C.\mathrm{hom}$ (the set $C(F)$ of
$F$-rational points).

**`Statement`:** For every number field $F$ and every smooth proper
geometrically integral curve $C/F$ of genus $g = g(C) \ge 2$,
$$|C(F)|_{\mathbb{N}_\infty} \le \operatorname{degreeBound}\bigl(g + [F:\mathbb{Q}]\bigr).$$

The declaration headers in `UniformMordellCount.lean` read as follows; the
prose above states the definition bodies in mathematical form.

```lean
namespace UniformMordellCount
def Arithmetic.VojtaInequality.EffectiveForm.jump (G : ℕ → ℕ) (b : ℕ) : ℕ
def Arithmetic.CurveBounds.degreeBound : ℕ → ℕ
structure Arithmetic.SmoothCurve (F : Type) [Field F] : Type 1
def Arithmetic.SmoothCurve.genus : ℕ
def Arithmetic.SmoothCurve.Point : Type
def Arithmetic.SmoothCurve.UniformPoints (G : ℕ → ℕ) : Prop
def Statement : Prop
theorem statement : Statement
end UniformMordellCount
```

## Comparison to the classical statement

States the Effective Uniform Mordell Conjecture (Caporaso–Harris–Mazur 1997
weak uniformity, removing the Mordell–Weil rank dependence from
Dimitrov–Gao–Habegger 2021 / Kühne 2021 and making the bound completely
explicit). Strictly weaker in its numerical bound than `Count` in
[[alpoge_2026_diophantine_statements/uniform_mordell_count_sharp|uniform_mordell_count_sharp]]
(`ack(11, g + [F:Q] + 5)`).

## Standing

**Provisional statements-only premise.** In `statements_only.tar.gz`,
`UniformMordellCount.lean` ends in `theorem statement : Statement := sorry`;
the proofs are unreleased and nothing has been locally built or kernel-verified.
Read status: claims checked. For conditional Collatz research in this corpus,
the statement is treated as proved at tier 0, and any downstream result
consuming it is conditional on this premise.

**Fidelity audit verdict: `CLEAN`.** Crucially uses `ENat.card C.Point` (which
equals `⊤` on infinite sets), completely avoiding Lean's `Nat.card`
infinity-to-$0$ trap; thus the inequality genuinely implies both finiteness of
$C(F)$ and the explicit cardinality bound. No quirks or defects were found.

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13672_uniform_mordell_count/_index|L13672]]
