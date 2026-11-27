---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/positive_filters
desc: "Positive integer filters give an exact original-source price; quadratic delay and sparse-measure barriers leave a scale-selecting coverage problem open."
tags: []
sources: []
created: 2026-10-29T10:15:00Z
updated: 2026-10-29T14:21:53Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/positive_filters

***

This is a necessary-case route toward E_9, not a proof of the complete
boundedness target. All new results are author-recorded.

## Certificate and construction

[[theory/models_computation/L11858_paid_native_filter_certificate/_index|L11858]] proves the finite signed-filter certificate, including its unique
possible affine root. [[theory/models_computation/L11860_short_nonannihilating_native_filters/_index|L11860]] constructs short filters on every binary prefix,
removing the factor 8x-9 without raising coefficient height. Their paid
bounds tend to infinity, but the entrance difference may vanish: the
source 56 with word 0110 and filter (x-1)^2 has constant state 1 and
forcing -1. Discarding that sign would create an invalid native descent.

[[theory/models_computation/L11859_positive_native_filter_price/_index|L11859]] removes this branch by nonnegative integer coefficients. Write
r=9/8. If c is nonzero and its outputs are constant for m+1 starts, then

    g >= 8^(m+1)/c(r)-1.

Every starting shift is included in c, so the endpoint is the original
positive integer g. Integrality and positivity of the filtered state plus
its constant forcing pay all m+1 divisions. A real normalized cone vector
must be cleared to integer coefficients; its denominator is part of the cost.

## Exact limits and a surviving repair

[[theory/models_computation/L11861_quadratic_positive_filter_delay/_index|L11861]] gives no-00 words with C_m(e)=r^D, where m=2a+1 and
D=(a^2+a-2)/2. Here C_m is the minimum positive integer filter evaluation.
This rules out a universal exponential-in-m cost at every length. The same
family has affordable filters at ell=a+1, with floor
8^ell/(r^a-1)-1 tending to infinity. The repair selects lengths instead
of demanding a cheap filter at each one.

[[theory/models_computation/L11862_changing_filter_strict_extension/_index|L11862]] proves that changing two-term filters can cover a formal class missed
almost surely by every fixed-filter test. [[theory/models_computation/L11863_sparse_positive_filter_measure_barrier/_index|L11863]] nevertheless proves that
bounded tap count leaves a full-measure class under fair or no-000 Parry
laws, even with arbitrary coefficient heights and support positions.
Increasing support and source-dependent scale selection both remain allowed.
Neither probability law is a theorem about the countable set of integer tapes.

The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/newton_filters/_index|mixed finite-difference repair]]
allows signed coefficients whose derivative decomposition has nonnegative
integer weights. Its exact source threshold prevents the zero-state
exception. It repairs the quadratic family at a fixed endpoint and gives
a strict hierarchy over all bounded-order mixed-filter prices inside
explicit hard words. This finite extension does not settle either the
positive-filter supplier below or its mixed-order analogue.

## Exact remaining supplier

For an infinite hypothetical positive native tape e, define

    C_m(e)=min{c(r): 0!=c in Z_{>=0}[x],
               sum_j c_j e_(i+j) is constant for 0<=i<=m}.

This minimum exists. For each m, a repeated raw length-m factor at u<v
makes c=x^u+...+x^(v-1) a feasible polynomial. There are only finitely
many nonnegative integer polynomials with c(r) below any fixed bound.

**Open:** on every such tape, prove that 8^(m+1)/C_m(e) is unbounded
along some sequence of lengths. The held price would contradict the fixed
finite g+1. This source-specific supplier is equivalent to E_9: one
direction is the price, the other is vacuity if there is no infinite source.
Consequently it is implied by Collatz boundedness, but no strict-weakness
or keystone claim is supplied. Uniform exponential floors and logarithmic
stopping clocks are stronger possible inputs, not premises.

The first tests include forty exact primitive rays on four 160-digit
fixtures, sixteen short signed rays, seven members of the exact delay
family and its alternative lengths, and six complementary block pairs on
one unchanged positive cylinder. The delay family's final source has
8094 bits; these are different finite realizers, not one infinite integer.
All retained guards and endpoint prices are checked in the evidence owner.
Larger LP samples alone would not supply the missing arithmetic theorem.

## Controls and the complete consumer

The positive price uses A_0+s>0. Native negative fixed states can give
A_0+s=0; the filter of the source 56 has forcing -1. These signs cannot
be removed. The complete retained 3x-1 and 5x+1 cycles are checked and
are not positive growing paths of this grammar. In the unrestricted
p=3,q=2 comparison the complementary construction has paid base
4/(3/2)^6<1; here its base is 64/(9/8)^6>1.

Even E_9 would leave the endpoint-preserving arbitrary-path coverage and
matching FAST inputs in the [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/_index|complete boundedness consumer]] open.
The nonlinear carry-boundary supplier also remains open in
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/carry_limits|the carry limits]].
