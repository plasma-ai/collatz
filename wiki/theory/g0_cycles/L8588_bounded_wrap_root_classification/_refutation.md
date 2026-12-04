---
name: theory/g0_cycles/L8588_bounded_wrap_root_classification/_refutation
desc: "A literal bounded-member counterexample to dyadic common-root classification."
tags: []
sources: []
created: "2026-10-28T04:30:00Z"
updated: 2026-10-28T04:37:06Z
---

# theory/g0_cycles/L8588_bounded_wrap_root_classification/_refutation

***

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/conventions|the original family, actual normalizers and fixed-recipe event conventions]] and [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/conventions|the mixed source law]]. All deductions below have author standing. No external theorem is imported.

The statement is false for a literal mixed source; this does not refute
the three-label UOD claim L8578.

Use retained mixed word 10 of period 15601 and exponent sum 24727.
The triangle (15595,15597,3), bounded pair (4,3), p=-2 and q=1 has actual
combined primitive divisor one. Its full-affine polynomials, after formal
coefficient-content removal, are

    R(Q)=-(27/8)Q+(135/512)Q^2,
    C(Q)=-(81/8)Q+(405/512)Q^2.

Their nonzero common root is 64/5, which is a ternary unit and is not a
signed power of two. The checker rebuilds the complete literal cycle,
checks the actual heights and primitive coefficients, and verifies the
whole affine identity before computing the polynomial gcd.

## A long intervening gap can be invisible

A long intervening gap need not change a bounded member's common root.
A four-label bounded form can cancel the
entire affine dependence of one local cluster while leaving its constant.
Thus the separate FP injectivity used in [[theory/g0_cycles/L8585_mixed_canonical_carriers/_index|the mixed carrier theorem]] is not a theorem for
bounded forms. Here is an exact realized fiber, not a rational relaxation.

On retained mixed word 10 let

    a=14801, b=14803, c=3, d=4,
    (h_a,h_b,h_c,h_d)=(5071,5072,17,17),
    k=5335, w=h_b-h_c=5055=k-280.

The two maps a->b and c->d use exponents (1,1) and (1), respectively.
Use the original primitive triangle

    T0=-(2^w-1)x_a+(2^w-2)x_b+x_c

and the legal bounded member T=T0-2(x_d-x_c). Its combined primitive
divisor is one. Keep the full constants:

    x_b=(9x_a+5)/4,     x_d=(3x_c+1)/2,
    x_c-2(x_d-x_c)=-1,
    T=((5*2^w-14)/4)*(x_a+1).                       (BA)

Its wrap polynomial has the non-dyadic ternary-unit common root

    Q*=(14/5)*2^280.

All 64 permutations of the free blocks 3706,3709,3711 between the pre-drop
cluster and the closing row preserve the ACTUAL four heights, the original
primitive vector, this common root, and the exact full identity. The whole
support arc has length 804. The algebraic cancellation does not inspect
any intervening exponent. This refutes a proposed per-gap injectivity
argument for the bounded family: these fresh blocks supply no entropy to
this root. It does not refute the mixed wrap-content bound for three-label triangles, nor does one
finite fiber alone refute every possible unconditional long-arc tail.

[[theory/g0_cycles/L8589_bounded_cluster_norm_projection/_index|The local norm projection pays this alias class]] without asserting a classification of every bounded root.
