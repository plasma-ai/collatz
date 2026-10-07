---
name: yu_han_2021_tams_arxiv/theorem_1_5
title: "Theorem 1.5: windowed band count O(N^{27s}) for the distance set"
desc: |
  Let A_2, A_3 be closed ×2, ×3 invariant sets respectively with
  dim_H A_2 + dim_H A_3 = s < 1/2, and l = l_{u,v} = A_2 ∩ (uA_3 + v),
  u ≠ 0. The distance set |l − l| is super sparse near 0, and, uniformly in
  k ∈ N, #(W(|l − l|) ∩ [k + 1, k + N]) = O(N^{27s}), W the sparse index of
  Definition 1.4 (arXiv:1811.11073v3, page 2).
tags: []
sources: []
created: 2026-09-09T20:40:36Z
updated: 2026-10-07T19:44:41Z
---

# Theorem 1.5: windowed band count O(N^{27s}) for the distance set

[[yu_han_2021_tams_arxiv/_index|Source digest]]

***

## Statement

Setting. For p ≥ 2, A_p denotes a closed ×p mod 1 invariant subset of
[0, 1]: a ∈ A_p implies {pa} ∈ A_p (Section 3.6, page 6). For a compact
A ⊂ R the sparse index of A near 0 is

    W(A) = {k ∈ N : A ∩ ([2^{−k−1}, 2^{−k}] ∪ [−2^{−k}, −2^{−k−1}]) ≠ ∅},

and A is sparse, respectively super sparse, near 0 if W(A) has upper
natural density 0, respectively upper Banach density 0 (Definition 1.4,
page 2; densities as in Section 3.7, page 6: d̄(W) = limsup_n
#{W ∩ [1, n]}/n and d_B(W) = limsup_{k, M → ∞} (1/k) #{W ∩ [M, M + k − 1]}).
For a set A ⊂ R the print writes |A − A| for its distance set (Section
4.2, page 9), read here as {|x − y| : x, y ∈ A}.

Theorem 1.5 (arXiv v3, page 2). Let A_2 be a closed ×2 invariant set and
A_3 a closed ×3 invariant set with dim_H A_2 + dim_H A_3 = s < 1/2, and
for real u ≠ 0 and v let l = l_{u,v} = A_2 ∩ (uA_3 + v). Then the
distance set |l − l| is super sparse near 0, and

    #(W(|l − l|) ∩ [k + 1, k + N]) = O(N^{27s})

uniformly in k ∈ N, that is, with an O-constant that does not depend on
k (Section 3.8, page 7, defines the uniformity). A remark on page 2
states that the result holds with 2, 3 replaced by p, q with
log p/log q ∉ Q, the bound becoming O(N^{C(p,q)s}) with constants
depending on p and q.

## Proof and use

**Read status: claims checked; proof not verified.** The theorem and
Definition 1.4 were read on the page image of page 2 of arXiv v3
(identified on the source digest), the density definitions on the page image of
page 6 and the uniformity convention of Section 3.8 on the page image of
page 7; the v2 text layer carries the same label and wording, and in v1 the
statement is Theorem 8.1 (page 24), with the same hypothesis and conclusion and
the window variable called a. The proof is Section 6 (pages 14–15), which
passes to the product set K = A_3 × A_2 and a line l′ = {y = ux + v}, and rests
on the discrepancy lemmas 5.1 and 5.2 and the dipole direction set of Section
4.3, not on the ergodic sampling theorem of Section 7, which serves Theorem 1.6
(corrected 2026-10-07); it was not read and nothing here verifies it. The
print states the uniformity in k only; the O-constant is not stated to be uniform in u and v. The
page-3 consequences of the theorem's method are Proposition 4.3 (s < 1/27 gives
H_g(l_{u,v}) = 0 for g(x) = exp(−(−log x)^{27s})) and, for dimension sum below
1, Theorem 1.6's o(N) sparseness at every point of l_{u,v}, whose object is
W(l_{u,v}, a), not the distance-set index of this theorem.

In the corpus,
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/ladder_slicing_two_base_repulsion/_index|L528's
ladder_slicing_two_base_repulsion lead]] specifies this theorem, "in its
windowed band-count form", as the import behind its link 6 — "for closed
×2,×3-invariant sets with dimension sum s < 1/2, the occupied dyadic
scales W of the intersection's distance set satisfy
#(W ∩ [k+1, k+N]) = O(N^{27s}) UNIFORMLY in the window position k" — a
transcription that matches the print, with a parenthetical adding the
print's l = A_2 ∩ (uA_3 + v), u ≠ 0, and its uniformity in k only; the lead
marks the import as not yet minted and names its obligations (invariance-to-covariance, distance-set
fit, constants). No claim consumes the theorem.
