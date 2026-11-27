---
name: theory/g0_cycles/L2803_multiplier_power_returns/_proof
desc: "Proof of integer clearing, complete cycle integrality, the inverse and the exact finite weight bound."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2803_multiplier_power_returns/_proof

***

Write v_p for the usual rational p-adic valuation and oddpart(z) for
z/2^v_2(z), with z nonzero. Both x and y are odd, and q is odd, so s is
2-adically odd and positive. Every iterate is positive and 2-adically odd;
there is no zero numerator. The denominator of s divides 3^h.

## Integer clearing

An explicit integer calculation proves the assertion. Put

    u_0=c*x+(3^h-c)*y,
    e_t=v_2(u_t+3^(h-t-1)),
    u_(t+1)=(u_t+3^(h-t-1))/2^e_t, 0<=t<h.

Inductively each u_t is a positive odd integer, e_t>=1, and
T^t(s)=u_t/3^(h-t). Indeed,

    3*(u_t/3^(h-t))+1
       =(u_t+3^(h-t-1))/3^(h-t-1),

and the denominator is odd, so the displayed e_t is exactly the literal
valuation. At t=h the rational auxiliary coordinate is u_h, an odd integer.
All subsequent edges are ordinary unit-forcing integer edges.

The u-rows are auxiliary integer arithmetic, not claimed unit-forcing orbit
edges. The rational coordinates T^t(s) have forcing 1 throughout. If s
returns to a cycle before or after time h, that cycle is reached from the
integer T^h(s) or contains it. Forward traversal then proves that every cycle
phase is an odd integer. Positivity holds throughout. The cycle may be fixed
1; excluding it and proving a smaller original rank are additional guards.

For the native controls, replace 3 by m and the added power by d*m^(h-t-1),
where m>=3 is odd and d is odd. The same identity holds when all auxiliary
numerators are nonzero; sign conditions must also be checked if d is negative.
It gives integer output for integer source phases. Dividing by an odd d
commutes with every literal edge and preserves its valuation. This explains
the normalized controls without confusing native and unit rounding.

## Decorated inverse

For a word e=(e_0,...,e_(k-1)), use

    C_e=sum_(r=0)^(k-1) 3^(k-1-r)*2^(e_0+...+e_(r-1)).

Repeated substitution of the literal rows gives
2^a*y=3^k*x+C_u for the source arc. Substituting this into the weighted mean
and collecting x gives

    q*2^a*s=(c*2^a+(q-c)*3^k)*x+(q-c)*C_u.

Its x coefficient is positive. The transient similarly gives
2^B*Y=3^t*s+C_v. Solving these two equations yields both inverse rows in
the statement. Retaining the source word and one recovered phase reconstructs
the entire source orbit. For an accepted source-generated target these are
exact identities and recover the original integers. Arbitrary target data
still require the displayed divisibility conditions and literal source rows;
no universal inverse domain is asserted. The same calculation with multiplier
m and forcing d replaces every 3 by m and each carry C by d*C.

## Finite reduced-weight bound

Reduce c/3^h=c0/3^h0, where 3 does not divide c0 and h0>=1. Put
v=v_3(x-y), a finite nonnegative integer because x and y are distinct.
Then

    s=y+c0*(x-y)/3^h0.

If h0>v, its reduced denominator is exactly 3^(h0-v): after removing 3^v
from the numerator, the c0 term is a unit modulo 3 and the other term is
zero modulo 3. If h0<=v, s is already an integer.

For a reduced state n/3^r with r>=1 and 3 not dividing n, one step first
gives (n+3^(r-1))/3^(r-1). For r>1 the numerator is still prime to 3;
division by a power of two does not change the power of 3 in the denominator.
Thus exactly one denominator factor of 3 is removed at each step until none
remains. A rational periodic point of odd word f has denominator dividing
2^sum(f)-3^len(f), which is prime to 3. Consequently its transient has
length at least max(0,h0-v).

If t+ell<=K and ell>=2, then t<=K-2, whence h0<=v+K-2. The finitely many
pairs (h0,c0) with this bound and 0<c0<3^h0, 3 not dividing c0, contain
every weighted seed that can meet the stated return restriction. This is
completeness for that family and restriction, not for arbitrary transients or
all non-affine transformations. A common source denominator prime to 3 gives
the same calculation with v=v_3(x-y); the final target denominator then only
divides that common denominator, rather than necessarily being one.

For the 5x+1 control the proof uses powers and valuations of 5 instead. These
integer-clearing facts alone cannot exclude its least nontrivial cycle.
The retained exact controls enforce nontriviality and original rank on the
same target.
