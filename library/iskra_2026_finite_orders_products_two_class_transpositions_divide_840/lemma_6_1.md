---
name: iskra_2026_finite_orders_products_two_class_transpositions_divide_840/lemma_6_1
title: "Lemma 6.1: at most two of the four residue pairs"
desc: |
  For class transpositions a = τ_{r1(m1),r2(m2)} and b = τ_{r3(m3),r4(m4)},
  if the pairs (r3 + m3u, r4 + m4u) modulo gcd(m1, m2) take three of the four
  values (r_i, r_j), i, j ∈ {1, 2}, then gcd(m1, m2) divides r1 − r2, which
  a class transposition excludes; the routing bound of the two-generator
  finite-orbit argument. Claims checked; proof not verified.
tags: []
sources: []
created: 2026-11-25T05:07:12Z
updated: 2026-11-25T05:07:12Z
---

# Lemma 6.1: at most two of the four residue pairs

[[iskra_2026_finite_orders_products_two_class_transpositions_divide_840/_index|Source digest]]

***

## Statement

Setting (Section 2, pages 2–3). For integers 0 ≤ r < m, r(m) is the residue
class {r + mk : k ∈ Z}. Two class transpositions are fixed, a = τ_{r1(m1),r2(m2)} and
b = τ_{r3(m3),r4(m4)}, each interchanging the k-th points of its two disjoint
classes for every integer k. The classes r1(m1) and r2(m2) are disjoint exactly
when r1 ≢ r2 modulo gcd(m1, m2) (page 2).

**Lemma 6.1** (page 12). Let g = gcd(m1, m2) and, for integers u,
Φ(u) = (r3 + m3u, r4 + m4u) modulo g. If the values of Φ include three of the
four pairs (r1, r1), (r1, r2), (r2, r1) and (r2, r2) modulo g, then g divides
r1 − r2.

Since a is a class transposition, g does not divide r1 − r2, so the lemma
says that the values of Φ meet at most two of the four pairs; Proposition 6.2
uses it in that form.

## Proof and use

**Read status: claims checked; proof not verified.** The statement was read
clause by clause in the TeX source and on the page image of page 12, with the
setting of Section 2. The proof (page 12) takes two of the three pairs that
differ only in the first coordinate and two that differ only in the second,
which gives integers whose differences d, d' satisfy m3d ≡ ±(r1 − r2) and
m4d ≡ 0, and m3d' ≡ 0 and m4d' ≡ ±(r1 − r2), modulo g; multiplying by
m4/gcd(m3, m4) and m3/gcd(m3, m4), which are coprime, yields g | r1 − r2. It
was read, not checked.

In the corpus,
[[../wiki/research/models_computation/ct_finite_orbits/two_generators|the
two-generator finite-orbit argument]] proves the same bound as its Lemma 2,
by a separate argument on a cyclic subgroup of (Z/gZ)^2, and cites this lemma
as the bound in print. In that page's notation a swaps r0(m0) with r1(m1) and b
swaps s0(n0) with s1(n1), and a b-edge of pattern ij has endpoints congruent to
(r_i, r_j) modulo gcd(m0, m1); three occurring patterns would give three values
of the Φ built from b's classes, which this lemma excludes. The page's proof
does not consume the lemma, and the decision procedure it supports, the claim
card
[[../wiki/theory/models_computation/L13481_two_transposition_finite_orbit_decision/_index|L13481]],
lists no dependency on this source.
