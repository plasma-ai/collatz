---
name: theory/g0_cycles/shifted_gcd/L10138_fixed_defect_closing_divisor/_proof
desc: "Full commutator identity, the zero-defect exception and exact modular cancellation of a compressed literal word."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:45:14Z
---

# theory/g0_cycles/shifted_gcd/L10138_fixed_defect_closing_divisor/_proof

Use H=gcd(e_i-1), M=2^H-1 and the unit-trial row
2^e V_next=3V+(2^(e-1)-1)/M. A block is written with its full
unreduced affine coefficients: a=3^k,c=2^S,b an integer. For
nonempty blocks a differs from c. Suppose a cyclic word first
uses J(v)=(A*v+B)/C and then t copies of F(v)=(a*v+b)/c.

Composition gives the full fixed-point numerator and denominator

    D=C*c^t-A*a^t,
    N=a^t*B+C*b*(c^t-a^t)/(c-a),
    V=N/D.

The geometric quotient is an integer. Put

    L=(c-a)*B+(A-C)*b.

Direct expansion, without discarding a summand, gives

    (c-a)*N-b*D=a^t*L.

Since a is a power of three and D is prime to six,
tau=gcd(D,N) divides L. Therefore tau divides gcd(D,L), giving

    D/gcd(D,L) divides d0=D/tau.

When L is nonzero, tau is prime to six and divides the integer
|L_23| obtained by stripping powers of two and three from L. Hence
d0>=D/|L_23|. If trial d closes ordinarily, D|d*N, so the identity
also forces D|d*L. It is a necessary condition, not an equivalence.

For fixed F,J with a<c, D=C*c^t*(1-(A/C)*(a/c)^t) grows exponentially
as t tends to infinity, while L is fixed. If L is nonzero, the
displayed lower bound eventually exceeds any fixed M. No bound
uniform in varying F or J follows.

## Zero defect

If L=0, the fixed point b/(c-a) of F is fixed by J as well.
For a complete positive literal cycle it is the full fixed point.
After translating back to the odd rational literal values, exact
2-adic valuations determine the itinerary at each value. Two
nonempty return blocks at the same point must therefore both be
powers of its minimal period. Their concatenation J F^t is
imprimitive. Thus a primitive positive word with two nonempty
blocks has L nonzero. Repeated-word and unit controls preserve the
zero-defect exception; division by L there would be invalid.

## Compressed exact gcd

Assume c>a and L nonzero and put ell=|L|. Compute

    g=gcd(ell, (C*c^t-A*a^t) modulo ell).

Then tau=gcd(g,N). To compute N modulo g without incorrectly
inverting c-a, compute

    R=(c^t-a^t) modulo g*(c-a), 0<=R<g*(c-a).

The integer R is divisible by c-a, and R/(c-a) is the geometric
quotient modulo g. Therefore

    tau=gcd(g, a^t*B+C*b*(R/(c-a)) modulo g).

All powers are obtained by modular exponentiation and every
prime-power multiplicity is retained.

For H=2 let J have coasts (2,2,24,1,2), and F have coasts

    g_i=floor((i+1)*15601/4563)-floor(i*15601/4563), 0<=i<4563.

Take t=322522. Positivity of the complete closing multiplier and
primitivity of this word are proved in
[[theory/g0_cycles/shifted_gcd/L10137_adaptive_residue_reconstruction/fixed_floors|the compressed-cycle certificate]].
The local executable certificate forms the two
finite block maps exactly. Its commutator has 24786 bits; the
first modular intersection is g=5 and the second gcd is one.
Consequently

    gcd(D,N)=1,
    d0=q=2^7975001535-3^5031665753, G=6.

The last equality uses M=3, gcd(3,D)=1 and L2731. Neither the
billions-bit denominator nor the billions-row word is expanded.

## First tests and controls

The retained five fixed high words admit factorizations satisfying
|L_23|<D/3. The first is the coast word (4,4,3,4,2), with
D/|L_23|=5077565/1867 for a selected factorization. Three use
43 coasts g_i=3+1_(a*i modulo 43<18), a=7,11,17. The fifth is
the exact 43-entry order in `evidence/coverage.py`. The last four
have total physical length 147, total exponent 233 and minimum
trial cofactor greater than 50. All rotations and repeated terminal
blocks of these fixed words are checked. These are first tests of
the selection supplier, not a theorem covering arbitrary words.

The evidence compares the modular method with direct gcds on small
repeated-block words. It retains denominator-5, -13, -47 and -59
clearings, the unit and repeated-word exception, the positive
3x-1 word (1,2), and the positive 5x+1 word (1,4). The algebra
preserves these cycles; an unproved global supplier cannot be
transferred to changed maps without additional justification.

The missing input is an unbounded selection or full intersection
theorem for arbitrary high mixed words. It is unknown here, and
the exact full gcd of one difficult control does not supply it.
