---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/rational_circle
title: Rational-circle norms with complete fixed-cut optimization
desc: Maximal-minor content bounds and binary strata give all-parameter fixed-cut optima; a lattice-volume guarantee leaves an explicit cofinal orientation gap.
tags: []
sources: []
created: 2026-10-30T08:10:47Z
updated: 2026-10-30T08:10:47Z
---

# Rational-circle norms with complete fixed-cut optimization

All deductions are author-recorded. The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/resonant_sources|fixed-S norm obstruction]] does not cover phases with varying denominator primes. The complete rational-circle family below has an exact optimizer at each fixed original cut; its cofinal H1 price remains open.

## Original source and integer consumer

Fix one original ordinary positive integer C=x0+1. At a complete even
block of length r, after L odd steps and E earlier even steps, put
T=L+E, y=x_before+1, z=2^r, and retain the entire previous real deposit
sum a. The current complete deposit is b=2^T(z-1)/3^L, and

    C+a = 2^T y/3^L.

Let D=3^h be the joint least denominator of a,b, A=Da, B=Db. For an
ordinary block, y is odd and x_after=x_before/z is odd. In particular

    K=v2(C+a+b)-T=r+v2(x_after+1)>=2,
    v2(C+a-b)=T+1.

For a primitive degree-d integer polynomial J with J(C)!=0, set

    g(J)=(v2(J(C))-log2 ||J||_1)/d <= log2 C.

The last inequality uses the nonzero ordinary integer J(C). None of
the finite tests below supplies an H1 orbit or changes C mid-proof.

## Exact local content and source order

The fixed-place theorem does not cover rational unit-circle weights with
varying prime support. Put delta=sqrt(-11), and take coprime positive
integers p,q. The phase (p+q delta)/(p-q delta) has complex modulus one.
For one complete block its fully cleared norm is

    H_(p,q)(X)=p^2(DX+A+B)^2+11q^2(DX+A-B)^2,
    A=Da, B=Db, D=3^h.                                (7)

Its leading coefficient is D^2 Q, Q=p^2+11q^2, rather than a pure
power of three. Thus its complete coefficient content can contain new
primes and the six-term fixed-S proof cannot simply be reused. This is
a genuine change of constructor, though (7) is a subfamily of the
already held complete positive-prefix quadratic representation, not a
new whole-target reduction.

The new factors have an exact price. For every prime ell outside
{2,3,11},

    v_ell(content H)=min(v_ell Q,v_ell B).              (8)

Indeed ell-divisibility of the leading coefficient requires ell|Q.
Then p,q are units at ell and tau=p^2-11q^2 is a unit. The coefficients
are Q(A^2+B^2)+2tau AB, 2D(QA+tau B), D^2Q. All are divisible by
ell^min(vQ,vB); if vB<vQ the linear coefficient has exactly that
valuation, and otherwise the leading coefficient supplies the ceiling.
Since B=D*2^T(2^r-1)/3^L, every such extra content factor divides the
literal carry 2^r-1. They are not free phase denominator cancellations.
At eleven, the content valuation is exactly 1 when 11 divides p and
zero otherwise. At two it is exactly 2 when p,q are both odd and zero
otherwise. The complete ternary valuation is the minimum of the
valuations of the three displayed coefficients, with every original
prefix term retained.

Write K=v2(C+a+b)-T and put a2=v2(p),b2=v2(q). At the actual source
the exact primitive binary order is

    2T+2min(K+a2,1+b2)
      +2*1_(K+a2=1+b2)-2*1_(p,q both odd).             (9)

Off a tie the least term gives the order. At a tie the normalized odd
squares sum to 1+11=4 modulo eight, so the extra order is exactly two.
This pays increasing binary closeness by the actual p,q coefficient
sizes. Formula (8), the full ternary minimum and the coefficient norm
are the remaining simultaneous price, not a modulus-solvability claim.

The complete finite first test scans 23,890 forms at the seven stated
ordinary sources, including a binary ladder through the tied K scale,
and checks 95,561 exact obligations. At C=8, block1, p=3,q=4 it gives
the primitive coefficients (4288,-7728,4995), source order18, and gain
approximately 1.9729. The C28 resonance is reproduced by p=5,q=1, with the same
primitive polynomial as above. These are finite improvements only.
The new-prime controls retain content15 at x0=48,p=1,q=2 and content177
at x0=3*2^58,p=1,q=4; the latter really retains the new factor59 but
has gain -55. Their different seeds are controls, never one H1 orbit.

## Complete optimization at a fixed cut

For coprime positive p,q, retain the whole positive polynomial

    H=p^2(DX+A+B)^2+11q^2(DX+A-B)^2,
    c=content(H), J=H/c.

The positivity and distinct roots of the two squares give J(C)>0.
The axes p=0 or q=0 are separate rational-square families, not included
in this strict positive-parameter optimization.

### Full content cap

Write s=A+B, t=A-B. The two coefficient columns are

    (s^2,2Ds,D^2), (11t^2,22Dt,11D^2).

Their three maximal minors, up to signs, are

    44D^3B, 44D^2AB, 44DB(A^2-B^2).

Since gcd(p^2,q^2)=1, the common coefficient divisor c divides every
minor: the adjugate equations give divisibility of a minor times p^2
and of that same minor times q^2, and Bezout removes the two factors.
Consequently the COMPLETE content satisfies

    c | M = 44DB gcd(D^2,DA,A^2-B^2).

Let M_odd be the odd part of M. This cap includes the entire ternary
content, the exceptional prime 11 and every varying denominator prime.
It does not assume the congruence classes are uniformly spaced.

### Exact binary strata and coefficient height

For b2=v2(q), the raw source order nu=v2(H(C)) is

    2T+2+2b2,  if b2<K-1;
    2T+2K+2,   if b2=K-1;
    2T+2K,     if b2>=K.

If q is even, p is odd. If q is odd, the second square determines the
minimum regardless of the parity of p. In the tied case, the sum of
two odd squares with coefficients 1 and 11 has valuation exactly two,
as reduction modulo 16 proves. Thus no high-parameter binary resonance
is omitted by the finite list of strata.

The exact raw coefficient norm is

    Ht=max{(D+s)^2p^2+11(D+t)^2q^2,
           (-D+s)^2p^2+11(-D+t)^2q^2}.

Indeed constant and leading coefficients are nonnegative, and the
absolute middle coefficient selects H(1) or H(-1). Binary content
cancels exactly from the ratio giving primitive gain:

    R=2^(2g(J))=2^nu oddpart(c)/Ht.

For ANY known feasible R0>0, every possible improvement in one stratum
therefore lies in the finite intersection of ellipses

    Ht <= 2^nu M_odd/R0.

This proves an exact terminating optimization of all coprime positive
p,q at a fixed cut. A better feasible value can shrink later bounds;
an already excluded point cannot become an improvement. The initial
small feasible pool is only a bound initializer, not the search space.

The exact optimizer gives:

| C, block | Maximizer p,q | Primitive coefficients, constant first | R | g |
| --- | --- | --- | --- | --- |
| 8,1 | 15,4 | 5696,3184,3609 | 262144/12489 | 2.195814828 |
| 28,3 | 5,1 | 2925200,7380360,4782969 | 67108864/15088529 | 1.076525587 |
| 49,0 | 11,32 | 15525,-2026,69 | 4096/4405 | -0.052463 |

The displayed gains are approximate; the ratios and coefficients are exact.
These are global fixed-cut optima in the stated circle family. The
C8 witness improves the earlier p=3,q=4 example. The C28 unit-phase
resonance is globally optimal in this larger rational-circle family
at this cut. Neither statement is an all-cut bound. The script checks
11116 explicit obligations, with 72,8827,6 primitive pairs inside the
certified improving ellipses after initialization.

## The lattice-volume guarantee and its exact limitation

Let rho^2=-11 modulo D, choose either ternary root, and keep the whole
rank-two lattice

    q=0 mod 2^(K-1),  s p-rho t q=0 mod D.

At least one of s,t is a ternary unit if D>1, because D is the joint
least denominator and 2 is a ternary unit. The lattice index is exactly
Delta=2^(K-1)D. Its points have c divisible by D and raw source order
at least 2T+2K. These assertions still hold for nonprimitive p,q.

Put U=D+|s| and V=D+|t|. The whole raw coefficient norm is at most

    U^2 p^2+11V^2 q^2.

The symmetric rectangle with p-radius P and q-radius Q has area 4PQ.
For PQ>Delta, the elementary lattice-volume theorem supplies a
nonzero lattice point. One proof translates its half-sized rectangle
into a fundamental parallelogram: when its area exceeds Delta, two
points have the same lattice class, and their difference lies in the
original rectangle. Optimize at UP=sqrt(11)VQ and let PQ decrease to
Delta. Discreteness gives a nonzero vector with

    U^2p^2+11V^2q^2 <= 2sqrt(11)UV Delta.

The vector can be on an axis. Its original source value is still
positive since C+a+b>0 and C+a-b>0 at an actual nonterminal block.
The resulting primitive polynomial satisfies

    R >= 2^(2T+K)/(sqrt(11)UV),
    g >= g_vol
      = T+K/2-h log2(3)
        -log2(sqrt(11)(1+a+b)(1+|a-b|))/2.

This is a legitimate lower bound on at least one complete primitive
form. It supplies no lower bound on a nonaxis vector separately.

Its guaranteed expression has the wrong late scale. Set

    q0=min(L,v3(y),v3(z-1)), so h=L-q0.

The cap by L is necessary when the whole joint denominator is one.
From the source identity,

    T-h log2(3)=log2(C+a)-log2(y)+q0 log2(3).

Elementary lifting gives 3^q0<=3r. Also 2^K<=z(x_after+1)<2y, and
r<log2(y). On a divergent ordinary source, C+a stays bounded by the
held real summability result. Therefore the guaranteed EXPRESSION
obeys

    g_vol <= -log2(y)/2+log2 log2(y)+O_C(1) -> -infinity.

This is NOT an upper bound on the actual optimum. It rules out closing
the supplier with this volume guarantee alone. A sharper estimate
must use the actual lattice orientation, excess source precision or
full content beyond the generic congruence. Seven exact weighted
Gauss reductions verify every lattice and price identity. The C49
test selects the rational square (X+15)^2, whose gain 2 exceeds the
strict circle-family optimum; the axis qualification matters.


## Remaining whole-target price and verification record

An H1 supplier from this family would need cofinal fixed-source optima
with unbounded gain. The complete fixed-cut optimizer can test that
assertion at any specified finite cut, but supplies no asymptotic rate.
The lattice-volume expression tending to minus infinity is a failure
of that lower guarantee, not a ceiling on the actual optimum. The
missing estimate must use original ternary orientation, excess source
precision or complete content beyond the generic congruence.

All displayed algebra and the finite-exclusion argument are author-recorded.
The finite checks retain every coefficient, original value and content;
they do not establish an actual H1 source or independent standing.
The fixed positive C is required in the integer consumer. No real or
2-adic limiting family of different seeds replaces it. The source-seven
guard remains zero at seven; repeated signed cycles do not meet the
divergent-source summability premise. The multiplier-five map has
different denominators and is not excluded by these formulas.

[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/evidence/_index|The shared evidence entry point]] runs the local-content scan, complete optimizer and full congruence-lattice controls.
