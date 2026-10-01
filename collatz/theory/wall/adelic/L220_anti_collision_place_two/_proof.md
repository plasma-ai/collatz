---
name: theory/wall/adelic/L220_anti_collision_place_two/_proof
title: Proof of L220 (perfect anti-collision at the place 2)
desc: |
  Proof of L220 (perfect anti-collision at 2): same-stratum words
  share Delta, so C-differences factor through fixed-point
  differences; the halo law's isometry and realization convert the
  valuation into the periodized-word agreement, capped at A - 1 by
  distinctness; injectivity, the prefix-tree reading, and the W1_2
  scope corollary follow.
tags: []
sources: []
created: 2026-07-23T22:25:32Z
updated: 2026-07-23T22:25:32Z
---

# Proof of L220 (perfect anti-collision at the place 2)

***

All notation is that of
[[theory/wall/adelic/L219_halo_law/_index|L219]]: for a word V of length A
with k ones, C(V) = sum_{i<A} v_i 3^{sigma_i} 2^i, Delta(V) =
2^A - 3^k (odd), and x_d(V) = d C(V)/Delta(V) in Z_2 has parity
itinerary V^infinity (L219, Lemma F).

## Theorem AC

Fix (A, k) and let V != W be words of length A with k ones each.
Then v2(C(V) - C(W)) = ell(V^infinity, W^infinity) <= A - 1.

*Proof.* Fix either twin d. Since V and W share (A, k) they share
Delta = Delta(V) = Delta(W), so

    C(V) - C(W) = d Delta (x_d(V) - x_d(W)),

and Delta is a 2-adic unit and d is a sign, so v2(C(V) - C(W)) =
v2(x_d(V) - x_d(W)). By the isometry (L219, Corollary W') this is
ell(W(x_d(V)), W(x_d(W))), which by realization (L219, Lemma F) is
ell(V^infinity, W^infinity). Finally, two distinct words of length
A differ at some index j <= A - 1, so their periodizations differ
at position j: ell(V^infinity, W^infinity) <= A - 1. ∎

## Consequences

**Injectivity.** If C(V) == C(W) (mod 2^A) with V != W in one
stratum, then v2(C(V) - C(W)) >= A, contradicting the ceiling; so
V -> C(V) mod 2^A is injective on each (A, k)-stratum.

**The collision tree is the prefix tree.** The theorem computes
every pairwise valuation v2(C(V) - C(W)) as a word functional, so
the entire nested ultrametric structure of the stratum's C-values —
which balls of radius 2^{-j} contain which C-values — coincides
with the tree of common prefixes of the periodized words: two
C-values lie in the same 2-adic ball of radius 2^{-j} exactly when
the words share their first j periodized letters.

**The scope corollary (W1_2).** For an integer n and a word V with
D = (2^A - 3^k) n - d C(V) != 0, the halo law (L219, Theorem H)
gives v2(D) = ell(W(n), V^infinity), and any nonzero integer
satisfies |D| >= 2^{v2(D)}; hence |D| >= 2^{ell(W(n), V^infinity)}.
Exact, effective, and uniform in k. It bounds |D| from below by
AGREEMENT — it is strong precisely when the itinerary of n tracks
V — and is silent for pairs with small agreement, which is the
archimedean half of the problem and not this page's terrain. ∎
