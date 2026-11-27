---
name: theory/models_computation/source_elimination/L5255_two_fractional_head_families/_proof
desc: Two guarded incoming families cross the fractional reserve and contract the original canonical rank. The argument retains its exact scope.
tags: []
sources: []
created: '2026-10-26T20:00:00Z'
updated: '2026-10-26T20:00:00Z'
---

# theory/models_computation/source_elimination/L5255_two_fractional_head_families/_proof

***

Author-recorded proof; no independent verification is claimed.

For the shortcut map T(n)=n/2 on even n and (3n+1)/2 on odd n,
write n+1=2^i3^s v for a positive odd integer, with gcd(v,6)=1, and put

    pi(n)=(i+s,v), Q(j,v)=pi(oddpart(3^j v-1)), rho(j,v)=2^j v.

The fiber of (j,v) is {2^i3^(j-i)v-1:1<=i<=j}, and rho is its least
positive representative plus one. Unless a paragraph states a weaker guard,
the packet input is ell>=3, d>=1, n=3^d u, gcd(u,6)=1,

    n+5=2^(3ell+1)C, C positive odd, U=9^ell C=31 mod32,
    t=3ell+2, q=2ell+1, Y=(3U-7)/2, Yprime=(3Y+1)/2.

The actual forward word w=(OOE)^ell OE sends n to Y. The original rank
is rho(pi(n))=n+1. Odd inverse letters always mean the literal map
(2m-1)/3 on positive integers m=2 mod3; E means m -> 2m.

### The attached trunk and the unit-1 family

Replace the first O in w by E. This new forward word sends 3n+1 to Y,
since T(3n+1)=T(n). Its reverse is an attached inverse cut with
delta=3, beta=1 and q-1 odd letters. Inverse EO maps

    3^r A+1 -> 4*3^(r-1) A+1  (r>=1).

After d+1 such macros, the cut reaches

    M=4^(d+1)u+1

exactly at reserve exhaustion. No large intermediate sequence must be
stored: the formula retains its literal integrality at every step.

A pure O suffix from M does NOT give a new fiber. With
S_0=v3(2^(2d+1)u+1), each legal odd-tail member has address
(S_0+1,(2^(2d+1)u+1)/3^S_0). For u=1,
S_0=1+v3(2d+1), by the elementary odd-exponent valuation identity.

Instead put

    V=4M+1=4^(d+2)u+5, S=v3(V),
    p=2^S(V/3^S)-1.                                 (3)

If S>=1, inverse E^2 O^S is literal and ends at p. After k of its
odd letters,

    m_k+1=2^k V/3^k,
    h=2d+4+k, e=k, b=5*2^k-3^k.

For k>=1 these are positive odd integers in ONE new fiber
(S,V/3^S). The fractional numerator is prime to 3 and becomes negative
at k=4. When S>=2, v3(M+1)=1; the new fiber differs from pi(M).
Its canonical representative requires all S odd letters. Thus its excess
at Y is S, even though the new fiber is already visible at the first O.

For S>=d+7,

    rho(pi(p))=(2/3)^S(4^(d+2)u+5) <(8/9)(n+1).      (4)

Indeed the coefficient of n is at most
16(2/3)^7(8/9)^d<=16384/19683<8/9, and the constant is at most
5(2/3)^8=1280/6561<8/9.

This merges at the ORIGINAL quotient state, not just at Y. Set

    X_j=3^j 4^(d+1-j)u+1, 0<=j<=d.

The first full burst of p is O^S E^2 to M=X_0. For j<d, X_j=1 mod8,
so its full burst OE ends at X_(j+1). Finally X_d=4n+1 follows OEE
to z=(3n+1)/2. Since n+1=4v and z+1=6v, pi(z)=pi(n). Therefore

    Q^(d+2) pi(p)=pi(n),
    T^(S+2d+5)(p)=T(n),
    h_x=-sum_(i<d+2)L^i delta_(pi(p)), ||h_x||<=d+2.  (5)

Only d>=1 and n=3 mod8 are needed for this merger; the stronger packet
guards attach it to the obstruction and separate it from old lookahead.
It moves the original atom to p, without absorbing it.

The successful family is nonempty with fully explicit guards. For fixed
S=d+7 impose

    u=(3^S-5)4^(-(d+2)) mod3^(S+1).                  (6)

This forces u=1 mod3 and V=3^S mod3^(S+1), so S is exact. Intersect
with the packet's binary residue by CRT. Both moduli and every inequality
apply to the same resulting positive integer u.

### Repairing the unit-2 branch obstruction

If u=2 mod3, M is divisible by 3 and has no inverse O after ANY number
of E letters. This is an exact obstruction to the terminal-M branch, not
to the whole trunk. Stop one macro earlier, at

    X_1=3*4^d u+1.

Put

    N=32X_1+1=3(32*4^d u+11), S=v3(N),
    p=2^S(N/3^S)-1.                                 (7)

The inverse suffix E^5 O^S is literal. If S>=d+12, then

    rho(pi(p))=(2/3)^S(96*4^d u+33)<(8/9)(n+1),

because the coefficient of n is at most
96(2/3)^12=131072/177147<8/9, and the constant is at most
33(2/3)^13=90112/531441<8/9. The first full burst from p reaches X_1;
the remaining trunk gives

    Q^(d+1)pi(p)=pi(n),
    T^(S+2d+6)(p)=T(n), ||h_x||<=d+1.                (8)

For S=d+12 the exact guard

    u=(3^(S-1)-11)(32*4^d)^(-1) mod3^S               (9)

forces u=2 mod3 and the required exact valuation. This repairs the
specific unit-residue obstruction by changing the branch before M.

At X_1 the inverse path from Y has used q+d-1 odd letters. The first
O after E^5 gives 2^(2d+6)u+21, exhausting the reserve. After k more
odd letters its fractional coordinates are

    h=2d+6+k, e=k, b=22*2^k-3^k.

The numerator becomes negative at k=8. The canonical excess is S-1,
not S. This also lies outside [[theory/models_computation/source_elimination/L5254_bounded_fractional_excess/_index|L5254 the bounded-excess obstruction]] for sufficiently
large d in the contracting family.

### The new folds can precede arbitrarily long old windows

Choose L>=0, put B=3L+5, and refine the binary source guard to

    C=-9^(-ell) mod2^B,
    u=3^(-d)(2^(3ell+1)C-5) mod2^(3ell+1+B).          (10)

Then U=-1 mod2^B and Y+5=3(U+1)/2 is divisible by 2^(3L+4).
Thus at least L additional OOE bursts follow Y. Their canonical ranks,
and the original ell induced packet returns, all exceed n+1. The original
state is D with j=2; A/B and the j=3 calibration do not apply, and its
incoming D predecessor is absent because 2n+1=1 mod3.

The moduli of (10) and either (6) or (9) are coprime. Consequently there
are infinitely many original integers on which the incoming fold
contracts while every old induced return through ell+L expands. For any
prescribed old depth K choose L with ell+L>=K. This is a separation
from that finite catalogue, not a claim that one source evades all depths.

First examples, both with ell=3,d=1,L=4:

| family | original n | smaller p | Q clock p to pi(n) |
| --- | --- | --- | --- |
| (3), S=8 | 7804736396283 | 6496611345663 | 3 |
| (7), S=13 | 301848263810043 | 198523664949247 | 2 |

The first seven old induced returns expand on each same original. The
evidence tests seven members of the first family (d=1,1,2,3,8,32,128)
and five of the second (d=1,1,2,8,32), including successive members of
one progression in each. These finite tests support the explicit proofs;
the universal guarded assertions are not extrapolations from them.

The displayed merger identities use the constant +1 and the divisor three.
The native 3x-1 and 5x+1 maps use (2m-c)/a for an inverse odd step;
their complete control cycles retain positive component mass, and the
displayed unequal-clock endpoints do not agree under those native maps.
The exact evidence checks both controls on every specified family member.
CRT exhibits original integers satisfying the guards simultaneously. It
does not replace a preassigned unit u, and it supplies no universal selector.
