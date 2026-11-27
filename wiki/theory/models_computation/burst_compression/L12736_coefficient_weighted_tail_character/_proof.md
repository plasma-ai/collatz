---
name: theory/models_computation/burst_compression/L12736_coefficient_weighted_tail_character/_proof
title: "A coefficient-divisibility character certifies an exact first tail \u2014 argument"
desc: "Exact argument, qualifications and finite evidence for the stated proposition."
tags: []
sources: []
created: 2026-10-30T01:34:00Z
updated: 2026-10-30T01:34:00Z
---

# A coefficient-divisibility character certifies an exact first tail — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/conventions|the complete profile conventions]].

Write the first omitted local coefficient as

    T=sum_(k,e) c_(k,e) q^(e+Phi(n+1-k)).

The prescribed divisibilities make each summand's two-adic valuation
at least B. After division by 2^B, only terms with m_(k,e)<=B can
contribute modulo two; their odd denominators are units congruent to one.
Their sum is exactly the displayed character modulo two. If it is odd,
v2(T)=B with no cancellation. In the complete original tail the common
prefix factor has valuation K+(24n+7)(n+1). Every later index raises
each summand's bound by at least 21n+10. Therefore the first term is
uniquely lowest and the entire tail is nonzero. L12727 supplies the
nonzero-integer consumer when the same actual rational source is given.

To impose a single coefficient congruence modulo d on a complete
integer lattice basis, put its coefficient column in unimodular HNF.
If its value ideal is g Z, multiply the single nonzero value direction
by d/gcd(d,g), keeping all kernel directions. This constructs the
whole preimage of d Z. Repeating over the allowed coefficients retains
every congruence and yields the complete finite-index lattice. The
odd-character coset is then obtained by another value-column HNF.
This congruence lattice is generally not primitive in the ambient
coefficient lattice; no primitivity is assumed.

The exact retained first positive levels are offsets four for mask752
at n=4,t=0, three for the left edge at n=8,t=0, one for the irregular
n=10,t=1, and zero at t=2 on that same irregular word. The complete
constructors also retain the preceding failed levels. Scalar and
higher-tail sections are not replaced by a prescribed full jet.
