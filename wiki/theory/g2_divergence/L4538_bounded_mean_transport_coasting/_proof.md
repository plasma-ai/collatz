---
name: theory/g2_divergence/L4538_bounded_mean_transport_coasting/_proof
title: "Bounded-mean finite affine transport forces merger or coasting \u2014 argument"
desc: "A pointwise finite rational palette with a linear cumulative clock on a word-complete divergent orbit forces merger or zero lower exponential growth."
tags: []
sources: []
created: 2026-10-27T18:15:00Z
updated: 2026-10-27T18:15:00Z
---

# Bounded-mean finite affine transport forces merger or coasting — argument

***

The statement is [[theory/g2_divergence/L4538_bounded_mean_transport_coasting/_index|L4538]].

For positive 2-adic-unit A and 2-adic-integral B, the normalized
rule used below is

    delta=(e+B) mod 2, A'=3^(delta-e)A,
    B'=(3^delta B+delta-e A')/2.                  (N)

### Exact finite palettes already bound the clock

Suppose an edge has an affine identity

    T_w(aX+b)=a' T_e(X)+b',

where w has length k and q odd letters. Comparison of the slopes gives

    3^q a/2^k = a' 3^e/2,
    k = 1+v2(a)-v2(a').                         (4.1)

Consequently a finite nonzero slope palette bounds k by
1+max v2(a)-min v2(a), without assuming an advance bound or a mean
bound. This applies to identities on any nonempty cylinder, since
equality of affine functions on such a cylinder identifies slopes.
Unbounded clocks cannot repair this exact finite-palette model.

Pointwise equality at one input integer is different. With the same
palette map Phi(x)=x-1 at two anchors there are actual positive edges

    x=4 ->2,  y=3 ->1 after 5 output steps;
    x=6 ->3,  y=5 ->2 after 3 output steps;
    x=10->5,  y=9 ->4 after 11 output steps.

Equation (4.1) would force k=1. These are pointwise edges, not affine
identities. They are finite converging examples, not W counterexamples.

### Proposition C: a nonmerge with bounded mean must coast

**Statement (author-recorded).** Let x_t=T^t(n) be a
divergent ordinary positive orbit with word-complete parity tape.
Let y_s=T^s(m), and suppose at every t

    y_(s_t)=a_t x_t+b_t

with (a_t,b_t) in a finite rational palette with a_t>0. Suppose s_t
is nondecreasing and s_t<=M(t+1) for one finite M. Then either x and y
merge, or

    liminf_(t->infinity) log(x_t)/t = 0.          (4.2)

In particular a positive lower exponential growth rate makes L4520's
merger conclusion hold under this bounded-mean clock hypothesis.

**Proof.** Call an actual edge good if its input/output branch affine
functions agree identically, and bad otherwise. Choose H bounding the
numerators and denominators of the palette's slopes and B bounding
its offsets. The elementary exactness estimate in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/transport_scope|the scope analysis]] gives

    x_t <= C 3^max(1,k_t) on a bad edge,          (4.3)
    C=(H+2B+1)H^2,   k_t=s_(t+1)-s_t.

Indeed a nonzero slope discrepancy has absolute value at least
1/(H^2 2^max(1,k_t)); the remaining affine constant has absolute
value at most (H+2B+1)(3/2)^max(1,k_t).
All good k_t are bounded by (4.1). For all sufficiently late bad
edges, divergence excludes k_t=0, so

    k_t >= [log x_t-log C]/log 3.                (4.4)

Use a fixed lookahead L, chosen as in L4520, large enough to normalize
every palette state after its stored length-L input prefix. The
resulting normalized maps form a finite set of positive 2-adic-unit
slopes. On good edges they obey the synchronous rule (N) below.
Hitting the identity map gives a literal shared endpoint.

Assume no merger. The partial graph of normalized maps has no complete
closed nonidentity part, by the finite complete-machine argument in
L4520. Its deterministic successor rule therefore has a word U,
of some finite length ell, unreadable from every nonidentity state.
Every occurrence of U in the shifted input tape contains a bad edge.

Fix r. Word-completeness gives arbitrarily late occurrences of U^r,
starting at shifted time T+L. Each of its r disjoint U blocks has a
bad edge in [T,T+r ell). Since T(x)>=x/2 on positive integers,
x_t>=2^(-r ell)x_T throughout this interval. Summing (4.4) over
these r bad edges and using the prefix clock budget gives

    r[log x_T-r ell log 2-log C]/log 3
       <= s_(T+r ell)-s_T <= M(T+r ell+1).

Along those arbitrarily late occurrences,

    liminf log(x_T)/T <= M log 3/r.

This holds for every r, and log x_T>=0. Equation (4.2) follows.
The normalizations use only the finite palette and the good-edge
bound, not a bound on the bad output words. This completes the proof.

**Scope and failed extension.** The theorem does not settle arbitrary
bounded-mean clocks. The missing input is a positive lower exponential
growth rate, or a substitute controlling the input size at long
repetitions of U. No such input follows here from H2.
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683]] states
reciprocal summability, not exponential growth; even the numerical
sequence (t+1)^2 separates those two conclusions. That sequence is
not an orbit counterexample. The exact unproved link remains specific
to the ordinary counterexample orbit.

Bounded mean alone only makes long bad edges sparse. Sparse positions
can contain every distinguishing word, as [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/supplier_boundaries/coefficient_repairs|the spaced formal H2 tape]]
shows. Its example does not satisfy all arithmetic bridge equations
and is not a counterexample to Proposition C or its unresolved extension.

For an odd multiplier Q>1 and additive sign c=+-1, the slope valuation
identity is the same and (4.3) uses Q in place of 3, with a changed
constant. The conditional merger statement transports to the two
controls; it excludes none of their orbits.
