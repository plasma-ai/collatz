---
name: theory/g0_cycles/L2907_dyadic_hole_residue_barrier/_proof
desc: "The exact dyadic map, its scale-lift law, a uniform increasing same-residue return, and the fixed-feature obstruction."
tags: []
sources: []
created: 2026-10-26T13:30:42Z
updated: 2026-10-26T15:18:29Z
---

# theory/g0_cycles/L2907_dyadic_hole_residue_barrier/_proof

***

## Exact map and holes

Write b=2^H and ell(u)=2^v2(u). For u in I_H=[b,2b) intersect Z,
3u+ell(u) lies in [2b,8b), so its normalizing exponent d is 1 or 2.
An even u gives 4 dividing 3u+ell(u); its image is always integral. For
odd u, only division by four can fail, and this happens exactly when

    u=3 mod 4,  3u+1>=4b.                            (1)

These are precisely the holes.

The map from a positive odd integer y<2b to
u=2^(H-floor(log2 y))*y is a bijection onto I_H. Its inverse is oddpart(u).
Writing u=2^r*y shows 3u+ell(u)=2^r*(3y+1). The normalized image is an
integer exactly when the ordinary odd successor of y is still below 2b;
in that case its odd part is that successor. This proves the cycle
conjugacy, including the fixed vertex b corresponding to the trivial odd
cycle {1}. Every finite ordinary cycle fits below 2b for some H.

On doubling a vertex, N(2u)=2N(u), and the normalizing exponent at H+1
equals the one at H. Therefore a defined old edge obeys

    F_(H+1)(2u)=2F_H(u).                             (2)

At an old hole the old quotient is a half-integer. Its doubled vertex has
the integer, odd image (3u+1)/2. Thus new edges connect old exits to new
odd vertices. The identity retains the literal lowbit forcing; replacing
that term by one would change the graph.

## A uniform return with identical residues

Let b>=1024M and t=floor(b/(64M)). Then t>=16, Mt<=b/64 and
Mt>=b/64-M. In particular

    54Mt-2 <= b <= 72Mt-4.                           (3)

The left inequality is immediate from Mt<=b/64. For the right one,
72Mt-4>=9b/8-72M-4>=b+56M-4>=b.

Set h=96Mt-5, x=144Mt-7 and w=108Mt-5. Inequality (3) gives
b<=h<w<2b and 3h+1>=4b; the same lower inequality holds for w.
Both h and w are 3 modulo four, so (1) makes them holes. Also
2b<=x<4b, and the exact equations are

    3h+1=2x,    3x+1=4w.                            (4)

At level H+1, the first equation and ell(2h)=2 give
F_(H+1)(2h)=x. The second equation gives F_(H+1)(x)=2w, with the
required normalizing divisions four and two respectively. The intermediate
vertex x is odd, so it is not a lifted old hole. This is a first return,
not merely two disconnected valid equations.

Finally w-h=12Mt>0, and h,w both equal -5 modulo M and 1 modulo three.
Thus any potential Phi_H(h mod M) takes the same value at the endpoints
of this actual increasing return. It cannot decrease strictly on every
return. The construction works at every H satisfying b>=1024M, so it
refutes a fixed-modulus ranking uniformly over levels.

## Fixed prime valuations do not repair the rank

Suppose a proposed rank uses a fixed modulus M0 and v_p(h) for a fixed
finite set of primes. Choose M to be a multiple of M0 and of p^2 for
each of those primes, and choose H with 2^H>=1024M. The same construction
has h=w=-5 modulo p^2. If p=5, both valuations equal one. For every
other selected prime they equal zero. Their residues modulo M0 also agree.
Any function of these features and H therefore agrees at the two endpoints.
No restriction on the numerical form of that function is needed.

This argument concerns fixed finite feature sets. It does not exclude a
modulus comparable to the entire interval, unbounded collections of prime
data, a rank using the actual return path, or a nonlocal graph argument.

## A fixed continuous normalized-height profile also fails

Suppose a continuous f on [4/3,2] decreases strictly on every hole return
after normalization by b=2^H. Hole labels really lie above 4b/3: their
3h+1 is 2 modulo four and at least 4b, hence is at least 4b+2.

Two literal return families suffice. For h=27 modulo 32, the physical
exponents 1,2 give the return P(h)=(9h+5)/8, with higher-level path
2h -> (3h+1)/2 -> 2P(h). For h=55 modulo 128, exponents 1,1,3 give
Q(h)=(27h+19)/32 and path
2h -> (3h+1)/2 -> (9h+5)/4 -> 2Q(h). All intermediate vertices are
odd. For every fixed z in (4/3,128/81), there are h=27 modulo 32
with h/2^H tending to z; at all sufficiently large H these are valid
P returns, with both endpoints in the old holes and intermediates in the
new interval. Likewise z in (128/81,16/9) is approximated by valid Q
returns with h=55 modulo 128. One can further choose h=91 modulo 96
in the first family and h=55 modulo 384 in the second; then all ordinary
states in both paths are prime to three. The strict open intervals leave room for
the bounded additive constants in the two maps.

Continuity and the assumed decrease give the limiting inequalities

    f((9/8)z)<=f(z),     4/3<z<128/81,
    f((27/32)z)<=f(z),   128/81<z<16/9.              (5)

In logarithmic coordinates on [4/3,16/9), these two branches are rotation
by log(9/8) on a circle of length log(4/3). Their ratio is irrational:
a rational equality would equate positive powers of two and three, since
(9/8)^q=(4/3)^p implies 3^(2q+p)=2^(3q+2p). Every tail of an irrational
rotation orbit is dense. This elementary fact follows by finding arbitrarily
small nonzero rotations among finitely many fractional parts and using their
multiples to meet every interval.

Choose an orbit avoiding the branch endpoints. By (5), its f-values form
a nonincreasing bounded sequence and therefore converge. Every point in
the interval is approached by a subsequence, so continuity makes f constant
on [4/3,16/9]. But the actual H=6 return 91 -> 103 has both normalized
endpoints strictly inside that interval. Their f-values then agree, contradicting the
required strict decrease. This proves the continuous-profile clause.

The conclusion concerns one fixed f across levels. It does not address an
arbitrary height-dependent profile or a combined real/residue function.

## Whole-target gap and controls

A proof that every F_H has only its trivial cycle would prove L526 by the
conjugacy above. Assuming the preceding level is acyclic, one may eliminate
its forest paths and study the new boundary. That boundary must account for
all new odd vertices. A hypothetical cycle staying entirely among them
would not meet a lifted old hole, but is excluded by the separate
single-binade theorem L368(i). Neither the remaining boundary acyclicity
nor an applicable global rank is proved.

Even the numerical ordering of hole labels has both directions. The literal
return at H=5 is 110 -> 83 -> 125 -> 94, from hole 55 to hole 47; at H=6,
182 -> 137 -> 206 returns from 91 to 103. All these hole labels are prime
to three. The general same-residue construction rules out the specified
finite arithmetic repair of strict ranking, not the whole induction route.

For the controls use N(u)=q*u+c*ell(u) and its actual normalizing exponent.
The positive 3x-1 cycles through 5 and 17 and the 5x+1 cycles through 13 and
17 remain cycles after normalization. Positive 3x-1 also represents the
corresponding negative 3x+1 cycles under sign reversal. No cycle exclusion
has been inferred from the existence of exits or from the lifting identity.
