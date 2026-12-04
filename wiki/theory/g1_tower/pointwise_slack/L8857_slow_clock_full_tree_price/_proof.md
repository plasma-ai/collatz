---
name: theory/g1_tower/pointwise_slack/L8857_slow_clock_full_tree_price/_proof
desc: |
  Complete author argument for L8857.
tags: []
sources: []
created: 2026-10-28T11:39:39Z
updated: 2026-10-28T11:39:39Z
---

# theory/g1_tower/pointwise_slack/L8857_slow_clock_full_tree_price/_proof

***

## Geometric price of a subtotal

Give the source leaf position zero and toll leaf i+1 position B_i.
For a toll-only subset with extreme indices l and u, distinct
binary and ternary valuations give smooth part
2^B_l 3^(N-B_(u+1)). Keeping its last positive term shows
out(subtotal)>=2^(B_u-B_l)C_u>=2^diameter.

For a source-containing subset with largest leaf q and first omitted
toll j, put j=q if the whole prefix is present. Its smooth part is
2^B_j 3^(N-B_q). To see the binary valuation, the prefix before the
first omitted toll is 2^B_j 3^(N-B_j)m_j, with m_j odd, while later
selected tolls have larger valuations. The least ternary valuation
comes from the unique last selected leaf. Positivity now gives

```text
out(subtotal)>=M*3^B_q/2^B_j>=M*(3/2)^B_q.
```

Its diameter is B_(q-1)<=B_q. Since M>=1 and 3^2>2^3, every
internal node has log2 out(subtotal)>=diameter/2.

## Separated clock positions

Put k=max K_i and greedily select toll positions starting at B_0=0,
taking the first next position at distance at least k. Consecutive
selected gaps are less than 2k, because all original gaps are at
most k, and the final gap to B_(n-1) is less than k. If r positions
are selected, then B_(n-1)<(2r-1)k and N<=B_(n-1)+k<2rk.

Let S=sum_proper log2 out(sigma_v). The
[[theory/g1_tower/pointwise_slack/L8856_tree_diameter_price/_index|harmonic
diameter bound]] therefore gives, with l=floor(r/R),

```text
S>=k(r H_l-Rl)/[2(R-1)].
```

Since r>=N/(2k), r tends to infinity. For all sufficiently large r,
H_l-1 is nonnegative; Rl<=r and rk>N/2 then imply

```text
S/N >= (H_l-1)/[4(R-1)] -> infinity.
```

The estimate is independent of the tree. The early cases where
H_l-1<0 are irrelevant to this asymptotic conclusion.

## Retain every gcd credit

The leaf core log sum satisfies L=log2 M+sum log2 C_i<=log2 M+.951N.
By [[theory/g1_tower/pointwise_slack/L8855_full_tree_prime_accounting/_index|the
full prime accounting bound]],

```text
P_delta>=delta log2 X+(delta/2)S-(1+delta/2)L.
```

Here log2 X>=0, L=O(N), and S/N tends to infinity uniformly over
the trees. This proves the claim for every fixed delta>0 and R.

## Certificate interpretation and limits

The [[research/spine_potential/pointwise_slack/trees|conditional
fixed-dimensional local estimate]] produces
Lambda<=P_delta+sum_v c(r_v,delta). For bounded arity its constants
can be enlarged to a common nonnegative constant. Since Lambda<=N,
this full-price inequality is eventually automatic under the theorem's
hypotheses. The elementary price theorem itself uses no external
arithmetic theorem.

This does not exclude integer paths. A source-specific theorem forcing
a cheaper tree would itself contradict their existence; it has not
been disproved. Selective prices, variable local slack, unbounded arity,
unequal clocks and paths with k not o(N) are outside the conclusion.
No assumption k=o(N) follows merely from growing clocks.
The positive-source and positive-summand bounds do not extend to
native minus. The analogous native-five geometry only gives another
expensive full certificate, not a positive-three exclusion.
