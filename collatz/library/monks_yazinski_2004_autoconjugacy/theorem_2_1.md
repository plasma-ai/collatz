---
name: library/monks_yazinski_2004_autoconjugacy/theorem_2_1
title: 'Theorem 2.1: rational preservation and periodicity'
desc: |
  Exact rational and positive-integer equivalences for the shortcut-map autoconjugacy.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-09-05T00:00:00Z
---

# Theorem 2.1: rational preservation and periodicity

***

[[library/monks_yazinski_2004_autoconjugacy/_index|Source digest]].

## Statement and conventions

Let `Z_2` be the 2-adic integers and `Q_odd = Q intersect Z_2`, the rationals
with odd reduced denominator. Set `T(x)=x/2` for even `x` and
`T(x)=(3x+1)/2` for odd `x`. Define the parity conjugacy and its inverse by

    Q(x) = sum_{k>=0} (T^k(x) mod 2) 2^k,     Phi = Q^(-1),
    V(y) = -1-y,                            Omega = Phi o V o Q.

The paper writes `Q` as `Phi^(-1)`. Its word “divergent” means the forward
orbit contains infinitely many distinct points; “eventually cyclic” means
that set is finite. For this map the following are equivalent:

1. `Q(Q_odd) subset Q_odd` (the Periodicity Conjecture).
2. `Omega(Q_odd) subset Q_odd` (the Autoconjugacy Conjecture).
3. Every element of `Q_odd` is eventually cyclic under `T`.

The theorem separately states that `Omega(Z_{>0}) subset Q_odd` is equivalent
to every positive integer being eventually cyclic under `T`.

## Source and reading depth

**Read status: claims checked; proof not verified.** Theorem 2.1 is on
manuscript p. 3 of the [July 10, 2002 author text](https://monks.scranton.edu/files/pubs/AutoConjV13.pdf);
the definitions are on pp. 1–3. Its proof is Section 4.2, pp. 11–12,
using the parity-frequency results Theorems 2.6 and 2.7. These dependencies
are a proof-location guide, not separately verified imports.

## Applicability

The result supplies an equivalence of unresolved arithmetic assertions. It
does not prove any of the three assertions, or exclude nontrivial cycles.
For a proposed symbolic method, rationality of the complemented orbit's
origin is the missing input, not a consequence of merely defining `Omega`.
