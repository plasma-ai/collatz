---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/clearing_examples
desc: "A gain-two clearing family and a failed coherent lift distinguish legal suffix extraction from a first-gain supplier."
tags: []
sources: []
created: 2026-10-27T00:50:00Z
updated: 2026-10-27T00:50:00Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/clearing_examples

***

## A positive clearing test

For an actual prefix `1^k00`, `k>=4`, the formal word
`v=1101^(k-1)01` has source `(4n-9)/9` and relative clock `9/4`.
Its full integral version is the family proved in
[[theory/models_computation/pair_trace/L6020_high_clock_unequal_join/_index|L6020]].
The first three letters have clock `9/8`; every possible ternary
denominator defect has cleared by then. Cutting them gives the
positive integer source `(n-1)/2` and word `1^(k-1)01`, with gain
two. This works on the entire original binary cylinder. The extra
condition `9|n` is needed only for the stronger uncut head.

## A failed guard whose every suffix loses

Use the chronological word

```text
11111011001101111101111010110110100111110011110000011100
```

Call it `W`; it has length 56 and 36 odd letters. Against the
original word `1101`, its relative clock is `3^33/2^52<3/2`.
Every nonempty prefix of `W` has clock at least `3/2`, as an exact
check of its 56 prefix counts shows. Whenever its full guard fails,
every integral cut is nonempty and every legal suffix therefore has
relative clock less than one. This excludes trimming this word at
any failed guard, without excluding changed words.

The original source `n_0=1203195` reaches `2030393` in four steps.
The word `W` reaches the same endpoint from `974751`. Its complete
source guard on the original `1101` cylinder is

\[
 n\equiv1203195\pmod{3^{33}}.
\]

The coherent lift

\[
 n=n_0+16\cdot3^{13}=26712363,
 \qquad T^4(n)=45077114
\]

keeps the original four bits and the first thirteen ternary digits,
but its formal `W` source is

\[
 q=\frac{75456340619587087}{3486784401}.
\]

Its defect is twenty digits; it first clears at position 27, at
the integer `562193593`. Its relative priced score is
`1594323/4294967296`, while the first legal suffix has relative
clock `1594323/33554432`. The greatest relative clock of any
integral suffix is only `16/27`, from the empty suffix at the
endpoint. Finite ternary expansion of the original positive
integer does not imply this word's full guard.

## Why the frozen endpoint admits no other gain either

For this particular source, every improving actual head into
`45077114` must start at

\[
 1\leq y<\frac{45077114}{27/16}
       =26712363+\frac{23}{27},
\]

so `y<=26712363`. The following finite-source induction handles
all head lengths, rather than bounding a candidate word length.

Fix a positive target `z>2` and a threshold `a>=1`. Examine each
integer `2<=m<=U`, with `U>=ceil(z/a)-1`, through its first value
below `m`. Assume every examined target hit has clock at most `a`
and every first descent actually finishes. A later target hit
from `m` factors through a smaller integer `d<m`. The prefix to
`d` has clock less than one, since its positive-carry affine
identity is `d=b*m+B<m`, with `B>=0`. A later hit of clock greater
than `a` would yield a still larger clock from `d`, contradicting
induction on `m`. The base `1` only visits `1,2`. Sources beyond
`U` cannot improve by `y<z/a`. A tied hit after a first descent
would likewise yield a strict gain from `d`.

The [executable certificate](evidence/_index.md) finishes all
`26712362` first descents, in `93277452` shortcut steps. The
largest first-descent time is 292, at `20638335`. The sole
pre-descent hit on the target is the original four-step head.
Thus `kappa(45077114)=27/16`, with no smaller tied source.
Prefix transport proves tightness of the preceding original
prefixes as well. This conclusion admits arbitrary counts and
lengths at this one endpoint.

The same source scan treats all thirty integral suffix states of
`W`, from positions 27 through 56. None before the endpoint is
visited from these sources. In particular the clearing point
`562193593` cannot receive an incoming prefix of the required
clock greater than `33554432/1594323`. No alternative early
prefix can repair a retained legal suffix there.

At the next original step, however,

\[
 T^5(n)=22538557<n,\qquad A_5=27/32.
\]

The empty head gains `32/27`. The counterexample rules out
immediate repair at the frozen time four, not a time-adaptive
construction or JOIN. The [endpoint construction](endpoint_transport.md)
retains that distinction.
