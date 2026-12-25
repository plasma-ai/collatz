---
name: theory/g2_divergence/L15072_translated_images_with_two_orders
desc: |
  A common multiple of the input width in bits gives
  an exponent strictly below 0.906311 for the number
  of images and counts on every translated interval.
tags: []
sources: []
id: L15072
statement: |
  For T(2u)=u,T(2u+1)=3u+2 on the integers there
  are a positive integer k and a real s<0.906311
  such that on any interval of 2^L consecutive
  integers, the number of pairs (T^(kL)x,J_(kL)(x))
  is at most 2^(sL) for every sufficiently large L.
  Here J counts odd departures. Use the finite-place
  rational Subspace Theorem and the three vector
  inequalities of L14098.
  [map: shortcut T on the integers]
status: proved
tier: 0
depends_on: [L13886, L14043, L14098]
created: 2026-12-25T01:26:07Z
updated: 2026-12-25T01:26:07Z
---

# theory/g2_divergence/L15072_translated_images_with_two_orders

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L15072_translated_images_with_two_orders/_proof|_proof]]: Use the logarithm of the multiplier for the common
profile. The origin of the interval cancels from every
signed combination in both choices of pair order.

***

**The pair order can change at a contact even for
translated intervals.** This permits the smaller exponent
for the count of images on all such intervals.

## Statement

Write $T(2u)=u,T(2u+1)=3u+2$ for all integers $u$,
and $J_n(x)$ for the number of odd departures among
the first $n$ steps from $x$. For positive integers
$k,m$ put
$$
 I(k,m)=\max_{b\in\mathbb Z}
 \#\{(T^{km}x,J_{km}(x)):b<x\le b+2^m\}.
$$
Then
$$
         \inf_k\limsup_{m\to\infty}m^{-1}\log_2 I(k,m)
                                  <0.906311.
$$
Consequently one fixed $k$ and some fixed $s<0.906311$
give $I(k,m)\le 2^{sm}$ for all sufficiently large $m$.
Further steps preserve equality of the pair.

## Standing

Use the translated family of
[[theory/g2_divergence/L14043_relative_descent_on_translated_intervals/_index|L14043]],
the separation at several places of
[[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_index|L13886]]
and the two choices of pair order in
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]].
The latter considers positive starts through a power of two
with a common schedule of corrections. We take no corrections.
We keep the rational Subspace Theorem and the three integer
vector inequalities there as inputs.

## How to verify

Check that the bound on the real coordinate is used on
differences. The translation need have no bound at all.
The statement `thm_sparse_distinct_images` in
`paper/parts/p05_non_reaching_orbits/sparse_values.tex`
uses a single pair order and proves a weaker exponent
with a shorter certificate for positive integers.

## Roadmap

The strict inequality allows room to bound the number of
starts per pair before the multiplier contracts.
