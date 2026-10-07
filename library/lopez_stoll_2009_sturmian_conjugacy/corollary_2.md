---
name: lopez_stoll_2009_sturmian_conjugacy/corollary_2
title: "Corollary 2: the generalized continued fraction for −1/Φ(1c_α)"
desc: |
  −1/Φ(1c_α) as a generalized continued fraction convergent in Z_2, with
  B_0 = 3, B_1 = −1, A_1 = 2^{a_1}, A_{k+1} = 2^{q_{k+1} − q_{k−1}} and
  B_{k+1} = 3^{(−1)^{k+1}} 3^{p_{k−1}} c_k, c_k the geometric quotient
  (3^{p_k a_{k+1}} − 2^{q_k a_{k+1}})/(3^{p_k} − 2^{q_k}), as printed.
tags: []
sources: []
created: 2026-09-09T15:13:08Z
updated: 2026-10-07T10:05:26Z
---

# Corollary 2: the generalized continued fraction for −1/Φ(1c_α)

[[lopez_stoll_2009_sturmian_conjugacy/_index|Source digest]]

***

## Statement

Corollary 2 (page 145). For α, (p_k/q_k) and 1c_α as in
[[lopez_stoll_2009_sturmian_conjugacy/theorem_1|Theorem 1]], the
following holds in Z_2:

    −1/Φ(1c_α) = B_0 + A_1 / ( B_1 + A_2 / ( B_2 + A_3 / ( B_3 + ··· ) ) ),

where

    B_0 = 3,
    B_1 = −1,                          A_1 = 2^{q_1} = 2^{a_1},
    B_{k+1} = 3^{(−1)^{k+1}} · 3^{p_{k−1}} · c_k,
    A_{k+1} = 2^{q_{k+1} − q_{k−1}},

and c_k = (3^{p_k a_{k+1}} − 2^{q_k a_{k+1}}) / (3^{p_k} − 2^{q_k}) for
k = 1, 2, 3, ....

The display and the coefficient table are the print's, read on the page
image of page 145. Page 144 announces the corollary as the main result,
"a convergent generalized continued fraction expansion of −1/Φ(1c_α) in
Z_2, formally with rational integers as partial denominators and
numerators". Readings, not printed clauses:
each c_k is the geometric sum
Σ_{i=0}^{a_{k+1}−1} 3^{p_k i} 2^{q_k (a_{k+1}−1−i)}, an integer; the
factor 3^{(−1)^{k+1}} is 3 for odd k and 1/3 for even k,
and since p_{k−1} ≥ 1 for k ≥ 2 every B_{k+1} is an integer; the
numerators A_k are powers of 2 whose exponents grow with the convergents,
which is the source of the 2-adic convergence. Example 3 (page 145)
is the golden-ratio case α = 1/γ, a_k = 1, where the expansion reads
3 + 2^{F_1}/(−1 + 2^{F_2}/(3^{F_0+1} + 2^{F_3}/(3^{F_1−1} + ···))) with
F_k the Fibonacci numbers; the paper notes that this expansion converges
in Z_2 but diverges in R by oscillation between two irrational limit
points.

## Proof and use

**Read status: claims checked; proof not verified.** The proof is the
last item of Section 3, on page 155: it reads Lemma 19 (page 154) as the
determinant formula of the expansion, takes A_k and B_k for k ≥ 2 from
display (11) (page 154) and fixes B_0, A_1 and B_1 from the first two
convergents. The lemmas it rests on were not read.

No corpus page uses the continued fraction itself; the corpus cites it
together with Theorem 1 as the printed handle for exact seeds
([[../wiki/research/spine_potential/g1_tower_kill_l527/leads/family_seed_cantor_avoidance/_index|the family_seed_cantor_avoidance lead]]).
A consumer must keep the 2-adic and real readings apart: the same
expansion is evaluated in Section 4 over the reals through the devil's
staircase Φ_R and its dual Φ*, where convergence is a separate question.
