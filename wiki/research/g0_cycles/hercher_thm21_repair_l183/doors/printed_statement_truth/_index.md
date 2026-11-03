---
name: research/g0_cycles/hercher_thm21_repair_l183/doors/printed_statement_truth
desc: |
  Door: is the printed Theorem 21 STATEMENT true, its broken proof
  notwithstanding? Answered yes by L183 part C, after the author's
  corrigendum: the window of m2 consecutive minima maximizing
  sum log2(n_i+1) closes the Lemma 20 chain around the window, and a
  convex vertex bound gives the printed width. Theorem 21' alone
  cannot decide it (looser at m2 = 2). L119's by-product rows rest
  on part C.
tags: []
sources: []
status: complete
created: 2026-07-23T17:30:00Z
updated: 2026-10-07T22:28:52Z
---

# research/g0_cycles/hercher_thm21_repair_l183/doors/printed_statement_truth

[[research/g0_cycles/hercher_thm21_repair_l183/doors/_index|..]]

***

The parent claim shows the printed PROOF of Hercher's Theorem 21 is
broken: for the window it takes, the step bounding the later window
minima does not follow from the ingredients it cites. The question
here: is the printed statement -- the width
W = (97(m-m2)+73)/(54 X0) + 3/(2^v-1) + 3(m2-1)/(2^v-1)^delta --
nevertheless TRUE?

It is: [[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183 part C
proves the printed statement]], re-deriving the author's corrigendum
to the JIS article. The leverage needed is a different choice of
window, not a lower bound on each later minimum. For the m2
consecutive minima of maximal sum x_i = log2(n_i + 1), maximality
against the window shifted back by one, with Lemma 20 at the pair
entering the window, closes the chain x_{i+1} < delta x_i around the
window. The window's x-vector then lies in a polyhedron whose vertices
are the rotations of v(1, delta, ..., delta^{m2-1}), and convexity
bounds its sum of 3/(2^{x_i} - 1) by the vertex value, which is at
most the printed window terms. The argument bounds only the window's
sum, never an individual later minimum, which is why the per-term form
of the printed step stays underivable.

Theorem 21' alone does not decide the question: it is strictly
tighter than the printed W at every measured calibration point, but
at m2 = 2 its width is certifiably LARGER than the printed one. Nor
can the printed proof's own window carry the step: the parent's
whole-cycle witness meets Lemma 8, Lemma 20 on every cyclic pair, the
floor and the total K, with a window that is even k-maximal, and
violates the aggregate bound -- the window must be chosen by its
x-sum.

Every Theorem-21 consumer in Hercher's paper rests on part C as
printed, and is also covered by Theorem 21' at its own parameters
(the parent's consumer map; Corollary 24 row 3 at its certified
4.6403e18, not the JIS print's 4.68e18). In the corpus, the
by-product rows of
[[theory/g0_cycles/L119_hercher_ladder_stall/_index|L119, the Hercher
ladder stall]] (m <= 100, 124, 186, 669) rest on part C.
