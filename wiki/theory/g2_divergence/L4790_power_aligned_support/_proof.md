---
name: theory/g2_divergence/L4790_power_aligned_support/_proof
title: "Paid auxiliary values on a power-aligned support: proof"
desc: "Complete author argument with its scope and coefficient costs."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Paid auxiliary values on a power-aligned support: proof

***

Termwise evaluation gives

    J=sum_S c_ij (-c_0)^j b^i 3^(nu*j-o*i-L_-).

Every exponent of 3 is a nonnegative integer, so J is an ordinary
integer. The two values Y_m(b/a) and -c_0*3^nu differ by a multiple
of b^m in Z_2. Polynomial substitution preserves that congruence.
Formal order gives P(b/a,Y_m(b/a)) divisible by b^m, since a is
odd. Scaling by any integer power of 3 is a two-adic unit, so J is
divisible by b^m as well.

If J is nonzero, |J|>=b^m. The triangle inequality gives the
termwise bound in the statement. Bounding the exponents separately
gives C b^I c_0^K 3^(L_+-L_-).

For the original power root Z_N=7(3^N-1)/22, let

    a=3^o, b=2^t, Q=a-b, M=Q(E_u-E_v),
    A_0=a(Q Z_N+E_v), D=a(22E_v-7Q), E=22M,
    Y_m=D+E F_m, c_0=7Q, nu=N+o.

The original-source identity 22A_0=7aQ*3^N+D shows that
Y_m(b/a)+c_0*3^nu=22(A_0+M F_m(b/a)). Thus the source congruence
implies the theorem's hypothesis. A fixed common power of 3 may be
divided from D,E and c_0*3^nu; this lowers nu without changing N
or the ordinary root. For 23/32 it gives
D=3^10, E=10120, c_0=805, nu=N+3.

At an actual earlier bank with accumulated exponents T,O and affine
constant B, keep

    22*2^T z=7*3^(N+O)+22B-7*3^O.

The same construction uses

    D=a[Q(22B-7*3^O)+22E_v*2^T], E=22*2^T M,
    c_0=7Q, nu=N+O+o.

Every term retains the original power. If a nonpower U replaces 3^N,
write U=3^s U_0 and retain the entire core in c_0=7Q U_0,
with nu=s+O+o. Treating U_0 as one changes the source.

A support near nu*j=o*i may replace a rectangular power price by its
band width. It does not make the number of monomials, their coefficient
heights or the possibility J=0 free. The truncation polynomial
P=Y-Y_m only recovers J=-22*2^T*b^m*w_m after its monomial
denominator is cleared. It is the affine identity, not extra separation.
The complete-digit recurrence a=3,b=2,w_0=3^(nu-1) supplies an
infinite positive exact-power control, so a universal nonzero supplier
covering that recurrence would be false. Sparse macro hypotheses remain
essential to any proposed supplier.
