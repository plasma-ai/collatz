---
name: theory/g0_cycles/L2546_nearest_crt_seed_bound/_proof
desc: "Solving nearest congruence lattices gives a finite doubling orbit and a half-diameter bound, with explicit limits on its dynamic consequence."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2546_nearest_crt_seed_bound/_proof

***

Write `odd(z)=|z|/2^v2(z)` for nonzero z. Changing B to |B| only
reverses the coefficient k, so assume B>0 and put t=v2(B).

## The complete finite set

If v2(A)<t, every A+kB has valuation v2(A). Thus only h<=v2(A)
is possible, and the only effective congruence is divisibility by p.
Let r be the least residue of A*p^(-1) modulo B. The two neighboring
numerators are p*r and p*(r-B). Taking their odd parts gives the whole
set; the dyadic requirement adds no further value.

Suppose v2(A)>=t. Write

    a=A/2^t, b=B/2^t, d=gcd(a,b), b0=b/d.

Both b and d are positive odd integers. Requirements h<t give the
same lattice as h=t. For h>=t the equation is

    a+k*b = p*2^(h-t)*z.

Since p and two are coprime to b, z is divisible by d. Set z=d*u.
Reduction modulo b0 gives

    u = (a/d)*p^(-1)*2^(-(h-t)) (mod b0).

For b0>1, let r_s be its least residue, s=h-t. The nearest choices
are u=r_s and u=r_s-b0. Hence the exact union is

    {p*d*odd(r_s), p*d*odd(r_s-b0) : s>=0}.

All r_s are units modulo b0; they form a finite inverse-doubling orbit
of period ord_(b0)(2). For b0=1 the nearest choices are zero and one
neighbor; after discarding zero the set is {p*d}. This also handles
the endpoint where the original lattice contains zero. For b0>1,
neither representative is zero.

## Ordinary source bound

At p=1, every output is at most B. If A and B are even, the first
valuation case gives a residual of absolute value less than B,
divided by at least two. The second gives an odd part at most
d*b0=b=B/2^t<=B/2. Thus every output is at most |B|/2.

For odd integer phases, both a product difference A and a phase gap B
are even. If all phases have the same sign, put

    M=max_i |x_i|,  Delta=M-min_i |x_i|.

Distinct phases give 0<Delta<=M-1. Assign the source sign to the
positive odd part y. Then

    0<|y|<=|B|/2<=Delta/2<M.

For b=+1 or -1 the numerator 3y+b is even and nonzero. Therefore

    |T(y)| <= (3|y|+1)/2
           <= (3*Delta+2)/4
           <= (3*M-1)/4 < M.

This proves the first-edge bound. It does not bound later iterates.

## Divisor class and controls

Let delta be the odd part of the gcd of all source phase gaps. All
phases are congruent modulo delta, so every product difference and
every phase gap is divisible by delta. Division by powers of two
preserves this divisibility. If delta>1 and b=+1 or -1, the numerator
m*y+b is nonzero modulo delta, as is its odd part. Thus no successor
belongs to the selected divisibility class.

Native 5x+1 through 13 has phases (13,33,83), delta=5 and selected
seeds {5,15,25,35}; every first step leaves that seed set. Native
3x-1 through 17 has maximum 91, minimum 17 and selected seed 37, attaining
Delta/2. Its literal path

    37 -> 55 -> 41 -> 61 -> 91

shows that the initial and first-edge bounds do not imply strict
trapping. Negative 3x+1 has the sign-conjugate path. These are controls
on an inference to dynamics, not counterexamples to the stated theorem
or to the positive 3x+1 cycle conjecture.
