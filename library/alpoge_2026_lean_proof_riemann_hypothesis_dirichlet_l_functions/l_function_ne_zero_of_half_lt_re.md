---
name: alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_ne_zero_of_half_lt_re
title: "LFunction_ne_zero_of_half_lt_re: no Dirichlet L-function vanishes in Re s > 1/2"
desc: |
  For every modulus N >= 1, every Dirichlet character chi mod N and every s
  with Re s > 1/2, L(s, chi) is nonzero, except for the trivial character at
  its pole s = 1; in particular no Dirichlet L-function has a real zero in
  (1/2, 1).
tags: []
sources: []
created: 2026-11-25T05:15:46Z
updated: 2026-11-26T20:22:34Z
---

# LFunction_ne_zero_of_half_lt_re: no Dirichlet L-function vanishes in Re s > 1/2

[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|Source digest]]

***

**Source.** `theorem LFunction_ne_zero_of_half_lt_re` in `src/Main.lean` of
the development on the
[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|source card]],
with its type `DirichletLNonvanishingRightOfHalf` defined in
`src/Statements.lean`; the theorem's name and type and the definition are
the same at both of the card's commits.

**Read status.** Claims checked: the statement was read against the
definition in `src/Statements.lean` and Mathlib's definitions of
`DirichletCharacter.LFunction` and `riemannZeta`; the proof was not read,
and nothing was built here.

## Statement

For every integer $N\ge1$, every Dirichlet character $\chi$ modulo $N$ with
complex values and every complex $s$ with $\operatorname{Re}s>1/2$,
$L(s,\chi)\ne0$ unless $\chi$ is the trivial character and $s=1$. Here
$L(s,\chi)$ is Mathlib's `DirichletCharacter.LFunction χ s`, the function on
$\mathbb C$ that equals $\sum_{n\ge1}\chi(n)n^{-s}$ for
$\operatorname{Re}s>1$ and continues it elsewhere: for an imprimitive $\chi$
it is the $L$-function of $\chi$ itself, and for $N=1$ it is the Riemann
zeta function. In particular no Dirichlet $L$-function has a real zero in
$(1/2,1)$.

The declaration's header, quoted from `src/Main.lean`, and the header of the
definition its type names, quoted from `src/Statements.lean`, read as follows;
the statement above gives the definition's body in mathematical words.

```lean
theorem LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf

def DirichletLNonvanishingRightOfHalf : Prop
```

## Standing

Accepted on the public verification records named on the source card,
without a rebuild or kernel replay here. For this theorem the record is the
kernel checks, the axiom report and the independent rebuild on Sutherland's
page; the joint certification of the Lean FRO and the Mathlib Initiative
does not discuss it.

## Bears on

- [[openai_2026_uniform_exclusion_landau_siegel_zeros/_index|The Landau–Siegel manuscript]]:
  its bound on the real zeros of real Dirichlet $L$-functions follows, since
  the theorem excludes every real zero in $(1/2,1)$.
- [[openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/_index|The zero-free half-plane manuscript for 7/8]]
  and
  [[openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_11_12/_index|its companion for 11/12]]:
  their half-planes for Dirichlet $L$-functions are contained in the
  theorem's.
