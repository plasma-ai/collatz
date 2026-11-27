---
name: theory/g0_cycles/L2983_fractional_position_depth_mass/_proof
desc: "Fractional-position bins give an exact positive closed-source height enclosure with every depth denominator retained."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2983_fractional_position_depth_mass/_proof

***

For the odd word put B_t=sum_(j<t)e_j and write

    At=K floor(At/K)+r_t,
    n_t=floor(At/K)-B_t,
    T=2^A/3^K>1.

The complete affine closure gives

    m = (3^K/(3D)) sum_t 2^(-n_t-r_t/K) T^(t/K).

This identity is used to bound a positive sum, not to test D|S or use its
exact value as the height. Partition r_t/K into J equal half-open bins and
put

    M_j = sum_(floor(J*r_t/K)=j) 2^(-n_t).

Since 1<=T^(t/K)<T,

    (3^K/(3D)) sum_j 2^(-(j+1)/J) M_j
       < m
       < (2^A/(3D)) sum_j 2^(-j/J) M_j.             (B)

For J=1 this is the usual depth-mass interval. The identity and the bin inequalities
also make sense when some n_t are negative; the extra HM<=H0 comparison
requires n_t>=0. The retained examples check nonnegative depths explicitly.

The computations use J a power of two and outward dyadic rational bounds
with denominator 2^40 for every 2^(-j/J). Repeated exact integer square
roots certify the endpoints. Every dyadic mass denominator is retained.
No coefficient or algebraic rounding is free. Under positive literal
clearing, the entire interval is multiplied by q.

The inequalities are strict. The lower endpoint is strictly below each
term's fractional-position weight. For the upper endpoint, if K>1 then a
term with t>0 has T^(t/K)<T; if K=1 the unique term also has 1<T.
No sign assumption on the depths is needed for the displayed enclosure.
The extra comparison to a totals-only height needs nonnegative depths.

The finite examples and exact dyadic evaluation are retained in
[[research/g0_cycles/cyclic_lag_minors/contextual_heights/arithmetic_guards|the paid affine-context tests]].
This result is author-recorded and does not supply a uniform strict form.
