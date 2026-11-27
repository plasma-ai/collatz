---
name: theory/g2_divergence/L8789_shallow_pd_paid_height_selection/_refutation
title: "A shallow pd cut need not give a cheaper height companion \u2014 argument"
desc: "Exact argument, scope and controls at author standing."
tags: []
sources: []
created: 2026-10-28T06:49:18Z
updated: 2026-10-28T06:49:18Z
---

# A shallow pd cut need not give a cheaper height companion — argument

***

Take $n=27$ and $k=16$, indexing odd times from zero. Then $p_k=21$,
$T^{21}(27)=593$, $d(593)=1$ and the complete envelope is $D_{27}(21)=3$.
All states through clock 58 are at least 27. Exact odd-time iteration of
every $m=1,\ldots,26$ gives
$$
H_m(q_{16})\ge\frac{4294967296}{43046721}
>2\frac{1243611136}{43046721}=2H_{27}(21).
$$
The full bank, odd clocks, states, heights and input tail certificate are in
the shared evidence asset `source_lock.json`. The checker independently
reconstructs each orbit and the complete envelope. For the latter it either
reaches the known 1,2 cycle or reaches a clock $K$ with
$(x_K+1)^3\le2^{2(K-H)}$, where $H=58$. The universal bound
$T^h(z)+1\le(3/2)^h(z+1)$ and $27/32<1$ make every unobserved future
score at clocks up to $H$ nonpositive. Backward maxima therefore give the
complete, not truncated, envelopes.

This refutes the displayed finite-prefix supplier on the entire paid bank.
The orbit of 27 ultimately descends, so it does not refute a supplier
conditioned on an actual divergent global minimum. Nor does it exclude
a source-dependent height bound larger than two.
