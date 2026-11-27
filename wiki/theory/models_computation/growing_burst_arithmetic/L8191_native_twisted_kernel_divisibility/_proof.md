---
name: theory/models_computation/growing_burst_arithmetic/L8191_native_twisted_kernel_divisibility/_proof
title: "Proof of L8191"
desc: "Exact finite proof of twisted-kernel divisibility, the signed consumer and the full original price."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T07:07:29Z
---

# Proof of L8191

***

## Native recurrence and normalized coordinates

Write n_i+1=2^{k_i}v_i with v_i odd. The complete burst gives
n_(i+1)=(3^{k_i}v_i-1)/2^{e_i}. Therefore

    q_i z_(i+1)=p_i z_i+b_i.

It follows by induction that

    D_i=sum_(j<i) (b_j/q_j)/Pi_(j+1),
    z_i=Pi_i(z_0+D_i).

In particular Pi_i and Pi_i D_i have denominators that are powers of
two. The source z_0 is unchanged throughout.

## The full integer kernel

Set L_(i,h)=Pi_i/Pi_(i+h) and F_(h,i)=L_(i,h)b_(i+h)/p_(i+h).
Only odd powers of three occur in the denominators of F. Clear them
row by row; this preserves its full integer kernel.
For c in that kernel define

    H_h=sum_i c_i L_(i,h) z_(i+h).

The native recurrence gives
H_(h+1)-H_h=sum_i c_i F_(h,i)=0 for h<t. Hence H_t=H_0=E.
The i-th term of H_t has two-adic valuation

    v_2(abs(c_i))+sum_(j=i)^(i+t-1)(k_j+e_j)+v_2(z_(i+t)).

The ultrametric inequality gives v_2(E)>=s when E is nonzero.
Since E is an ordinary integer and s>=0, 2^s divides E, including
E=0. The last valuation is the native endpoint guard, not a formal
terminal parameter. The use of odd denominators makes the valuation
argument valid without claiming that each H_t summand is integral.

## Full original affine price

The definitions of A and B give Az_0+B=DE. If E is nonzero, the
polynomial is nonzero, g is positive, and (Az_0+B)/g is a nonzero
ordinary integer. Its two-adic valuation is at least v_2(D)+s-v_2(g),
and its absolute value is at most ((|A|+|B|)/g)z_0. Taking logarithms
proves the claimed inequality. Both coefficients and the entire
content are retained. In the literal original n_0, the row is
A n_0+(A+B); it has the same gcd but a different coefficient height,
which must be used if that chart is chosen.

## Finite signed scalar consumer

For a finite horizon J set C_J=z_0+D_J and
u_i=Pi_i(D_J-D_i). Positivity gives u_i>=0 and z_i=C_J Pi_i-u_i.
Put phi=sum c_i Pi_i and delta=sum c_i u_i. The invariant H_t gives

    E=C_J phi-delta,
    delta=sum_i c_i L_(i,t)u_(i+t),
    |delta|<=T=sum_i |c_i| L_(i,t)u_(i+t).

If z_0|phi|>T then E is nonzero because C_J>=z_0. If also 2^s>T,

    C_J >= (2^s-T)/|phi|.

There is no assertion that a row meeting either condition exists at
every dimension, or that the right side tends to infinity.

## The initial ternary toll

If e_0=1 and k_i<=K for 1<=i<=n, the first kernel equation gives
3^{max(0,k_0-K)} dividing c_0. Its i=0 coefficient has ternary
valuation -k_0, while all the other coefficients have valuation at
least -K. This is a finite initial cost, not an impossibility theorem
for its later amortization.

## Verification and scope

This is the author proof; no independent or formal verification is
asserted. The proof uses one positive ordinary source and its exact
intermediate valuations. It does not use L6000 or a growing-dimensional
Subspace Theorem. The algebraic kernel construction alone also applies
to other affine systems; it does not exclude their positive cycles.
The actual signed and quinary controls, and the additional hypotheses
needed for a positive bounded anchor, are recorded in
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/sources_and_controls|the control comparison]].
