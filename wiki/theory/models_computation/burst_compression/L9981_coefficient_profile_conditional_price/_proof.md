---
name: theory/models_computation/burst_compression/L9981_coefficient_profile_conditional_price/_proof
title: "A literal coefficient-profile body has a paid conditional price \u2014 argument"
desc: "Exact author argument, with its mathematical scope and controls."
tags: []
sources: []
created: 2026-10-29T05:10:00Z
updated: 2026-10-29T05:10:00Z
---

# A literal coefficient-profile body has a paid conditional price — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/conventions|the fixed-word conventions]].

The profile repair suggests a concrete body that applies to **every**
binary word, without periodicity. Return to M=8n,d=2n and L=n^2. For an
integer Delta>=0, impose the literal coefficient restrictions

    ell_k=ceil(n^2-k^2/4),
    u_k=floor(n^2+nk-3k^2/4)+Delta,
    R_k in Y^ell_k Z[Y], deg R_k<=u_k, 0<=k<=2n,
    TR=0 with every original zero-one coefficient equation retained.

This is a saturated integer kernel in its allowed coefficient positions.
There is no boundary projection or rational lift in its definition.
Any additional selected-module equations would have to be appended;
none of the following full-body tests claims those selected constraints.

Let H be the largest coordinate coefficient-l1 norm of an actual row in
this body and D its actual degree. If every coordinate evaluates to zero, the pair is zero and all the stated bounds hold trivially. Otherwise apply L9979. The profiles alone prove integrality
of its original pair at exponent E-2D+2Delta, because

    k^2-k+2deg R_k <=d^2-d+2Delta.

The continuous upper maximum is d^2-d+1/2+2Delta; the left side is an
integer, giving the stated inequality. The lower profile gives
ord R_k+Mk>=L, hence the complete height is at most

    5 H 3^(E+2Delta) q^L.

The same quadratic minimization gives precision at least

    V+3n(n-1)/2.

Thus every such row has a proved original-pair surplus bound

    (118.5-66log2 3)n^2+(73.5-46log2 3)n
        +7-log2 5-2Delta log2 3-log2 H.              (WB)

The leading coefficient before the last two costs is
13.89247495... . For Delta<=delta n^2, log2 H=o(n^2), the bound is
cofinally paid whenever

    delta < (118.5-66log2 3)/(2log2 3).

This is a conditional price theorem, not an existence or transversality
theorem. In particular it does not bypass the paid point-rank-three
zero-pair counterexample of L9976. A full point span, or directly two
independent original pairs, still has to be supplied in this body.
At multiplier five the leading coefficient before these costs is
118.5-66log2 5<0, preserving the complete native-five price control.
