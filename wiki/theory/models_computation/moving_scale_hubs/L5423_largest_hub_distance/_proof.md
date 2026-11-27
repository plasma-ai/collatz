---
name: theory/models_computation/moving_scale_hubs/L5423_largest_hub_distance/_proof
title: "Largest exit groups control the complete distance \u2014 argument"
desc: "A dyadic band bound retains every incoming arm and the logarithmic factor in the largest-group reduction."
created: "2026-10-26T23:10:49Z"
updated: 2026-10-26T23:13:37Z
---

# Largest exit groups control the complete distance — argument

[[theory/models_computation/moving_scale_hubs/L5423_largest_hub_distance/_index|Claim and standing]]

For every occupied odd vertex \(v\), let \(h(v)\) be the number of sources
visiting it and \(g(v)\) the size of its complete upper-exit group. Then

\[
0\le h(v)(g(v)-h(v))\le \frac{g(v)^2}{4}\le\frac{G^2}{4}.
\]

In an odd dyadic band \([2^r,2^{r+1})\), the total weight
\(\omega(v)=2^{-\lfloor\log_2v\rfloor}\) is \(1/2\) when \(r\ge1\),
and is \(1\) when \(r=0\). Summing the exact identity
\(Z=2\sum_v\omega(v)h(v)(g(v)-h(v))\) over the bands from \(r_0\) to
\(K-1\) proves the bound. There are no occupied vertices in the empty case.

Since \(K+1=\log_2 A+2\), the displayed logarithmically improved bound on
\(G\) gives \(Z=O(A^{163/128})\). For the other consequence, fix a fertile
odd point \(w\) on a hypothetical unbounded orbit. The direct support
construction of L5416 gives at least
\(c_w A^{41/64}/\log A\) endpoints across the two heights, with one
common exit at each height. Thus
\(\max(G(A),G(2A))\ge c'_w A^{41/64}/\log A\), contrary to any eventual
power \(\rho<41/64\).

The band calculation applies to either control map with the same path
definitions. The separating input is the literal \(3x+1\) boxed support
floor, not a probabilistic law for words.
