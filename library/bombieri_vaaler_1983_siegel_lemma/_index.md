---
name: bombieri_vaaler_1983_siegel_lemma
title: "Bombieri–Vaaler (1983): On Siegel's lemma"
desc: |
  Integer kernel vectors bounded by the Gram determinant divided by
  maximal-minor content, including a product bound for independent
  solutions. This does not assert an integral kernel basis or a
  lower bound on a shortest vector.
tags: []
sources: []
license: reserved
created: 2026-10-20T19:56:00Z
updated: 2026-10-20T20:04:11Z
---

# Bombieri–Vaaler (1983): On Siegel's lemma

[[_index|..]]

***

## Source

E. Bombieri and J. Vaaler, *On Siegel's Lemma*, Inventiones mathematicae
**73** (1), 11–32 (1983),
[doi:10.1007/BF01393823](https://doi.org/10.1007/BF01393823).
The statements were read from the
[Göttingen journal scan](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0073/LOG_0008.pdf).
Its added cover precedes the journal pagination.

The journal prints Springer-Verlag copyright; the scan's cover restricts
repository reproduction. These terms were read on 2026-10-20 and are
recorded as `reserved`. No file of this source is held: no license on
record permits its redistribution.

## Digest and reading status

**Read status: claims checked, proofs unverified.** Theorems 1 and 2 on
printed page 12 were checked visually, with the definitions on pages
11–12. No adelic or number-field theorem is consumed. The
[1984 addendum](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0075/LOG_0025.pdf),
printed page 377, concerns priority for Theorem 3's adelic upper bound;
it does not amend Theorems 1 or 2.

Let `A` be an integer `M` by `N` matrix of rank `M<N`, and let
`D>0` be the gcd of all maximal minors. Theorem 1 gives a nonzero
integral kernel vector with sup norm at most

\[
 \left(\frac{\sqrt{\det(AA^T)}}D\right)^{1/(N-M)}.
\]

Theorem 2 gives `N-M` linearly independent integral kernel vectors
whose product of sup norms is at most `sqrt(det(AA^T))/D`.
Linear independence is not an assertion that they form an integral
basis of the kernel lattice.

## Use

The [[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|sum-modulus
selection program]] must retain the maximal-minor content and the
inequality direction. These are upper bounds, not lower bounds for a
shortest vector. The separate kernel-covolume identity, and escape from
a forbidden congruence sublattice, need their own justification.

The proof must be read at the linked public source before a proof-level use.
It has not been checked here, and no copy of the proof is held.
