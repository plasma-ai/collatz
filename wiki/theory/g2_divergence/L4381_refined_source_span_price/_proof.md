---
name: theory/g2_divergence/L4381_refined_source_span_price/_proof
title: "Argument: The span price of a bounded refined source"
desc: "Under finite deposits, a fixed-support bounded nonzero refined source must pay in span, refinement spread or outside-prime coefficient content; bounded common-refinement coefficients force h/span to zero."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:30:00Z
---

# Argument: The span price of a bounded refined source

***

Use the canonical normalization of
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358]],
with w_t=3^O(t)(1+c_t)/2^t and ell_t=floor(log_3 w_t).
Then

```text
1/(1+c_t) <= 3^k_t/2^t < 3/(1+c_t),
k_t=ceil(rho t-Q_t),  rho=log_3 2,  Q_t=log_3(1+c_t).
```

Finite deposits make every late increment Q_(t+m)-Q_t uniformly
smaller than one, for every m>=0. Consequently 1/9<3^Omega/2^m<3
at all sufficiently late starts. This proves the lower bound for w_i.
The source expression itself is the full aligned coefficient from
[[theory/g2_divergence/L4350_arbitrary_profile_integral_alignment/_index|L4350's integral alignment]],
after division by the actual available residue powers; no common
fractional period replaces the individual integer period rows.

Scale the source tuple (gamma_i w_i) by a common rational factor to obtain

```text
Y_i=gamma_i 3^(k_(t_i)-k_b+h_i-h_min) 2^(n-t_i).
```

Every exponent is nonnegative, since k is nondecreasing. Monotonicity
of c_t and the canonical level bounds give
3^(k_t-k_b)/2^(t-b)<3. Thus |Y_i|<=3 Gamma 3^Delta_h 2^B.
Removing the full gcd can only decrease the height, proving the claimed
upper bound. Absolute onset, common refinement and final common shift
cancel in this source projective height. They do not cancel from the
full two-coefficient height or from a tuple with an extra coordinate 1.

Apply
[[theory/g2_divergence/L4380_charged_rational_small_sum/_index|L4380's charged small-sum bound]]
with all linear coefficients one. Here R>=3^h_min/(9C) and C_3<=G.
For every epsilon>0 this yields

```text
h_min log_2 3-log_2 G
 <= epsilon(B+Delta_h log_2 3+log_2 Gamma+log_2 3)
    +O_(epsilon,q,C,M)(1).
```

The denominator in the statement must tend to infinity: a bounded
subsequence would bound B,Delta_h,Gamma,G and contradict h_min tending
to infinity. Divide the inequality and then let epsilon tend to zero.
For common h and bounded Gamma, G is bounded and Delta_h=0, yielding
h/B tending to zero.

The nonzero source hypothesis is essential. A pair at source ratio 3/2
with coefficients (3,-2) has zero source at every refinement and span one.
Variable large coefficients also allow linear span by Bezout; their
outside-prime charges are retained in the exact evidence. Dividing by a
free target J can be overcharged by adding log_2|J| to the left-hand
cost; the exact invariant is the projective charge of the normalized tuple.
The same argument works at multiplier five with the corresponding constants.

For a unit complete image with source terms v_i, the distinct application
to (1,v_i), with coefficients (1,-z_0,...,-z_0), gives
|1-z_0 sum v_i| C_3 >= K R H^(-epsilon), provided that error is nonzero.
A free target can make that error zero while primitive precision stays
bounded; neither condition may be transferred without checking it.
