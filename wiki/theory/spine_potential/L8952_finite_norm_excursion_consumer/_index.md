---
name: theory/spine_potential/L8952_finite_norm_excursion_consumer
desc: "Finite fixed-weight Green norms and bounded sampled maxima give explicit orbit-height bounds, with every incomplete sampling block retained."
tags: []
sources: []
id: L8952
statement: |
  For positive shortcut Collatz let lambda_t(m)=3^o_t(m)/2^t, w(m)>0, q>0 and integer t0(m)>=0. If G=sum_m w(m)sum_(t>=t0(m))lambda_t(m)^q is finite, put B(m)=max((G/w(m))^(1/q),(3/2)^t0(m)). Then the number of states in every finite distinct prefix and the full orbit maximum from m are at most 6^(1/5)[mB(m)]^(6/5). Write EXC(gamma) for a uniform bound T^t(m)+1<=C(m+1)^gamma. Finiteness of L7773's late norm and SQPACK, sum_y K(y)^2<infinity with K from L8945, each imply EXC(36/5). For any fixed N>=1, boundedness of H_N from L8942 implies EXC(8(log_2 3)^N). Each conclusion implies L529 directly by repetition; no finiteness hypothesis is proved here.
status: proved
tier: 0
depends_on: [L8933, L8942, L8945, L13350]
created: 2026-10-28T00:00:00Z
updated: 2026-10-31T20:24:32Z
---

# theory/spine_potential/L8952_finite_norm_excursion_consumer

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8952_finite_norm_excursion_consumer/_proof|_proof]]: Finite fixed-weight Green norms and bounded sampled maxima give explicit orbit-height bounds, with every incomplete sampling block retained. Complete argument and scope.

***

[[theory/spine_potential/L13350_distinct_prefix_carry_bound/_index|The distinct-prefix carry bound]]
turns an all-time coefficient bound into a height bound.
[[theory/spine_potential/L8945_dominant_stream_partition/_index|Original-source domination by K]]
supplies the SQPACK specialization. The
[[theory/spine_potential/L8933_exact_size_renewal_kernel/_index|size-renewal clock]]
and [[theory/spine_potential/L8942_maximum_envelope_source_consumer/_index|sampled envelope definition]]
specify the last implication. That implication uses only H_N's defining
domination, not L8942's qualified L6001 consumer.

Arbitrary positive weights need not give a polynomial in m. Their actual
bound is the displayed function of w and t0.

## Roadmap

The conditional consumers are proved. No ordinary or sampled global
norm has been established.

The [complete argument](_proof.md) gives the stated scope.

## Verification

Author-recorded only. The analytic argument carries its universal
quantifiers; the
[[research/spine_potential/late_source_green/half_descent/evidence/_index|exact finite checks]]
reconstruct the specified witnesses and boundaries. They do not establish
any open global Green norm. No independent review or Lean warrant is asserted.
