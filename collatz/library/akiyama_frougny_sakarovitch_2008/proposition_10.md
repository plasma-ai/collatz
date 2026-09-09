---
name: library/akiyama_frougny_sakarovitch_2008/proposition_10
title: "Proposition 10: length-k suffixes are residues modulo p^k"
desc: |
  For every integer k and every word w in A^k there is a unique integer n,
  0 ≤ n < p^k, such that w is the suffix of length k of the p/q-expansion of
  all integers m congruent to n modulo p^k (Israel J. Math. 168 (2008), page
  65).
tags: []
sources: []
created: 2026-09-09T20:37:38Z
updated: 2026-09-09T20:37:38Z
---

# Proposition 10: length-k suffixes are residues modulo p^k

[[library/akiyama_frougny_sakarovitch_2008/_index|Source digest]]

## Statement

Setting: p > q ≥ 1 coprime, A = {0, …, p − 1}, and ⟨m⟩_{p/q} the
p/q-expansion of the integer m (the word of
[[library/akiyama_frougny_sakarovitch_2008/theorem_1|Theorem 1]]), read
with its least significant digit at the right end; for m with fewer than k
digits the suffix of length k is taken with leading zeros, as footnote 4
on page 66 explains.

Proposition 10. For every integer k and every word w in A^k, there exists
a unique integer n, 0 ≤ n < p^k such that w is the suffix of length k of
the p/q-expansion of all integers m congruent to n modulo p^k. (Page 65;
Section 3.2.2, "Suffixes".)

## Proof and use

**Read status: claims checked; proof not verified.** Read on the page
image of page 65 of the held copy (SHA-256 `be565d94…`), the proof and
footnote on the page image of page 66. The printed proof iterates the
division k times, q^k n_0 = p^k n_k + q^k π(a_{k−1} ⋯ a_0) (display (4)
on page 66), subtracts the same relation for m, and uses Lemma 5 to get
n ≡ m (mod p^k) iff the two length-k suffixes agree (display (5)); the
count of p^k words in A^k gives the second part. Section 3.2.3 (pages
66–67) reformulates the proposition as a "boosted Pascal machine" whose
k rightmost wheels run through every configuration once per period p^k,
and describes the odometer of the system as a digit-to-digit right
sequential transducer (Figure 3 for 3/2).

In the corpus,
[[research/spine_potential/g1_tower_kill_l527/routes/afs_tape_dichotomy/_index|L527's
afs_tape_dichotomy route]] reads the proposition, at p = 3, as "AFS Prop.
10 reads base-3 residues off the LSD end — the two ends of the tape are the
two completions"; the first clause matches the print (the length-k suffix
determines and is determined by the residue modulo 3^k), the second is the
route's own gloss.
