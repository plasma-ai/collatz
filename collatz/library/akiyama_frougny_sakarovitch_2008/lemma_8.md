---
name: library/akiyama_frougny_sakarovitch_2008/lemma_8
title: "Lemma 8: the divisibility obstruction to pumping a suffix"
desc: |
  Let w be in L_{p/q} and w = uv a proper factorization. Then uv^k
  belongs to L_{p/q} only if q^{(k−1)|v|} divides π(w) − π(u) (Israel J.
  Math. 168 (2008), page 65) — the pumping obstruction behind Corollary 9
  and Proposition 26.
tags: []
sources: []
created: 2026-09-09T20:37:38Z
updated: 2026-09-09T20:37:38Z
---

# Lemma 8: the divisibility obstruction to pumping a suffix

[[library/akiyama_frougny_sakarovitch_2008/_index|Source digest]]

## Statement

Setting: p > q ≥ 1 coprime, A = {0, …, p − 1}, L_{p/q} the set of
p/q-expansions of the nonnegative integers (Section 3.2, page 64), and π
the evaluation map of the p/q number system, π(a_{k−1} ⋯ a_0) =
Σ (a_i / q)(p/q)^i. A factorization w = uv is proper when neither factor
is empty, and |v| is the length of v.

Lemma 8. Let w be in L_{p/q} and w = uv be a proper factorization of w.
Then uv^k belongs to L_{p/q} only if q^{(k−1)|v|} divides π(w) − π(u).
(Page 65.)

## Proof and use

**Read status: claims checked; proof not verified.** Read on the page
image of page 65 of the held copy (SHA-256 `be565d94…`). The printed
proof, read on the same image but not verified, telescopes
π(uv^k) − π(uv^{k−1}) = (p/q)^{(k−1)|v|} (π(uv) − π(u)) and observes that
this must be an integer. The paper uses the lemma for Corollary 9
([[library/akiyama_frougny_sakarovitch_2008/corollary_9|L_{p/q} is not
context-free]], with the classical pumping lemma) and for Proposition 26
([[library/akiyama_frougny_sakarovitch_2008/proposition_26|no infinite
expansion but 0^ω is eventually periodic]]).

In the corpus,
[[research/spine_potential/g1_tower_kill_l527/routes/afs_tape_dichotomy/_index|L527's
afs_tape_dichotomy route]] transcribes the lemma faithfully as "uv^k ∈
L_{3/2} forces q^{(k−1)|v|} to divide π(uv) − π(u)" and reads it, at
q = 2, as a printed 2-adic valuation obstruction against any sequential
realizer that would pump; that reading is the route's, the print stating
only the divisibility.
