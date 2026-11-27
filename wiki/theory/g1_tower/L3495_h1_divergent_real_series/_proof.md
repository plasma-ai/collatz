---
name: theory/g1_tower/L3495_h1_divergent_real_series/_proof
title: An H1 formal word can have a divergent real word series — proof
desc: |
  Complete author-recorded argument with explicit hypotheses and scope.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# An H1 formal word can have a divergent real word series — proof

Set $c_s=\lceil\sqrt{s}\rceil$. Every filler position has depth zero; its next anchor has discounted depth at least

$$
12(s+1)-2g_s=10+4c_s>0.
$$

Thus no zero is pd. For a point in the preceding one-run with remaining depth $a$, the next anchor is $a+g_s$ steps away. The pd inequality forces

$$
12(s+1)-2(a+g_s)\le3a,
\qquad 5a\ge10+4c_s.
$$

The lower bound tends to infinity with $s$. Anchor times grow quadratically while their depths grow linearly, so $3d_{t+j}-2j\to-\infty$ for fixed $t$. Its maximum is finite and attained. Choosing a maximizing future position gives a pd point, so pd times are cofinal. The preceding lower bound proves H1.

After block $s$ the cumulative numbers of ones and zeros are

$$
O_s=2s(s+1),\qquad
E_s=3s^2+4s-2\sum_{r=1}^s\lceil\sqrt r\rceil
    =3s^2+O(s^{3/2}).
$$

The zeros of block $s$ deposit the coefficient
$2^{E_{s-1}}(2^{g_s}-1)$ at odd index $O_s$. Its real contribution has logarithm

$$
E_s-(\log_2 3-1)O_s+\log_2(1-2^{-g_s})
=(5-2\log_2 3)s^2+O(s^{3/2})\longrightarrow+\infty.
$$

The coefficient of $s^2$ is positive since $3<4$. Thus even the terms fail to tend to zero. The exact finite evidence checks the first forty blocks and the specified large terms. The asymptotic argument, not those samples, proves divergence.

This is a formal-word theorem. It refutes using real convergence as an unconditional H1 premise. It does not refute a bound conditional on one positive integer realizer and an additional reciprocal estimate. The coefficient-body certificate uses finite $F_L$ and therefore avoids that premise.
