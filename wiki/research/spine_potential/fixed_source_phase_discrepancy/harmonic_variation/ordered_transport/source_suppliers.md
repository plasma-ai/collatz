---
name: research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/source_suppliers
desc: "Positive source sums, cocycles and pole interpolation supply qualified sufficient estimates, without an unproved converse to marked variation."
tags: []
sources: []
created: 2026-10-28T12:30:00Z
updated: 2026-10-28T15:43:20Z
---

# research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/source_suppliers

***

Write x_n=T^n(m), lambda_n=3^{o_n}/2^n and theta_n=x_n/lambda_n.
Positive affine composition gives theta_n>=m. For s=1/4 put
h_n=lambda_n^s/theta_n=lambda_n^{5/4}/x_n. Its cocycle is h_n=G_n/m,
with even multiplier 2^(-1/4) and odd multiplier
(3/2)^(1/4)*3x/(3x+1). This retains the same ordinary source at every time.

L7778 proves w_n=S_n-r_n, where S_n is the positive canonical-source
sum and 0<=r_n tends to zero with its explicit bound. Thus bounded w
and bounded S are equivalent. A finite liminf of S also suffices for
the L6000-qualified divergent-source contradiction: one divergent
source would have h_n tending to infinity at every sufficiently large n.

If S is bounded, then h_n(m)<=C for every m=2 mod3 and every n:
after m enters the canonical interval it is a summand; before entry
h_n<=((3/2)^(n/4))/m<1. Hence x_n<=C^4 theta_n^5 after enlarging C.
Every hypothetical divergent positive orbit has an odd step and enters
this residue class at its actual output. This is a sufficient bound,
not a proof that the bound holds. [[theory/models_computation/pair_trace/L10427_integer_energy_consumer/_index|the elementary integer consumer]] gives the record excursion
estimate max x<=max(m,exp(5)C^9 m^(45/4)) without L6000.
The literal old/fresh telescope and [[theory/models_computation/pair_trace/L10428_block_source_bound_equivalence/_index|the block/source equivalence]] leave boundedness open.

Existence of some strictly positive source weights nu(m) for which
sup_n sum_m nu(m)h_n(m) is finite bounds each fixed h_n(m). Thus
[[theory/models_computation/pair_trace/L10427_integer_energy_consumer/_index|the elementary integer consumer]] excludes divergence without L6000. Conversely, if no positive orbit diverges then
every orbit is bounded: an unbounded orbit returning infinitely often
to a bounded integer set would repeat and become periodic.
Thus H(m)=sup_n h_n(m)<infinity, and nu(m)=1/(m^2 H(m)) works.
This existential choice gives no estimate for any prescribed weights.

Let K be the weighted state operator of
[[theory/models_computation/pair_trace/L7778_realizer_harmonic_transport/_index|L7778]],
so (Kg)(r,q)=(2^(-1/4)/2)g(E(r,q))
+(3(3/2)^(1/4)/2)g(O(r,q)). Here K is an operator, distinct from
the scalar derivative kernel used to define N.
Each word has operator weight lambda_n^(5/4).
For 1<=a<5/4, this gives the pole interpolation identity

    (K^n r^(-a))(2,3)=sum_m lambda_n(m)^(5/4-a) theta_n(m)^(-a).

A bound gives the same qualified no-divergence implication and a
theta-relative excursion estimate. At a=5/4 the elementary bound
theta>=m pays the source sum. The strict interior needs an additional
estimate. Equivalence to the target does not obstruct proving a sufficient
estimate.

Bounded S has no established converse implication to L7799. The
positive marked variation discards negative increments, and L7799
uses its own binomial-tail parameter and exponential factor.
The proved equivalences are the complete marked norm with L7799
(L10421), and the fully coalesced source current with S (L10422).
They must not be conflated. A raw odd-share drift bound obtained by
replacing each state-dependent odd multiplier by (3/2)^(1/4) is only
sufficient; no necessity follows.
