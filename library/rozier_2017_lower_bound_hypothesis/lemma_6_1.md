---
name: rozier_2017_lower_bound_hypothesis/lemma_6_1
title: "Lemma 6.1: I_0(j, j−1) explicitly, with displays (35)–(36)"
desc: |
  For j ≥ 2, I_0(j, j − 1) = {n_{j,k}}_{k=0}^{j−1} with n_{j,0} = 2^j − 2
  and n_{j,k} = (2/3)^k (b_k(j − k) 2^{j−k} − 1) − 1, b_k(l) = 2^{-l} mod
  3^k, and I_0(j, j − 1) ≥ 2^{j/(1+log₂3)} − 2; page 21. Display (36),
  b_k(l) ≥ 3^k/(e (l + k)^D), is the conjectural discrete-log floor LBH
  roughly amounts to here.
tags: []
sources: []
created: 2026-09-09T18:03:29Z
updated: 2026-10-07T07:36:37Z
---

# Lemma 6.1: I_0(j, j−1) explicitly, with displays (35)–(36)

[[rozier_2017_lower_bound_hypothesis/_index|Source digest]]

***

## Statement

Setting (pages 9 and 21). I_0(j, q) is the set of integers 1 ≤ n ≤ 2^j
with exactly q odd terms among n, T(n), …, T^{(j−1)}(n); the section
opens: "we know very little about the smallest element of the set
I_0(j, q) in all cases where log₃ 2 < q/j < 1", and treats the simplest
case q = j − 1, for which #I_0(j, j − 1) = j.

**Lemma 6.1** (page 21). For j ≥ 2 the set I_0(j, j − 1) consists of the
j integers n_{j,k}, 0 ≤ k ≤ j − 1, given by

    n_{j,0} = 2^j − 2   and   n_{j,k} = (2/3)^k (b_k(j − k) · 2^{j−k} − 1) − 1

for 1 ≤ k ≤ j − 1, where b_k(l) denotes 2^{-l} mod 3^k; and every element
of I_0(j, j − 1) is at least

    2^{j/(1+ρ)} − 2                                                   (32)

with ρ = log₂ 3.

Page 22 continues: the effective bound (32) grows exponentially but is
"quite weak compared to LBH", which asserts in this case that

    min I_0(j, j−1) ≥ j^{-C} 2^{(1−H(1−1/j))j} ∼ e^{-1} j^{-(C+1)} 2^j.    (35)

A simple calculation, not printed, turns the assumption (35) on the
n_{j,k} into what the paper calls "the roughly equivalent lower bound"

    b_k(l) ≥ 3^k / (e · (l + k)^D)   for all k, l positive integers,   (36)

with D ≈ C + 1 a constant; "To our knowledge, proving (36) is a
non-trivial problem in number theory." The group (Z/3^kZ)* is cyclic of
order 2·3^{k−1}, so b_k is periodic with period 2·3^{k−1} and
b_k(2·3^{k−1}) = 1; "The inverse functions b_k^{-1} are the discrete
logarithms in base 1/2, modulo 3^k. Thus, the hypothetical lower bound
(36) may be related to the distribution of discrete logarithms [6], which
is expected to be uniform." Section 6.2 tests LBH with C = 0 on all
n_{j,k} with 0 ≤ k < j ≤ 10000, finds 3741 failures, and reports the
three largest corrections c(n_{85,56}) = 0.865…, c(n_{2858,1270}) =
0.817…, c(n_{5461,488}) = 0.813…, which do not improve the bound (19).

## Proof and use

**Read status: claims checked; proof not verified.** The lemma, its
proof and displays (32)–(36) with the discrete-logarithm remark were read
on the page images of pages 21–22. The proof shows that T^{(k)}(n_{j,k})
= b_k(j − k) · 2^{j−k} − 2 is the only even term among the first j − 1
iterates and that 1 ≤ n_{j,k} ≤ 2^j, then bounds n_{j,k} ≥ 2^{j−ρk} − 2
(display (33), from b_k ≥ 1) and n_{j,k} ≥ 2^k − 1 (display (34), since
b_k(l) 2^l − 1 is a non-zero multiple of 3^k), and minimizes
max(k, j − ρk) over k. Not checked here; the "simple calculation" behind
(36) is not printed.

In the corpus,
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/deficit_ceiling_reformulation/_index|L527's deficit_ceiling_reformulation route]]
lists Lemma 6.1 and display (36) among its sources, reads (36) as the
2^{-l} mod 3^k floor to which the simplest open stratum reduces, and
reads the lemma as the minimal-lift dictionary for one-even-letter
cylinders (the print's n_{j,k} places the single even term at each
position k, not only the last);
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/sustainable_class_residue_floor/_index|sustainable_class_residue_floor]]
cites the floor (32) as the one printed floor strictly inside the
supercritical regime, "by inverse powers of 2 mod 3^k", and generalizes
its mechanism to a fixed number t of even letters;
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/pin_deficit_ledger/_index|pin_deficit_ledger]]
names the same mechanism as the t = 1 prior art;
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/published_frontier_baseline/_index|L528's published_frontier_baseline lead]]
records the explicit q = j − 1 floor; and
[[../wiki/research/wall/wallk/backward_walk_duality_certificates_l564/routes/minima_growth_law/_index|L564's minima_growth_law route]]
takes the discrete-logarithm remark as the published name of its
obstruction at the other prime. Cautions: (35) and (36) are consequences
of the conjecture LBH, not theorems, and "roughly equivalent" is the
paper's own phrase; the proved floor (32) is exponential but far below
LBH's 2^j/(e j^{C+1}); and the lemma is about I_0(j, j − 1), the integers
up to 2^j with exactly one even term among their first j iterates.
