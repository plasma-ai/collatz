---
name: lopez_stoll_2009_sturmian_conjugacy/theorem_1
title: "Theorem 1: the 2-adic series for Φ(1c_α)"
desc: |
  For irrational α = [0; a_1, a_2, ...] with convergents p_k/q_k, the
  conjugacy-map image of the upper mechanical word 1c_α is the 2-adically
  convergent series −1/3 − Σ_{j≥0} (−1)^{j+1} 2^{q_{j+1}+q_j−1} /
  (3 (3^{p_{j+1}} − 2^{q_{j+1}}) (3^{p_j} − 2^{q_j})), as printed.
tags: []
sources: []
created: 2026-09-09T15:13:08Z
updated: 2026-10-07T10:05:26Z
---

# Theorem 1: the 2-adic series for Φ(1c_α)

[[lopez_stoll_2009_sturmian_conjugacy/_index|Source digest]]

***

## Statement

Theorem 1 (page 144). Let α be an irrational number with simple
continued fraction α = [0; a_1, a_2, ...] and convergents (p_k/q_k), and
let 1c_α be the word with letters ⌈(j+1)α⌉ − ⌈jα⌉ for j = 0, 1, 2, ...,
read as an element of Z_2. Then, in Z_2,

    Φ(1c_α) = −1/3 − Σ_{j=0}^{∞} (−1)^{j+1} 2^{q_{j+1} + q_j − 1}
                    / ( 3 (3^{p_{j+1}} − 2^{q_{j+1}}) (3^{p_j} − 2^{q_j}) ).

The display is the print's, read on the page image of page 144. The
conventions in force (pages 141–144): Φ is the conjugacy with
Φ ∘ S ∘ Φ^{-1} = T, T the shortcut map on Z_2 (T(x) = x/2 for even x,
(3x + 1)/2 for odd x) and S the shift; 1c_α is the word whose j-th letter
is ⌈(j+1)α⌉ − ⌈jα⌉ for j ≥ 0, read as the 2-adic integer whose binary
digits, least significant first, are its letters, so 1c_α ≡ 1 (mod 2) and
Φ(1c_α) is the unique 2-adic integer with parity vector 1c_α; the
convergents use p_{−2} = 0, q_{−2} = 1, p_{−1} = 1, q_{−1} = 0,
p_k = a_k p_{k−1} + p_{k−2}, q_k = a_k q_{k−1} + q_{k−2}, whence p_0 = 0,
q_0 = 1, p_1 = 1, q_1 = a_1. Every denominator is odd (3^{p} − 2^{q} is
odd for q ≥ 1, and 3^{p_0} − 2^{q_0} = −1), and the j-th term has 2-adic
valuation q_{j+1} + q_j − 1, which is why the series converges in Z_2.
Page 144 adds, from displays (1) and (5), Φ(c_α) = (3Φ(1c_α) + 1)/2 for
the characteristic word c_α (letters j ≥ 1) and Φ(0c_α) = 3Φ(1c_α) + 1
for the lower mechanical word 0c_α (letters ⌊(j+1)α⌋ − ⌊jα⌋, j ≥ 0).

## Proof and use

**Read status: claims checked; proof not verified.** The proof is
Section 3 (pages 149–155): the set M_2 of 2-adic integers whose digits
form a rational or irrational upper mechanical word (Definition 10), the
Halbeisen–Hungerbühler counting function ϕ (Definition 13), a right-gap
function on the rationals (Definition 16) and Lemmas 11–21; page 154
states that Theorem 1 follows immediately from Lemma 17. The lemmas were
not read.

The corpus takes the theorem as the printed handle for exact 2-adic seeds
of an explicit aperiodic word:
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/family_seed_cantor_avoidance/_index|the family_seed_cantor_avoidance lead]]
names it, with Corollary 2, as the only such handle in print, and its
"López–Stoll-type" series for its own word families is the lead's
extension, not this statement. Cautions for a consumer: the theorem
covers only the intercept-0 mechanical words 1c_α, and c_α, 0c_α through
the page-144 relations — the corpus's canonical word
W(n) = ⌊(n+1)β⌋ − ⌊nβ⌋ (n ≥ 0) of slope β = log_3 2 is 0c_β, so its seed
is 3Φ(1c_β) + 1; the partial sums are rationals with odd denominators and
the theorem asserts 2-adic convergence only, the real-valued analog of
Section 4 being a different object; and nothing is proved about the digit
complexity of Φ(1c_α), which the paper's examples only suggest.
