---
name: alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re
title: "LFunction_eq_zero_re: the Riemann hypothesis for every Dirichlet L-function"
desc: |
  For every modulus N >= 1 and every Dirichlet character chi mod N, primitive
  or not, every zero of L(s, chi) with 0 < Re s < 1 has real part 1/2.
tags: []
sources: []
created: 2026-11-25T05:15:46Z
updated: 2026-11-26T20:22:34Z
---

# LFunction_eq_zero_re: the Riemann hypothesis for every Dirichlet L-function

[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|Source digest]]

***

**Source.** `theorem LFunction_eq_zero_re` in `src/Main.lean` of the
development on the
[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|source card]],
with its type `DirichletLZerosOnLine` defined in `src/Statements.lean`; the
theorem's name and type and the definition are the same at both of the
card's commits.

**Read status.** Claims checked: the statement was read against the
definition in `src/Statements.lean` and Mathlib's definitions of
`DirichletCharacter.LFunction` and `riemannZeta`; the proof was not read,
and nothing was built here.

## Statement

For every integer $N\ge1$, every Dirichlet character $\chi$ modulo $N$ with
complex values and every complex $s$ with $0<\operatorname{Re}s<1$ and
$L(s,\chi)=0$, $\operatorname{Re}s=1/2$. Here $L(s,\chi)$ is Mathlib's
`DirichletCharacter.LFunction χ s`, the continuation of
$\sum_{n\ge1}\chi(n)n^{-s}$ for $\chi$ itself, so the statement covers every
character, primitive or not, and for $N=1$ the Riemann zeta function.

The declaration's header, quoted from `src/Main.lean`, and the header of the
definition its type names, quoted from `src/Statements.lean`, read as follows;
the statement above gives the definition's body in mathematical words.

```lean
theorem LFunction_eq_zero_re : DirichletLZerosOnLine

def DirichletLZerosOnLine : Prop
```

## Standing

Accepted on the public verification records named on the source card,
without a rebuild or kernel replay here. For this theorem the record is the
kernel checks, the axiom report and the independent rebuild on Sutherland's
page; the joint certification of the Lean FRO and the Mathlib Initiative
does not discuss it.

## Bears on

- [[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/import_triviality_frontier/_index|L568's import-triviality frontier]]:
  its row for this hypothesis is a theorem row; none of its parts reaches
  the deep regime.
- [[lamzouri_li_soundararajan_2015_conditional_bounds_least_quadratic_non_residue/_index|Lamzouri, Li and Soundararajan's bounds]]
  and
  [[granville_soundararajan_2001_large_character_sums/_index|Granville and Soundararajan's character-sum theorem]]:
  both are stated under this hypothesis; that they hold without it is the
  reading recorded on those cards, not independently reviewed.
- [[fan_2025_maximal_order_shifted_prime_divisor_function/_index|Fan and Pollack's bound for the shifted-prime divisor function]]:
  the golden-ratio constant, proved under this hypothesis, holds without it
  on the paper's proof.
