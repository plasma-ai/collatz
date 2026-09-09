---
name: library/eliahou_verger_gaugry_2025_cras/proposition_2
title: "Proposition 2 (arXiv 2.2): the digit recursion of ⟨n⟩"
desc: |
  Proposition 2 (page 331; arXiv Proposition 2.2): for n_0 >= 1 with
  base-3/2 word <n_0> = a_k ... a_0, the last digit is a_0 = 2n_0 mod 3
  and <n_0> = <n_1> a_0 with n_1 = (2n_0 - a_0)/3; moreover
  a_0 = 2n_0 - 3n_1 and a_0 = n_1 mod 2.
tags: []
sources: []
created: 2026-09-09T18:11:02Z
updated: 2026-09-09T18:11:02Z
---

# Proposition 2 (arXiv 2.2): the digit recursion of ⟨n⟩

[[library/eliahou_verger_gaugry_2025_cras/_index|Source digest]]

## Statement

Setting (page 330): every n ∈ N has a unique expression
n = (1/2)(a_k (3/2)^k + a_{k−1} (3/2)^{k−1} + ⋯ + a_0) with
a_i ∈ {0, 1, 2} for all i and a_k ≠ 0 if n ≥ 1; ⟨n⟩ = a_k a_{k−1} ⋯ a_0
is the representation of n in rational base 3/2, ⟨0⟩ = ε, and any word
0w is identified with w.

Proposition 2 (page 331; Proposition 2.2 on arXiv page 2). Let
n_0 ∈ N \ {0}. Denote ⟨n_0⟩ = a_k ⋯ a_0 with a_i ∈ {0, 1, 2} for all i.
Then:

    a_0 ≡ 2n_0 mod 3,
    ⟨n_0⟩ = ⟨n_1⟩ a_0, where n_1 = (2n_0 − a_0)/3.

Moreover, we have a_0 = 2n_0 − 3n_1 and a_0 ≡ n_1 mod 2.

## Proof and use

**Read status: claims checked; proof read, not verified.** Statement and
proof were read on the page image of printed page 331 of the version of
record (SHA-256 `c60e9aac…`) and of arXiv page 2 (SHA-256
`578449b0…`), both identified on the source digest. The proof is the
display n_0 = (1/2)(a_k (3/2)^k + ⋯ + a_1 (3/2) + a_0) =
((1/2)(a_k (3/2)^{k−1} + ⋯ + a_1)) · 3/2 + a_0/2, whence
a_0 ≡ 2n_0 mod 3 and ⟨n_1⟩ = a_k ⋯ a_1.

Use. The
[[research/spine_potential/g1_tower_kill_l527/routes/afs_tape_dichotomy/evidence/_index|evidence page]]
of the afs_tape_dichotomy route builds ⟨n⟩ by exactly this recursion
("a₀ = 2n mod 3, n₁ = (2n − a₀)/3", its "EVG25 convention") in
`util/div2_edit_profile.py`, checking the append-1 law of
[[library/eliahou_verger_gaugry_2025_cras/corollary_8|Corollary 8]] on
20 odd controls before use; the route's
[[research/spine_potential/g1_tower_kill_l527/routes/afs_tape_dichotomy/_index|index]]
names the convention without the statement label. The same display
gives the value identity behind the corpus's `[1·w] = 1/2 + r[w]`
(r = 3/2): reading n_0 = (3/2) n_1 + a_0/2 at a_0 = 1. Cautions: the
recursion is for n_0 ≥ 1 (⟨0⟩ is the empty word); the residue
a_0 ≡ 2n_0 mod 3 is taken in {0, 1, 2}; and the print states the result
in the version of record as Proposition 2, on arXiv as Proposition 2.2.
