---
name: theory/models_computation/moving_height_blocks/L12159_killed_reference_unit_domination/_refutation
desc: |
  Exact argument and scoped mathematical limitations.
tags: []
sources: []
created: 2026-10-29T05:45:00Z
updated: 2026-10-29T05:45:00Z
---

# theory/models_computation/moving_height_blocks/L12159_killed_reference_unit_domination/_refutation

***

Let B be the accelerated odd 3x+1 block, ending when its accumulated
valuation first exceeds the starting integer's binary height, or at 1.
The state 1 is absorbing. Put W_0=2^(h-1), rho=29/30 and
c_h=(7/3)*rho^h.

For 1<=k<=h put P=3^k and N_k=binom(h-1,k-1). For each integer
z in [P,2P), take its raw tail

    e=z mod2; m=3z+1 if e=1, otherwise m=z;
    v=v2(m); y_1=m/2^v; x_ref=2^h*z/P.

Then y_(i+1)=B(y_i). Let T_j=k+e plus the odd edges in the subsequent
j-1 blocks, and A_j=h+v plus their valuations. Absorption at 1 freezes
both the endpoint and subsequent counts. Put g_j=sqrt(3^T_j/2^A_j).

The **loose reference** retains only y_1>=x_ref:

    R_loose_j = sum_k (N_k/P) sum_(P<=z<2P) 1[y_1>=x_ref] g_j.

R_loose_2 is the reference bounded in L11478; that contextual identification is not a premise of the counterexample. The **killed reference**
retains the same original threshold at every boundary:

    R_kill_j = sum_k (N_k/P) sum_z 1[min_(1<=i<=j)y_i>=x_ref] g_j.

Neither average is asserted to be a native conditional law. In particular,
its rational x_ref is not silently substituted for a new ordinary source.

## Native proxy and exact counterexamples

For an actual odd source x=2^h+s, its first h shortcut steps give
z=3^k+r and

    x_ref=2^h*z/3^k=x+C/3^k>x.

Define Q_proxy_j by summing g_j over the actual first-word multiset,
retaining all y_i>=x_ref. It is a subset of actual E_j, with the same
original and exact actual continuation. No source is reset.

The candidate Q_proxy_j<=R_kill_j fails exactly:

| h | j | Native proxy survivors | lower bound for Q_proxy_j/R_kill_j |
|---|---|---:|---:|
| 4 | 5 | 2 | >3.9298019312 |
| 12 | 2 | 117 | >1.1822902962 |

Both are certified with integer square-root enclosures at scale 2^48.
The reference denominator is handled by the common factor 3^h; there is
no floating sign decision. The shared evidence recomputes the complete native source lists and integer bounds in its ignored output. The latter failure answers the proposed
large-population first test: even with at least 100 survivors, a unit
reference majorant is not valid at every tested height and depth.

These examples are below 71. They refute the unrestricted candidate tested,
not the h>=71 comparison, any comparison with an explicit positive margin,
or the original HIGH/OH inequalities. R_kill_2 is *smaller* than L11478's
R_loose_2; no claim about the latter's proved bound is contradicted.

**Verification record.** Complete author argument with exact finite replay, without independent review. All unproved population comparisons remain explicitly open.
