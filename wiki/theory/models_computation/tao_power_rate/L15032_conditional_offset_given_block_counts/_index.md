---
name: theory/models_computation/tao_power_rate/L15032_conditional_offset_given_block_counts
desc: |
  Given the exact count in every block, the fair offset law
  has a square integrable density precisely from length 15.
tags: []
sources: []
id: L15032
statement: |
  Use iid counts r of ones in t-bit blocks, t>=1. Given the
  counts choose the blocks independently and uniformly. Let
  s_j be successive one positions, X=sum_j 3^(j-1) 2^(-s_j)
  and R_r=3^r/binom(t,r). Given the counts the law of X on
  Z_3 is almost surely singular if E ln R_r>=0. Otherwise it
  almost surely has a square integrable density f for Haar
  probability. For every a>0, E ||f||_2^(2a)<infinity iff
  E R_r^a<1 in this case. For independent fair bits the
  singular range is exactly t<=14. [map: Syracuse offset]
status: proved
tier: 0
depends_on: [L14301]
created: 2026-12-24T19:06:43Z
updated: 2026-12-24T19:06:43Z
---

# theory/models_computation/tao_power_rate/L15032_conditional_offset_given_block_counts

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15032_conditional_offset_given_block_counts/_proof|_proof]]: Compare the number of placements and the number of trits.
Prediction using past counts controls deterministic blocks.

***

**At block length 15 the fair conditional law changes from
singular to square integrable.**

## Statement

Write $s_j$ for the position of the $j$th one and
$X=\sum_j3^{j-1}2^{-s_j}$ for the offset. Sample independent
blocks of length $t\ge1$ with identically distributed counts
$r$. Given the counts choose independently among the
$N_r=\binom tr$ placements, with equal weights. Put
$R_r=3^r/N_r$. Use Haar probability on $\mathbb Z_3$.
The statement concerns the conditional law given the entire
list of counts.

* If $\mathbb E\ln R_r\ge0$, the conditional law is singular
  almost surely, including at equality.
* Otherwise it has a square integrable density $f$ almost
  surely and for every $\alpha>0$,
  $$
   \mathbb E\|f\|_2^{2\alpha}<\infty
                 \iff \mathbb E R_r^\alpha<1 .
  $$

For fair bits the first case holds for $t\le14$, the second
for $t\ge15$. The expected square norm can be infinite even
when the density is square integrable almost surely.

## Standing

[[../library/freund_2026_ordinary_collatz_trajectories/sharp|Freund, SHARP]] reveals adjacent pairs of counts to
obtain an unconditional bound. The separate prediction with
successive counts in the article handles blocks with no choice
left. L14301 controls the stationary part of that argument.
The conclusion is for a random input. It gives no pointwise
bound for a prescribed integer.

## How to verify

Use `ph_exact_counts`, `ph_causal_counts`, `ph_seen_energy` and
`ph_paired_pressure` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`. The
two integer comparisons are in `paper/checks/elementary_checks.py`.
