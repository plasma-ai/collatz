---
name: alpoge_2026_diophantine_statements/extended_riemann_hypothesis
title: "extended_riemann_hypothesis: the Extended Riemann Hypothesis for Dedekind zeta functions, a provisional premise"
desc: |
  A provisional statements-only premise from Alpöge's statements_only.tar.gz
  (ExtendedRiemannHypothesis.lean, 16 lines, theorem statement : Statement :=
  sorry; proofs unreleased). States the Extended Riemann Hypothesis together
  with Hecke's analytic continuation: for every number field F, (s - 1)
  zeta_F(s) extends from Re(s) > 1 to an entire function Z : C -> C whose zeros
  in Re(s) > 0 all satisfy Re(s) = 1/2.
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# extended_riemann_hypothesis: the Extended Riemann Hypothesis for Dedekind zeta functions, a provisional premise

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** `ExtendedRiemannHypothesis.lean` (16 lines) in Levent Alpöge's
archive `https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`), carded on
the [[alpoge_2026_diophantine_statements/_index|source card]].

**Read status.** Claims checked: the 16-line statement was read against Mathlib
4 (`NumberField.dedekindZeta`, `Differentiable`); no proof was read
(`theorem statement : Statement := sorry` in the archive) and nothing was built
locally.

## Statement

For every number field $F$ (in `Type 0`), there exists an entire function
$Z : \mathbb{C} \to \mathbb{C}$ (`Differentiable ℂ Z`) such that:

1. For all $s \in \mathbb{C}$ with $\operatorname{Re}(s) > 1$,
   $$Z(s) = (s - 1)\,\zeta_F(s),$$
   where $\zeta_F$ is Mathlib's `NumberField.dedekindZeta F`;
2. For all $s \in \mathbb{C}$ with $\operatorname{Re}(s) > 0$, if $Z(s) = 0$
   then $\operatorname{Re}(s) = \tfrac{1}{2}$.

The declaration headers in `ExtendedRiemannHypothesis.lean` read as follows;
the prose above states the definition body in mathematical form.

```lean
namespace ExtendedRiemannHypothesis
def Statement : Prop
theorem statement : Statement
end ExtendedRiemannHypothesis
```

## Comparison to the classical statement

This is an exact match to the classical Extended Riemann Hypothesis (ERH) for
Dedekind zeta functions of all number fields, packaged with Hecke's analytic
continuation of $(s - 1)\zeta_F(s)$ to an entire function. It is strictly
stronger than the Generalized Riemann Hypothesis for Dirichlet $L$-functions
(which covers only abelian number fields), since it includes all non-abelian
number fields (in particular Kummer fields $\mathbb{Q}(\zeta_n, a^{1/n})$).
It does not by itself assert GRH for Hecke Grössencharacters or automorphic
$L$-functions, though combined with
[[alpoge_2026_diophantine_statements/artin_holomorphy|artin_holomorphy]]
it implies GRH for all Artin $L$-functions.

## Standing

**Provisional statements-only premise.** In `statements_only.tar.gz`,
`ExtendedRiemannHypothesis.lean` ends in `theorem statement : Statement := sorry`;
the proofs are unreleased and nothing has been locally built or kernel-verified.
Read status: claims checked. For conditional Collatz research in this corpus,
the statement is treated as proved at tier 0, and any downstream result
consuming it is conditional on this premise.

**Fidelity audit verdict: `CLEAN`.** Multiplying by $(s - 1)$ removes the
simple pole at $s = 1$, and Dirichlet's class number formula gives
$Z(1) = \operatorname{Res}_{s=1} \zeta_F(s) > 0$, so $Z(1) \ne 0$. All trivial
zeros lie in $\{0, -1, -2, \dots\} \subseteq \{\operatorname{Re}(s) \le 0\}$,
while $\zeta_F(1 + it) \ne 0$ and $\zeta_F(it) \ne 0$ for all $t \ne 0$; thus
$\{\operatorname{Re}(s) > 0 : Z(s) = 0\}$ is exact for the set of nontrivial
zeros of $\zeta_F$. Uniqueness of $Z$ follows from the identity theorem on
$\operatorname{Re}(s) > 1$. No quirks or defects were found.

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13655_extended_riemann_hypothesis/_index|L13655]]
