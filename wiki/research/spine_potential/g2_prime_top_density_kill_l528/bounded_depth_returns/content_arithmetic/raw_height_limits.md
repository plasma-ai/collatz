---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/content_arithmetic/raw_height_limits
title: Low positive entropy does not force raw surplus
desc: Formal P5 tapes can have arbitrarily small positive factor entropy and bounded surplus for every raw periodic continuation.
tags: []
sources: []
created: 2026-10-25T00:50:00Z
updated: 2026-10-25T00:50:00Z
---

# Low positive entropy does not force raw surplus

***

This author-recorded construction bounds the actual unnormalized
periodic height, not merely a crude repetition score. It does not
bound the primitive forms of
[[theory/g2_divergence/L1019_original_seed_periodic_certificates/_index|the exact periodic certificate]].

For an integer q>=1, concatenate depth cells

```text
2^(q-1) (2+epsilon_j),  epsilon_j in {0,1},
```

where the exponent denotes repeated depth symbols and the bits are
independent and fair. A cell's parity code is
`(110)^(q-1) 1^(2+epsilon) 0`, of length 3q or 3q+1. The two
codes are prefix-free. Define

```text
K_q=4q(24+2 ceil(log_2 q)).
```

There is a positive-measure class for which, simultaneously for all
preperiod lengths a>=0 and period lengths p>=1, the first mismatch
with the continuation determined by those actual bits satisfies

```text
M(a,p)<a+p+K_q+(a+p)/40+1.                            (1)
```

Indeed, conditional on any finite prefix, a prescribed further
l-bit continuation has probability at most `4*2^(-l/(4q))`.
Ignore an initial partial cell; at least floor(l/(4q))-1 completed
fresh cells prescribe independent choices. The estimate also holds
when the initial prefix has exposed the current cell's choice.
Conditioning on the first a+p actual bits and summing over all pairs
gives, with r=2^(-1/(160q)),

```text
Pr[any failure of (1)]
 <=4*2^(-K_q/(4q)) sum_(t>=1) t r^t
 =4*2^(-K_q/(4q)) r/(1-r)^2 <1/4.
```

The exact inequalities `(1+1/(320q))^(160q)<2` and
`1/(1-r)<321q` follow by bounding the binomial expansion by
`sum_(j>=0)(1/2)^j`. The last probability is at most
`4*321^2/2^24<1/4`. Different pair events need not be independent.

Almost surely every finite epsilon word occurs, by disjoint trials.
Intersect this full-measure property with (1). The depth factor
entropy is exactly 1/q bit per depth symbol. The parity factor
entropy lies between 1/(3q+1) and 1/(3q) bits per shortcut symbol:
arbitrary cell words give the lower bound, while the bounded start
phases and at most one bit per 3q positions give the upper bound.
For the lower bound with variable code lengths, partition the 2^n
cell words into at most n+1 total lengths, or extend each prefix-free
code to length (3q+1)n. Thus these entropies are positive and can be
arbitrarily small. They are factor-count rates, not claims about a
stationary entropy measure.

There are infinitely many depth-three anchors, all pd. Every run
has depth at least two, so formal growth is uniformly exponential
and the real deposit series converges. No integer realization is
asserted.

For the actual raw original-seed form, its height h_raw is at least
`3^(O_v)|3^(O_u)-2^p|`. The elementary estimate in
[[theory/g2_divergence/L1021_raw_primitive_surplus_separation/_proof|the raw-height portion of the separation proof]]
uses only the P5 grammar and gives

```text
log_2 h_raw>(21/20)(a+p)-102.
```

Combining with (1) yields

```text
M(a,p)-log_2 h_raw<K_q+103-(a+p)/40
```

for every raw continuation at every parity cut. Its odd primitive
gcd adds log_2(g) to the surplus without reducing exact precision.
That term is not controlled here. Indeed
[[theory/g2_divergence/L1021_raw_primitive_surplus_separation/_index|the hierarchical construction shows it can be unbounded on a tape with bounded raw surplus]].
Neither formal class is a counterexample to a statement conditioned
on an actual positive divergent integer orbit. Full content or a
different pointwise arithmetic input remains available.
