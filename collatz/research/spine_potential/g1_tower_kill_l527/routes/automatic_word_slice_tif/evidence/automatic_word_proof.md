---
name: research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/evidence/automatic_word_proof
title: Exact infinite argument for the probed witness
desc: The exact infinite argument that the probed five-state 2-automatic witness satisfies DIV* and H1 in the TENDING form for all N — blockwise the word is 1^{d_m} 0^{2^m - d_m} with d_m = ceil(2^{m+1}/3) (ceil, not floor, is the correct threshold count), anchor scores place the pd positions exactly at the odd-m anchors with depths tending to infinity, and the block-boundary ones count forces P_N -> infinity because 3^2 > 2^3.
tags: []
sources: []
created: 2026-07-31T15:26:17Z
updated: 2026-07-31T15:26:17Z
---

# Exact infinite argument for the probed witness

***

For `m>=1`, on `[2^m,2^(m+1))` the word is `1^d_m 0^(2^m-d_m)`, where `d_m=ceil(2^(m+1)/3)`. Comparison of a binary suffix to `.101010..._2=2/3` is implemented by the five recorded DFAO states. (The pre-run formulation wrote `floor`; the first execution found the boundary error at `n=3`. Since a finite truncation equal to the threshold prefix is still strictly below the nonterminating number `2/3`, `ceil` is the correct count.)

For `m>=3`, the anchor score is `3d_m-2^(m+1)`, equal to `2` for odd `m` and `1` for even `m`. Scores within a 1-run fall by 5 per step, and zero scores are `-2n`. Hence, after the finite merged initial run, the pd positions are exactly the odd-`m` anchors. Their depths `d_m` tend to infinity, so H1 holds in the eventually-always TENDING form.

At a power-of-two block boundary `N=2^(m+1)`, the ones count is `sum_{j=1}^m floor(2^(j+1)/3) = (2/3)N+O(m)`. Thus `O_N log2(3)-N = (2 log2(3)/3-1)N+O(log N) -> +infinity`; the coefficient is positive exactly because `3^2>2^3`. Within a block the margin first increases through all ones and then decreases through all zeros, so its minimum occurs at a boundary. Therefore `P_N=3^O_N/2^N -> infinity`; since `H_N=P_N(1+S_N)>=P_N`, DIV* holds.
