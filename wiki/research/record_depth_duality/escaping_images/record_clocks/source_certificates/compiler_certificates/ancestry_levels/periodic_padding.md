---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/ancestry_levels/periodic_padding
desc: "A finite exceptional-vertex reduction bounds all native ancestry floors on specified periodic prefixes with fixed tails, without a varying-period conclusion."
tags: []
sources: []
created: 2026-10-29T01:35:00Z
updated: 2026-10-29T04:17:37Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/ancestry_levels/periodic_padding

***

The E_9 pump uses long zero prefixes, which do not occur on the no-triples
language. One possible repair replaces those prefixes by P^N, where P
cyclically avoids 000 and 111, followed by a fixed suffix S. The theorem
here obstructs that repair in the endpoint-ancestry class for the exact
periods below. It does not govern growing suffixes, varying periods or
full native compiler outputs.

## A finite reduction for faster negative cycles

Let P have length l and native fixed point
z*=-B_P/(9^l-8^l), reduced odd denominator D. Here D is prime to 6.
At a negative rational y=-m/D, native iteration is the integer map

    S_D(m)=m/2 if m is even,       (3m-D)/2 if m is odd.

Exact denominator D means gcd(m,D)=1. Put lambda=sqrt(9/8). At a
positive odd vertex whose successor is positive, define
f_D(m)=3m/(3m-D). A positive cycle with H odd steps and n native steps
has product f_D=3^H/2^n. It is faster than the E_9 input precisely when
3H>2n, equivalently its product exceeds lambda^H.

Such a cycle must contain an exceptional odd vertex with f_D(m)>lambda:

    gcd(m,D)=1,        D/3<m<6D,
    8m^2>(3m-D)^2.                                      (1)

The sharper upper endpoint is (3+2sqrt(2))D<6D, so (1) is a finite
exact set. Follow every such vertex until it exits the positive half-line,
reaches an already classified path, or repeats. If all searches complete,
this classifies every possible faster cycle. A cap is an unresolved
classification, never a proof of absence.

The retained exact computations all complete:

| P | Fixed point z* | D | Exceptional starts | Classified vertices | Cycle clocks (H,n) |
| --- | --- | ---: | ---: | ---: | --- |
| 01 | -101/17 | 17 | 44 | 132 | two (4,6) |
| 001, 011 | -1213/217, -1357/217 | 217 | 495 | 1278 | eight (6,9), one (36,54) |
| 0011 | -853/145 | 145 | 308 | 797 | (8,12), (32,48) |
| 01011 | -160477/26281 | 26281 | 70338 | 184063 | (10m,15m), m=1,...,5 |
| 001011 | -1579061/269297 | 269297 | 569731 | 1491857 | (12m,18m), m=1,...,5 |

There are no faster cycles in these exact reduced lattices. For example,
the complete D=17 cycles are

    65,89,125,179,260,130;
    73,101,143,206,103,146.

The D=1 control retains the faster fixed cycle m=1, so this reduction
does not exclude the zero-prefix pump.

## Uniform path credit at each classified denominator

For any one of these D there is C_D<infinity such that every positive
S_D path with H odd steps has

    product f_D <= C_D lambda^H.                         (2)

Remove complete cycles from a finite path. Every removed cycle containing
an exceptional vertex is among the classified cycles and has product at
most lambda to its odd count. A cycle containing no exceptional vertex
satisfies that inequality step by step. In the remaining simple path each
exceptional vertex appears at most once. The product of f_D over all
exceptional vertices is a valid finite C_D. This proves (2) without
assuming convergence of all S_D orbits.

## Fixed-tail ancestry floors are bounded

Fix one listed P and any finite S. All whole-cylinder native ancestry
floors on P^N S are bounded uniformly in N and in output history length.
The bound may depend on P and S.

Let g*=(z*+5)/2. It is the normalized fixed point for P and has exact
odd denominator D. The first N|P| input symbols put every representative
g_r of the full original cylinder in the same 2-adic class as g* modulo
8^(N|P|). The comparison endpoint at g* is A_S(z*), independent of N.

At any inverse stage with j<=2t odd steps, t=N|P|+|S|, the coefficient
of the source is 2*3^(2t-j)2^(ell-3t). Integrality at g_r and the above
2-adic congruence imply that the value at g* has dyadic denominator
exponent bounded by 3|S|, independently of N. Its exact odd denominator
is D: the coefficient has only factors 2 and 3, both prime to D, and
the remaining constants have no factor D in their denominators.

Each inverse step at a nonintegral dyadic part decreases that exponent.
Within a bounded number of steps the inverse therefore reaches one of
finitely many endpoints in the exact odd lattice with denominator D.
All subsequent inverse steps preserve this reduced denominator. Histories
ending before that time form a finite exceptional set.

For any fixed nonzero endpoint z in that odd lattice, a literal native
path from ancestor a to z, with H odd steps and multiplier L=3^H/2^n,
satisfies

    L <= C_z lambda^H/(1+|a|).                          (3)

If the path stays negative, telescope the identity
m_next/m=(3/2)/f_D(m) at odd steps and 1/2 at even steps, and apply
(2). The fixed denominator gives |a|>=1/D. If the path stays positive,
its nonnegative affine offset gives La<=z, again with a>=1/D.
If it crosses from negative to positive, its last negative numerator
satisfies 1<=m<D/3 and its first positive value is at least 1/D.
The negative and positive estimates combine, with constants depending
only on D and z. There can be no return from positive to negative.
Zero cannot occur at these D>1 with exact denominator. The finite dyadic
suffix changes only the constant in (3).

An original-source certificate can now be written

    F(g)=u(g-g*)+a,       u=2(9/8)^t/L,       H<=2t.

Since lambda^(2t)=(9/8)^t, (3) gives u>=c_(P,S)(1+|a|). Its positivity
floor is therefore

    g*+(1-a)/u <= g*+1/c_(P,S).

This is the claimed uniform bound. It is a certificate-class obstruction,
not an integer-source exclusion and not an estimate uniform in D or S.

## The constant-one period and further exact lattices

For every fixed suffix S, the same fixed-tail conclusion holds on 1^N S.
Its input pole is -7 and A_S(-7)<=-7. The source congruence bounds the
initial dyadic inverse segment by 3|S|, after which a negative integer
is reached. The inverse cannot reach -1: every forward native affine
word from -1 stays at least -1. At denominator one the exceptional odd
vertices are 1,3,5. Their paths are the fast fixed cycle 1, the transient
3,4,2,1, and the density-2/3 cycle 5,7,10. A path ending at a negative
integer at most -2 cannot traverse the fast cycle. Removing complete
cycles therefore bounds its exceptional credit. The proof of (3) and
the original-source floor bound applies with a constant depending on S.
This is not a growing-suffix theorem.

Four additional exact reduced lattices have complete classifications:

| D | Classified vertices | Cycle clocks (H,n) |
| ---: | ---: | --- |
| 2465 | 12915 | (8,12), (16,24), (48,72) |
| 10657 | 76633 | (16,24), (32,48) |
| 15841 | 93082 | (12,18), (24,36), (36,54) |
| 181169 | 1228757 | (16,24), (32,48), (48,72) |

Every exceptional orbit is resolved and none has a faster cycle. Hence
the fixed-tail theorem also applies to input periods with any of these
exact denominators. The bound is not uniform in the denominator.

An arithmetic filter gives a complementary finite test. The 66 primitive
cyclic no-000 input periods through length nine, up to rotation, have
seventeen reduced denominators D. A native cycle with H odds in n steps
on the same lattice requires D dividing 3^H-2^n. Among n<=32 and 3H>2n,
the only compatible D>1 are 17,145,217, already classified above without
faster cycles. The D=1 control remains; its no-000 input is constant 1,
whose bridge to the fast pole is impossible by the half-line invariant.
This rules out the proposed cycle mechanism in these joint finite ranges,
without an all-period or nonperiodic conclusion.

## A reverse bridge test and its exact scope

A complementary construction starts with a faster native rational cycle
and asks for an avoiding E_9 period on the same exact denominator.
Every negative E_9 cycle y=-m/D lies in 5D<=m<=7D: outside that interval
both allowed maps move strictly farther away. Inside it, at most one
epsilon in {0,1} makes (9m-(5+2epsilon)D)/8 an integer, since D is odd.
Thus all E_9 cycles at fixed D admit a complete finite classification
on this interval, retaining gcd(m,D)=1.

Enumerating primitive native words of length at most twelve, up to
rotation, with 3H>2n gives 79 literally replayed negative rational cycles
and 21 reduced denominators. Complete E_9 classification at those
denominators has an intersection only at D=1, where the input codes are
constant 0 and constant 1. Neither avoids triples. This refutes this
bridge within that native-length range only. Longer cycles and
nonperiodic mechanisms remain open.

The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/ancestry_levels/evidence/_index|executable reduction]]
recomputes every exceptional start, cycle and denominator intersection.
Its termination at the specified D supports the theorem through
the finite reduction, rather than an extrapolation from cycle samples.
