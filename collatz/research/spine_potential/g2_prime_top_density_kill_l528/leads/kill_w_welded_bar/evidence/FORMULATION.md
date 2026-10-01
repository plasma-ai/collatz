---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/kill_w_welded_bar/evidence/FORMULATION
title: Formulation frozen before probe
desc: The formulation frozen before execution — the block-capacity currency probe against the KILL-W boundary.
tags: []
sources: []
created: 2026-07-29T22:21:23Z
updated: 2026-07-29T22:21:23Z
---

# Formulation frozen before probe

***

## Lead as posed

`kill_w_welded_bar`: measure the per-dyadic-block funding

\[
\beta_j=\sum_{\substack{k:\ x_k\ {\rm odd}\\2^j\le x_k<2^{j+1}}}
\log_2\!\left(1+\frac1{3x_k}\right)
\]

on the filed geometric-tower realizer and on seeds \(27,703,26623\), with
no false fire on these convergent controls. Check the advertised conversion
constant \(1/6\) bit per block and its dependence on distinctness.

## Exact sharpening actually probed

1. Reconstruct the filed \(V=2\), slope \(3/5\), length-at-least-200
   geometric-tower word and its least odd Terras realizer; verify its word and
   run every named seed to its first 1 under an explicit step cap.
2. For every occupied block, check exactly
   \(\prod(1+1/(3x_k))^6\le2\), which is equivalent to
   \(\beta_j\le1/6\), without floating-point deciding the inequality.
3. Exhaust the *full* distinct-odd block capacity through \(j=16\) with the
   same exact comparison. The analytic reason for the uniform constant is
   \(\log(1+u)\le u\) plus the midpoint bound
   \(2\sum_{y\ {\rm odd},\,2^j<y<2^{j+1}}1/y<\int_{2^j}^{2^{j+1}}dt/t
   =\log2\).
4. Negative control: count every point in a full block twice. This removes
   the distinct-values input and must break the \(1/6\) cap.

This does **not** test KILL-W's quantified assertion on
`Div + CT + H2`: no divergent integer orbit is available, and every finite
realizer is compatible with eventual convergence. It tests the exact
currency conversion and the advertised no-false-fire battery only.

