---
name: theory/models_computation/source_elimination/L12272_source_dependent_two_block_lift/_proof
title: "Source-dependent two-block native lift: proof"
desc: "Two full ternary divisors and a canonical endpoint can be solved by an exact exponent lift, without a bound on the source price."
tags: []
sources: []
created: 2026-10-29T07:10:00Z
updated: 2026-10-29T07:10:00Z
---

# Source-dependent two-block native lift: proof

***

## Elementary exponent order

For nonzero integer k,

    v3(4^k-1)=1+v3(k),

where negative k may be interpreted in the 3-adic units, or avoided by
interchanging the two exponents in a difference. For k positive and prime
to 3, expand (1+3)^k modulo 9. Repeated cubing increases the valuation
by exactly one: if a=1+3^h u with 3 not dividing u and h>=1, then
(a^3-1)/3^(h+1) is u modulo 3. This proves the identity.

Consequently 2 has exact order M=2*3^(r-1) modulo 3^r. An exponent
with 2^m=1 must be even; writing m=2k gives 3^(r-1) dividing k.
There are exactly M units modulo 3^r, so powers of 2 list all of them.
Since H1-1 is a unit, the first congruence has exactly one b0 modulo M.

## The whole second divisor

Let b=b0+Mt. For distinct nonnegative t,t', subtraction gives

    H3(t)-H3(t')
      =2^r*2^(b0+M*min(t,t'))*(H1-1)
        *(2^(M*abs(t-t'))-1)/3^r

up to its sign. All displayed factors outside the final difference and
3^r are ternary units. The preceding valuation identity therefore gives

    v3(H3(t)-H3(t'))=v3(t-t').

In particular H3(t) modulo 3^k depends only on t modulo 3^k, and the
induced map is injective on the 3^k residue classes, hence bijective.
For any c>=1 there is one class t modulo 3^s with

    H3(t)=1-2^(-c) modulo 3^s.

Of its three extensions modulo 3^(s+1), exactly one continues to satisfy
that congruence at precision s+1. The other two satisfy

    v3(2^c(H3(t)-1)+1)=s.

Each class has nonnegative representatives with b>=1, by adding a
multiple of 3^(s+1) to t if necessary. This gives the exact, source-dependent
full divisor. A bound on the size of such representatives is not part of
the argument.

## Native positivity and canonicality

The initial q O letters are native by 3^q dividing H0. They give the
integer H1>=2. The first E run gives H2=2^b(H1-1)+1>=3. Since
3^r divides H2, all r subsequent O letters are native; their endpoint
H3 is at least 2^r. The next E run gives H4=2^c(H3-1)+1, a positive
odd integer whose exact ternary valuation is s. All s final O letters
are native and give Q=2^s H4/3^s, which is even and a ternary unit.
Every intermediate shifted state is at least 2. Thus the corresponding
physical path remains positive, and every letter is an ordinary inverse
Collatz step.

This does not infer admission from a symbolic residue alone. It constructs
a finite exponent b for the same H1, uses both entire divisors and then
uses exact final valuation for canonicality.

## Price is a separate condition

For the boundary H0=4(2^N-1), write p=q+r+s, e=b+c,
u=2^(p+e), d=3^p and

    beta=2^(r+c+s)(2^b-1)*3^q +2^s(2^c-1)*3^(q+r).

Direct composition gives Q=(uH0-beta)/d. If the original rank is
R=1+(2^(N+36)-C0)/D, its complete price numerator is

    dD(R-Q)=2^N L+K,
    L=d*2^36-4D*u,
    K=d(D-C0)+D(4u+beta).

The lifting proof does not control this sign. The finite evidence includes
native lifts with both positive integer endpoints and negative price.

## Controls and scope

The shifted odd inverse for 3x-1 is (2H+2)/3, and that for 5x+1
is (2H+2)/5. The displayed homogeneous O formula specifically uses
3x+1. Admission algebra on its own excludes no cycle, including the
four retained control cycles. No convergence theorem is deduced.
