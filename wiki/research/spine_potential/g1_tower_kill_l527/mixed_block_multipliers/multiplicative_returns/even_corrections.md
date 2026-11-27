---
name: research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/multiplicative_returns/even_corrections
desc: Even-state and toll graphs preserve depth and support complete paired corrections; a short signed circuit is classified, leaving the longer-relation cumulative price open.
tags: []
sources: []
created: 2026-10-28T22:58:58Z
updated: 2026-10-29T01:36:20Z
---

# research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/multiplicative_returns/even_corrections

The open link is the same-source cofinal upper bound in the
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/multiplicative_returns/_index|complete shifted-graph sketch]].
Fix the original positive integer throughout. Put v=(a-2)x+c>0,
Z_N=sum_(t<N)s^t chi(v_t), w=s chi(a/2), and A=1-w.

## Projection retains the arithmetic question

[[theory/g1_tower/L3758_even_graph_projection/_index|L3758 proves prime projection and the even-row consumer]].
Setting chi(2)=0 leaves G_N, the full even-input graph, and decreases
logarithmic graph mass. Bounded cofinal mass of either graph is equivalent
to boundedness of the original orbit. This is a consumer, not the desired
upper estimate or a matching-cut comparison M(Z_N)<=M(G_N)+C(n).

Consecutive even times i<j recover d=j-i-1=v2(v_i+c)-1 and satisfy
2^(d+1)v_j=a^d(v_i+c). The even time support determines subsequent parity,
depths and present-dominated times. Thus removing the displayed prime-2
coordinate does not remove H1 information or exclude an H1-dependent
correction. For source 27, even times 2 and 8 have labels 63 and 243 and
recover the depth-five head at time 3.

Finite rank deficits also do not supply the H1 rate required by
[[theory/g1_tower/L3757_head_rank_and_depth_scope/_index|L3757's sublogarithmic rank consumer]].
Exact even-label censuses on sources 27, 2^20-1, 2^30-1, 837799 give
(row count, absolute rank, timed rank) respectively
(29,18,19), (56,47,48), (125,108,109), (134,116,117), before the first repeat.
For example 567^5=63^5*243^2 at times 29,2,8 is not time-balanced.

## A specified growing paired correction

Keep the toll graph H_N=sum_(t<N,x_t even)s^t chi(v_t+c). The exact identity is

    R_N=A Z_N=chi(v_0)-s^N chi(v_N)+s chi(1/2)H_N-wG_N.

Both endpoints remain charged. If i<j are consecutive even times, then

    s^i chi(v_i+c)=chi(a)w^{-(j-i)}s^j chi(v_j).

The last such substitution can require a future exit; the displayed complete
identity itself needs only v_N. L3758 bounds the full original energy of
h=A k by 12||k||^2+4||kG_N||^2+4||kH_N||^2. A bounded common correction
would suffice; this comparison may overpay cross terms and is not a supplier.

For an explicit trial let P_G and P_H be the strictly positive time-frequency
parts of |G_N|^2 and |H_N|^2. Use these two directions and then enlarge them
by P_G^2,P_G P_H,P_H^2. Each has zero initial time row. Remove dependent
directions and write k=1-sum_i alpha_i D_i, h=A k. In the original full norm,

    beta_i=<A,A D_i>+<R_N,R_N D_i>,
    Gamma_ij=<A D_i,A D_j>+<R_N D_i,R_N D_j>,
    alpha=Gamma^(-1)beta,
    E=||A||^2+||R_N||^2-beta^T Gamma^(-1)beta.

The coefficient expansions in
[[theory/g1_tower/L3758_even_graph_projection/evidence/_index|the exact paired evidence]]
check h Z_N=k R_N, the identically one time-zero row, and every coefficient
of both full products. Supports grow with the prefix. On source 41 the
degree-two complete energy at cut 8 is 204/35, and it increases after paying
the full following return at cut 10. Optimizing a ray solely on G at cut 10
costs 55/16 on G but 2609/256 on the original Z. No free lift is justified.
Finite improvements have not given a cofinal bound.

## A real signed credit and its exact limitation

[[theory/g1_tower/L3759_quadratic_pd_circuits/_index|L3759 gives an actual globally pd quadratic relation]].
Source 97 has eta_4=w eta_2^2 at time 9, depth four. Exact moment counts at
lambda=1/1000 give a strictly negative signed credit, while its complete
block increment is at least 4589/1000000. Thus a signed saving need not
pay the addition that produced it.

For a source with depths r,s,D followed by any number q of zero-depth
blocks, require the same form eta_*=w^k eta_2^2 with time-forced k.
The complete positive integer classification is n=97 and n=146; both
final heads have depth four. This excludes that literal circuit family
as a growing-depth supplier, including the repair by additional consecutive
even steps. It does not classify other dependence patterns.

The broader first test is source 871. Its globally pd heads at times 76
and 84 have depths six and four and true joint fibre order one, yet both
second- and third-power mixed defects vanish. A sparse rational certificate
with denominator 367 is only an upper multiple of the true order. Neither
fibre order nor depth determines the first useful interaction degree.
These exact facts are replayed with L3759.

The [[theory/g1_tower/L11118_quartic_complete_prices/_index|complete quartic price comparison]]
constructs that longer circuit, proves negative signed credit at scale
10^-10, and pays the entire return through cut 84. Even unrestricted degree
in its circuit lattice, enlarged by pure time, leaves a positive optimized
price increment under both initial-row-one and logarithmic normalization.
The [[theory/g1_tower/L11120_correction_rank_cost/_index|full covariance and nonlinear repair]]
uses additional actual source frequencies and beats that entire lattice at
cut 84. Its complete prices still rise across both returns 76->84->91.

The optional L3759 `evidence/produce.py` keeps the literal-density sampled
prices separate. On source 97 its two 2^17-point scrambles estimate the
time-9 signed mean near -0.043 and the complete increment near 0.160;
jointly retuned sampled energies rise from about 8.53 at cut 14 to about
17.52 at cut 35. The source-871 2^15-point test pays returns through cut 90
and finds positive sampled complete increments. These are exploratory
approximations with no certified quadrature error. The small sampled
unit-scale signed means on source 871 have no certified sign; the exact
small-scale result above makes no unit-scale assertion. Sample centering and
optimizer stationarity certify no Haar normalization or H1 inequality.

## Exact remaining link

Prove, for one hypothetical divergent H1 integer source, a fixed-scale
cumulative bound on the complete delta_j+kappa_j terms, or construct a growing
normalized polynomial paying the equivalent full old-metric price.
[[theory/g1_tower/L3755_joint_prices_and_signed_relations/_index|L3755 limits joint retuning's improvement to the initial Jensen deficit]];
it cannot supply unlimited credit against an unbounded mass increase.

The [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/circuit_prices/_index|complete growing-covariance sketch]]
retains the longer relation, its all-degree class obstruction and a tested
higher mixed repair outside that class. Its missing input is a quantitative
all-level ternary estimate for cumulative forcing minus actual signed credit.
Larger dictionaries or more finite fits alone do not establish that input.
The [[theory/g1_tower/L11119_short_ratio_chains/_index|short integer chain theorem]]
also leaves disconnected repetitions and growing lags open. These scoped
obstructions do not exclude the source-conditioned construction.
