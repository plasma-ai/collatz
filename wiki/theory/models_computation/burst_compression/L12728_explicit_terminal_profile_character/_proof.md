---
name: theory/models_computation/burst_compression/L12728_explicit_terminal_profile_character/_proof
title: "The first-tail character is an explicit bottom coefficient \u2014 argument"
desc: "A three-case bottom coefficient gives a sufficient original-tail certificate, is formally primitive, and has an all-degree integral cofactor lift."
tags: []
sources: []
created: 2026-10-29T22:12:46Z
updated: 2026-10-29T22:12:46Z
---

# The first-tail character is an explicit bottom coefficient — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the common profile conventions]].

## Character identity

Write R_k=Y^o_k U_k. In the last kernel equation divide by
Y^(o_(2n)+Phi(-n)). The normalized exponents in columns 2n,2n-1,2n-2
are respectively 0,a,a+b; every earlier column has exponent at least
a+b+1. If a=1, the constant coefficient gives U_(2n)(0)=0, and the
coefficient of Y gives

    [Y]U_(2n)+J_(2n-1)+(1-b)J_(2n-2)=0.

For the first tail equation, set f(k)=o_k+Phi(n+1-k). Direct subtraction
using o_k=n^2-floor(k^2/4) gives

    f(k+1)-f(k)=floor(k/2)-n-epsilon_(9n-k)<=-1.

Hence f(2n)=Phi(1-n), f(2n-1)=Phi(1-n)+1+b, and all earlier f(k) are
at least Phi(1-n)+2. If a=0 the only bottom contribution is J_(2n).
If a=1, U_(2n)(0)=0 raises that term by one; at the new bottom the
possible contributions are [Y]U_(2n) and, when b=0, J_(2n-1).
The preceding last-equation identity gives the other two cases of chi.
It also proves the termwise lower bound. The polynomial test in L12727
now applies whenever v2(chi)<=2. An odd character has zero cancellation
excess. A zero character does not imply failure of the tail certificate.

## Primitive formal section

Normalize every kernel equation at its lower minimum and take even
pivot columns 2,4,...,2n. By L12107, their constant matrix A0 has
determinant one and inverse entries 0,+1,-1. Choose free coordinate
h=2n-1 equal to one, all other free coordinates zero. The corresponding
constant free column has exactly one entry equal to one: at row n if
a=0, and row n-1 if a=1.

The inverse is the signed path matrix of an acyclic orientation of a
path. When a=0 the last pivot value is -1. When a=1 the penultimate
pivot value is -1 and the last is zero. To see the latter zero, the
entry joining the last row to the penultimate pivot cannot be constant
when a=1; the unique path is absent. Thus the bottom character is -1
for a=0 or a=b=1, and +1 for (a,b)=(1,0).

The full formal solution U_even=-A(Y)^(-1)C_h(Y) is integral because
A0 is unimodular. Only normalized order a is needed to see the unit
tail. If a=1, the last pivot coefficient of Y is -b, by the displayed
last-equation identity. Constant coefficients have absolute value at
most one. Each degree-one row of A has at most two nonzero entries:
strict even-column differences leave only the two neighboring pivots.
Its degree-one right-hand side is bounded by three. Multiplication by
A0^(-1) bounds each linear coefficient by 3n. The jet l1 height is at
most 3n+1. This says nothing about the remaining coefficients of an
exact bounded polynomial lift.

## An exact cofactor section, with its unpaid degree

Take the n by n normalized even block A(Y) and free column C_h(Y).
Set U_h=det A and U_even=-adj(A)C_h, all other free coordinates zero,
and R_k=Y^o_k U_k. This is an exact integral lower-profile kernel row.
Since det A(0)=1, its bottom agrees with the preceding formal section,
so chi=+/-1. Each coordinate determinant has at most n! signed monomials,
whence H(R)<=n! before division by a common polynomial factor.

The even-column exponent array is strictly Monge: increasing a column
index by at least two strictly changes adjacent row differences.
The reverse permutation is the unique maximum-weight determinant term,
so it cannot cancel. For reverse row i put r=2i-n-1. Its deterministic
normalized exponent is r^2-r; its binary correction is a prefix
difference of signed length 2r. Summing gives

    n(n^2-1)/3-floor(n^2/2) <= deg det A
        <= n(n^2-1)/3+floor(n^2/2).

Here sum_i(r^2-r)=n(n^2-1)/3, and the total possible positive or
negative binary correction is at most floor(n^2/2). The free coordinate
h has normalized upper width s_h-o_h=n-1. The raw section therefore
requires t>=deg det A-(n-1), a cubic lower bound for this construction.
This is not a lower bound on the best useful row.

A common nonmonomial gcd has constant coefficient +/-1, since it
divides U_h with constant one. Dividing it preserves chi up to sign,
but can increase coefficient height; the n! bound is only for the raw
section. Primitive quotients are repriced separately. The finite
order-sixteen failure and same-prefix repair are retained in L12733.
