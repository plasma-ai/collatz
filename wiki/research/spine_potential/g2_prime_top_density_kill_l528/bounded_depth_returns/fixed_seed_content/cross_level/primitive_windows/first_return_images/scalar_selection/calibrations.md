---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/scalar_selection/calibrations
title: Phase and coefficient-lattice obstructions
desc: |
  A same-seed failure of uniform epsilon pricing and the exact digit-root precision mismatch.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Phase and coefficient-lattice obstructions

***

**Standing.** Author-recorded counterexamples and deductions, with the
scopes stated below. Not a refutation of L528.

## A uniform epsilon price law fails

The proposed price comparison, within V-only constants, to
c*z*(1+|gamma-mu|)/epsilon is false even on one fixed integer seed. A rounding
upper bound is not a matching necessary error bound. The same original
seed supplies an explicit counterfamily.

Use the fixed-source notation from
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/scalar_selection/all_scalar_prices|the all-scalar comparison]], with gamma=mz/2^L.

Take z=2, on its actual period-two orbit 2,3. At T=2r, r>=1,

    y=2, e=r_local=1, S=3, L=2r+4,
    m=3^(r+1), c=5, mu=5/16,
    N=1+2*3^r,
    k=(2^(N-1)-1)/m.

The binomial identity for successive powers of three shows m divides
2^(2*3^r)-1. Thus k is a positive odd integer and N>=L. Take the exact
short-C image target

    k0=5k,    E=5*2^(N-L).

Moreover k is the nearest odd integer to 2^(N-L)/gamma: their distance
is 1/m<1. Thus it also belongs to the nearest-odd rounding family.

The resulting full original row and its full content are

    F=5*(2^(N-1)-1,2),       gcd(F)=5.

It is an actual first failure, not a zero form. Its quality and relative
deficit are

    Q=2*2^N/(2^N+2),       epsilon=1-Q/2=2/(2^N+2).

The L4345 lift costs at most a fixed constant times

    2+5k+5*|2^(N-L)-mu*k|.

Since 2^(N-L)-gamma*k=2/2^L, this is
O(1+5k*(1+|gamma-mu|)). Dividing by the claimed scale
5*2*(1+|gamma-mu|)/epsilon gives O(1/m), which tends to zero.
Every anchor is globally pd of depth one, and the seed is fixed throughout.
This refutes the V-uniform comparison as stated. It does not refute a
separately DIV-conditioned estimate.

The exact driver constructs the stated preimages and recomputes the full rows for
r=1,...,8. At r=8 it has N=13123, m=19683, and an actual lift price only
about 0.0001801 times the claimed scale. The asymptotic counterexample is
the preceding proof, not an extrapolation of those values.

**Repair:** keep the all-scalar comparison, the actual phase of 2^N against the original m and
the full residual coordinate. Neither the supremum Q=z nor this failure
closes the conditional supplier. They identify the false uniform estimate.

## Digit roots and weighted return banks have different precision

[[theory/g2_divergence/L4338_pd_digit_source_roots/_index|L4338]] constructs a row R_0=sum c_j P_(T+j), of original coefficient cost
sum |c_j|. Its first shifted evaluation has valuation exactly T+e,
e=v2(y), and its leading coefficient is odd. Its primitive precision is
therefore T+e. This remains true for the carry-only odd-root class.

By contrast the weighted first-return bank uses c_j=2^(S-j)v_j with
v_S odd. Every genuine nonzero first output has primitive precision at
least L=T+S+1>T+e. Hence no odd scalar of the digit root's first output
belongs to that bank. An even scalar does not repair this: it destroys
odd genuineness, and removal of its two-content restores the same deficient
primitive precision. Larger support and later endpoint labels do not add
precision to this row.

**Failure scope.** The low cost of L4338
cannot be substituted into [[theory/g2_divergence/L4348_fixed_fraction_return_price/_index|the moving price law]], the long-C exit floor, or the weighted
bank's rate. This does not invalidate L4338 or exclude its use in its own
unrestricted original-prefix coefficient lattice. The repair must actually
change the row and prove the additional zero/precision conditions, retaining
the resulting full original price.

The full-kernel repair has a separate first test in
[[theory/g2_divergence/L4349_pd_digit_kernel_quality_bound/_index|L4349]]: an ordinary globally depth-one family has
complete H-bit-kernel quality envelope 9/2 at sub-square-root price,
and a second zero costs at least y/6. This covers all relations in that
support, while leaving longer supports and DIV-conditioned suppliers open.
