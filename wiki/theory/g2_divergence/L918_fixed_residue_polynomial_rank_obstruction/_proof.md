---
name: theory/g2_divergence/L918_fixed_residue_polynomial_rank_obstruction/_proof
desc: |
  An actual expanding 110 block returns to its residue; eventual
  increase of the first nonconstant polynomial contradicts descent.
tags: []
sources: []
created: 2026-10-21T06:59:27Z
updated: 2026-10-21T06:59:27Z
---

# theory/g2_divergence/L918_fixed_residue_polynomial_rank_obstruction/_proof

This proves [[theory/g2_divergence/L918_fixed_residue_polynomial_rank_obstruction/_index|L918]] at author
standing. The statement is a scoped result in the SAT route,
not the bounded-depth divergence exclusion.

Fix `k>=3` and any finite dimension `d`. Suppose each coordinate
of a proposed rank on a positive integer is a polynomial with real
coefficients in that integer, with the polynomial selected by its
residue modulo `2^k`. Require its values to lie in `N^d` and
order these tuples lexicographically. There is no such rank strictly
decreasing on every guarded depth-two shortcut step. This also rules
out the same proposal for every larger depth ceiling.

Indeed for every positive integer `m`, set

\[
 x=2^{k+3}m-5.
\]

The three actual guarded steps with parities `110` are

\[
 2^{k+3}m-5\ \to\ 3\,2^{k+2}m-7
 \ \to\ 9\,2^{k+1}m-10\ \to\ 9\,2^km-5.           \tag{P}
\]

The odd depths are two and one. The final value is larger than
the initial value, and both are `-5 modulo 2^k`. A nonconstant
polynomial nonnegative at all sufficiently large positive integers
in that residue class has positive leading coefficient and is
eventually strictly increasing. Thus the first nonconstant
coordinate of the rank increases between the endpoints of (P).
If every coordinate is constant on this residue class, the rank
is unchanged. Both conclusions contradict strict descent along
the three steps.

The same argument permits any fixed threshold below which descent
is not required. It is a family of finite positive orbit segments,
not an infinite positive realization of the negative cycle. It
does not refute arbitrary word-dependent ranks: a matrix product
on binary digits need not be polynomial in the represented value.
