---
name: theory/g2_divergence/L4324_moving_exit_square_content/_proof
title: Odd suffixes and content of moving exit squares — proof
desc: |
  Odd suffixes and content of moving exit squares.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Odd suffixes and content of moving exit squares — proof

***

The branch convention is even z -> 3z/2 and odd z -> (z+1)/2,
with z=x+1 for the positive shortcut Collatz map. Every form is evaluated
at the one fixed integer source. For a nonzero row F with full content g,
write Q(F)=2^{v2(F(z)/g)}/(||F||_1/g).

Let z=z_0>=2 be a positive ternary source. At time T immediately
after a nonempty one-run, z_T is odd and divisible by 3. Put

    a=3^O_T, b=E_T-2^T,
    n=az+b=2^T*(z_T-1), q=odd(z_T-1).

Then gcd(a,b)=1, since b=2^T*(z_T-1) mod 3 and z_T=0 mod 3.
Also gcd(a,q)=1. This primitivity is essential: at arbitrary
times one must not silently discard a growing power of three.

Write z_T-1=2^k*q. The next k branches are exactly zeros and
z_(T+k)=q+1. On a divergent positive orbit, the tail minimum
tends to infinity: otherwise a finite set of ordinary positive values
would be visited infinitely often, forcing a repeated value and a periodic
bounded future. Since T+k>=T, this proves

    q -> infinity along all such run exits T -> infinity.   (1)

There is no assumption that k, the intervening gaps, or the depth
of the original run is bounded. This is where ordinary positive
orbit integrality, rather than a formal tape or a 2-adic point,
enters the argument.

For the ordinary primitive prefix f=(a,b), (1) gives
Q(f)<=z/q -> 0. For the canonical square T_0, there is
a stronger content statement. More generally, for any integer
delta define

    A=a^2*z+2ab-delta=2a*n-a^2*z-delta,
    B=b^2+delta*z,
    g=gcd(A,B)=gcd(A,n^2),
    d=gcd(q,a^2*z+delta).

For each odd prime, min(v_p(A),2*v_p(n)) is at most
2*min(v_p(A),v_p(n)). Since gcd(q,A)=d, this proves

    odd(g) divides d^2,
    Q(T_delta) <= z*(d/q)^2.                           (2)

The second inequality retains the full height: it follows from
n^2=Az+B and |Az+B|<=z*(|A|+|B|), then removes exactly the dyadic
part and bounds the remaining odd content by d^2.

For delta=0, coprimality of a and q gives d=gcd(q,z). Therefore

    Q(T_0) <= z*(gcd(q,z)/q)^2
             <= z*odd(z)^2/q^2 -> 0.                  (3)

This proves conditional decay of the UNSHEARED square on every
divergent positive history, even with all prefix costs included.
It supplies no useful ratio estimate for that proposed construction.
Since this hypothetical class may be empty, it is not a counterexample
to a conditional whole-pillar supplier or a refutation of L528.
It does not prove failure of arbitrary shears: [[theory/g2_divergence/L4323_three_bank_square_completion/_index|L4323's actual-source completion has]]
d=q at the very same actual source, and evades (3) legitimately.
Nor does (3) assert that every affine-polynomial mixture is of
this canonical form with delta=0.

The exact sheared obstruction still left by (2) is

    q / gcd(q,3^(2O_T)*z+delta_T).

Along a selected sequence with Q>=epsilon>0 this quotient must be
at most sqrt(z/epsilon), by (2). Any
supplier built through these moving exit squares must couple this
divisibility to the raw bank coefficients and the full height.
No such useful cofinal occurrence estimate follows from H2 here.

The shared evidence
`util/tangent_exits.py` checks 992 ternary exits,
69 quinary exits in its stated finite scope, and 6065 separate
integral sheared-row cases including negative b and delta. At
z=704,T=53 it records q=8807, z_(T+2)=8808, odd(g)=1 and the
bound 704/77563249. These checks test the formulas; the argument above, not the finite
sample, proves the asymptotic statement.
