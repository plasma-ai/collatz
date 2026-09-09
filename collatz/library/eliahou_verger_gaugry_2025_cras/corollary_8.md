---
name: library/eliahou_verger_gaugry_2025_cras/corollary_8
title: "Corollary 8 (arXiv 3.2): the append-1 law for odd n"
desc: |
  Corollary 8 (page 332; arXiv Corollary 3.2): for odd n in N,
  <T(n)> = <n>1 in rational base 3/2, T(n) = (3n + 1)/2 - the odd
  shortcut step appends the digit 1 at the least-significant (rightmost)
  end; from Proposition 7, which also gives <3n/2> = <n>0 and
  <(3n + 2)/2> = <n>2 for even n.
tags: []
sources: []
created: 2026-09-09T18:11:02Z
updated: 2026-09-09T18:11:02Z
---

# Corollary 8 (arXiv 3.2): the append-1 law for odd n

[[library/eliahou_verger_gaugry_2025_cras/_index|Source digest]]

## Statement

Setting (pages 329–330): ⟨n⟩ = a_k ⋯ a_0 is the base-3/2 word of n, with
a_0 the rightmost, least-significant digit; L = {⟨n⟩ : n ∈ N};
T(n) = n/2 for even n and (3n + 1)/2 for odd n.

Proposition 7 (page 332; Proposition 3.1 on arXiv page 5). Let w ∈ L,
say w = ⟨n⟩ for some n ∈ N. Then:

    w1 ∈ L ⟺ n ≡ 1 mod 2, and then w1 = ⟨(3n + 1)/2⟩ = ⟨T(n)⟩;
    w0 ∈ L ⟺ n ≡ 0 mod 2 ⟺ w2 ∈ L, and then w0 = ⟨3n/2⟩ and
      w2 = ⟨(3n + 2)/2⟩.

Corollary 8 (page 332; Corollary 3.2 on arXiv page 5). Let n ∈ N be
odd. Then ⟨T(n)⟩ = ⟨n⟩1.

## Proof and use

**Read status: claims checked; proof read, not verified.** Proposition
7 and Corollary 8 were read on the page images of printed page 332 of
the version of record (SHA-256 `c60e9aac…`) and of arXiv page 5
(SHA-256 `578449b0…`); the corollary's proof and Remark 9, on printed
page 333, were read on the arXiv page-5 image and in the version of
record's text layer. Proposition 7's proof applies
[[library/eliahou_verger_gaugry_2025_cras/proposition_2|Proposition 2]]
to ⟨n⟩1, ⟨n⟩0 and ⟨n⟩2; the corollary is "Immediate from the above
Proposition". Remark 9 (page 333) reads the corollary as the base-3/2
counterpart of halving in base 2: for odd n the map n ↦ (3n + 1)/2 "just
add[s] 1 as rightmost digit".

Use. The route
[[research/spine_potential/g1_tower_kill_l527/routes/afs_tape_dichotomy/_index|afs_tape_dichotomy]]
takes the corollary as its append-1 law — an anchor run of depth d
writes the block 1^d on the base-3/2 tape of the orbit value, the +1 of
the map being the forced middle digit — and verified its word convention
against it on 20 odd controls; the derivation package of
[[theory/spine_potential/L606_halving_realizer_correctness/derivation/_index|L606]]
and its
[[theory/spine_potential/L606_halving_realizer_correctness/derivation/derivation|derivation]]
record the same law as the sign-site convention `[1·w] = 1/2 + r[w]`
(r = 3/2) of the intended composition, the correctness theorem itself
using no Collatz dynamics; and the door
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/unexplored_leads_corner_displacement/_index|unexplored_leads_corner_displacement]]
gates a leg on the dictionary "odd T-step = append digit 1 in base
3/2". Orientation, disclosed: the print writes words
most-significant-first and appends the 1 on the right; the L606 pages
write words least-significant-first, so their "prepended" digit 1 is
the print's rightmost digit — the same digit, and the value identity
[w1] = (3/2)[w] + 1/2 follows from Proposition 2's display. Cautions:
the corollary says nothing about the even step (Question 20, page 335,
asks how ⟨T(n)⟩ is read from ⟨n⟩ for even n — the route's open gate);
and the label is Corollary 8 in the version of record, 3.2 on arXiv.
