---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/small_m_exact_cvp_compressions/evidence/formulation
title: Formulation actually probed
desc: |
  The sharpened crude claim M (signed 2-3-monomial coordinates after
  Gauss reduction) and the crude-versus-idea boundary.
tags: []
sources: []
created: 2026-07-31T15:11:55Z
updated: 2026-07-31T15:11:55Z
---

# Formulation actually probed

***

## Survey lead (original)

> At an (m=3) block compression, the congruence kernel has dimension two.
> A closed-form Gauss/divided-cell description of that kernel, as a function
> of the block data, would make exact CVP at the distinguished coset
> phase-sensitive and potentially scalable.

## Exact reduction to the tested crude claim

For a three-block split with odd counts (k_i>0), even counts (e_i>0),
(K=\sum k_i), (A=\sum(k_i+e_i)), put (A_1=k_1+e_1) and
(N=|2^A-3^K|).  After multiplying the wall's pivot form by a unit, its
two-dimensional kernel is

\[
\Lambda=\{(z_1,z_2)\in\mathbb Z^2:
3^{k_2}z_1+2^{A_1}z_2\equiv0\pmod N\}.
\]

It always has the exact monomial basis

\[
b_1=(2^{A_1},-3^{k_2}),\qquad
b_2=(3^{K-k_2},-2^{A-A_1}),
\tag{B}
\]

because the two dot products are (0) and (3^K-2^A), while
(|\det(b_1,b_2)|=N).

The sharpened crude claim tested is:

> **M.** On every (m=3) split of the toy corner-format cells, canonical
> Lagrange--Gauss reduction of (B) again has only signed (2)-(3)
> monomials as nonzero coordinates.  Thus no non-monomial Euclidean
> remainder data are needed, and a stable monomial closed form survives
> from training splits to held-out splits.

This literalizes “closed-form Gauss reduction in 2--3 monomial data.”  Its
failure kills only this monomial-reduced implementation, not arbitrary
piecewise continued-fraction formulae or exact two-dimensional CVP as an
algorithm.  The script also computes the complete exact
(\ell_\infty)-CVP distance table for every resulting coset class; that
check verifies that the distinguished coset is retained rather than erased.

