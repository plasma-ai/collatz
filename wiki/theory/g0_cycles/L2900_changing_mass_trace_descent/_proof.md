---
name: theory/g0_cycles/L2900_changing_mass_trace_descent/_proof
desc: "Normalized weight transport, integer denominator intersection and the mass-nine three-phase family."
tags: []
sources: []
created: 2026-10-26T06:06:41Z
updated: 2026-10-26T06:06:41Z
---

# theory/g0_cycles/L2900_changing_mass_trace_descent/_proof

***

Fix the notation of [[theory/g0_cycles/L2900_changing_mass_trace_descent/_index|L2900]].
All indices on the source are cyclic. Its rational states satisfy
2^e_i x_(i+1)=3x_i+1. The conductor is positive, so every state is positive.
Primitive words give distinct states: every rotation has odd numerator and
odd denominator, so e_i is the exact 2-adic valuation of 3x_i+1; repeating
a state would repeat the deterministic exponent orbit.

Let d>=2 divide both K and A, and write K=d t, A=d a. For cyclic i and
0<=j<d, define

    b_(i,j)=E_(i,jt)-j*a,
    m_i=min_j b_(i,j),          r_(i,j)=b_(i,j)-m_i,
    Q_i=sum_j 2^r_(i,j),       S_i=sum_j 2^r_(i,j)*x_(i+jt),
    alpha_i=e_i+m_(i+1)-m_i.

Here E_(i,l) is the sum of the next l exponents. These are normalized positive
weights on phases of the SAME source word.

### Return, clock and forcing

The complete d arcs have total d a. Therefore b_(i,d)=b_(i,0)=0 and

    b_(i+t,j)=b_(i,j+1)-b_(i,1),
    r_(i+t,j)=r_(i,j+1),

where j+1 is cyclic modulo d. Hence Q_(i+t)=Q_i and S_(i+t)=S_i.
The normalization also gives

    r_(i+1,j)=r_(i,j)+e_(i+jt)-alpha_i,
    alpha_i=min_j(r_(i,j)+e_(i+jt))>=1,
    sum_(i<t) alpha_i=a.

Multiplying each source equation by its weight gives the literal identity

    2^alpha_i S_(i+1)=3 S_i+Q_i.                 (T1)

Suppose the odd part of Q_i is a common integer c at every phase, so
Q_i=c*2^beta_i. Set

    Z_i=S_i/Q_i,
    v_i=alpha_i+beta_(i+1)-beta_i.

Then (T1) becomes

    2^v_i Z_(i+1)=3 Z_i+1.                    (T2)

It remains to justify that v_i is positive, not merely integral. With
lambda_(i,j)=2^r_(i,j)/Q_i, the weights are positive and sum to one, and

    2^v_i lambda_(i+1,j)=2^e_(i+jt) lambda_(i,j).

Summing over j gives

    2^v_i=sum_j lambda_(i,j) 2^e_(i+jt)>=2.

Thus v_i>=1. Periodicity of beta gives sum_(i<t)v_i=a, and the normalized
average has period t. Consequently Z is precisely the rational cycle of the
positive target word v with conductor D=2^a-3^t.

### Ordinary integrality and strict descent

For an ordinary integer source, Z_i has denominator dividing c*2^beta_i.
Its literal t-periodic word also gives denominator dividing the odd integer
D. Therefore

    den(Z_i) divides gcd(c,D).                 (T3)

If gcd(c,D)=1, every Z_i is an ordinary integer, and (T2) then gives oddness
and exact valuations. This is the point where an actual integer source is
used. Rational source identities alone do not give (T3).

If the source is nontrivial and positive, x_i>=3, so Z_i>=3 by convexity.
If its odd period is primitive K, the d supported source phases are distinct.
Thus every Z_i is strictly below max_j x_j. The target is nontrivial, has
primitive period at most t<K, and has strictly smaller largest odd value.
It contradicts either applicable minimal-countercycle choice.

This is a constructive specialization of the [[research/g0_cycles/synchronous_mixing/_index|positive synchronous
mixture consumer]]. The feature is the explicit source-based clock when the
normalizing mass is not constant. It is not a claim that arbitrary positive
mixtures exist. In particular the adjacent-exponent rigidity of the existing
synchronous-mixing argument remains valid.

For d=2 and nonzero half height, Q=1+2^|h| is odd. Keeping its odd part
constant forces |h| constant, recovering the scope of the old sum fold. For
d=3, distinct normalized power multisets can have masses differing by two.
For example (1,4,4) has mass 9, and (1,1,16) has mass 18. This allows a
genuine change of discrepancy shape without changing the literal unit forcing.

The denominator split for d>2 must not be treated as two independent coprime
tests. If R=(2^(da)-3^(dt))/(2^a-3^t), then

    gcd(D,R)=gcd(D,d),

because R is congruent to d*3^(t(d-1)) modulo D and 3 is a unit modulo D.
Unlike the half split, a shared odd factor is possible. The proof above uses
direct denominator intersection and never assumes independence of factors.

## A three-phase family beyond the small-discrepancy case

Let P and Q be any finite binary exponent strings (letters 1 or 2). Form

    B0=(3,P,7,Q),   B1=(1,P,7,Q),   B2=(5,P,1,Q),
    w=B0 B1 B2,
    t=2+len(P)+len(Q),   a=8+sum(P)+sum(Q).

Assume D=2^a-3^t>0. At the first cut the normalized exponents of the three
weights are (0,2,2). The first source letters are (3,1,5); normalized alpha
is 3 and the weight exponents become (0,0,4). They remain so through P.
At the next distinguished letters (7,7,1), normalized alpha is 5 and the
weight exponents become (2,2,0), the cyclic rotation of the initial row.
They remain so through Q.

The masses are respectively 9,18,9. Thus the target word is exactly

    v=(4,P,4,Q).                               (T4)

All coefficients have denominator supported on 2 and 3. Since 3 does not
divide D, (T3) makes the target integral on every integer source. Its values
are positive convex averages, so no nontrivial source can map to 1.
The letter 5 occurs exactly once in w, proving primitive period 3t. A
hypothetical integer realization therefore gives a genuine strict reduction
to a nontrivial target of primitive period at most t.

The same calculation permits H>=3, u>=H-1, v>=H+1 and blocks

    (u,P,v+H-2,Q),
    (u-H+2,P,v+H-2,Q),
    (u+2,P,v-H,Q).

Their trace target is (u+1,P,v-1,Q), and common odd mass is 1+2^(H-1).
The H=4 choice above makes that mass 9, automatically admissible for
multiplier three. For other heights the gcd condition remains an obligation.
There is no assertion of automatic coprimality at all heights.

The normalized three-weight shapes with odd mass 9 are exactly the two used
above, up to permutation. Write their exponents as (0,r,s), with r<=s. If
r>=1 the mass is odd, so 1+2^r+2^s=9 forces r=s=2. If r=0, s=0 or s=1
gives odd mass 3 or 1; for s>=2 the odd mass is 1+2^(s-1), which equals 9
exactly when s=4. This classifies the shapes, but supplies no theorem forcing
an arbitrary source to have one of them.

An exact large-minimum test uses P=(2,2,2,2,1,1,1), Q=(1,1,1,1,1,1,1,1).
Its primitive source has (K,A)=(51,81), hence gcd(K,A)=3, and the target
has (t,a)=(17,27). The source minimum is

    7732327239810733427526491 / 264157676153700583101605 > 29,

and the target minimum is 251999171/5077565. Both are nonintegral.
This fixture rules out explaining the construction solely by a source phase
below 1 or below 3. The source has maximum absolute discrepancy 4 at EACH
eligible proper shift, 17 and 34, so the max-discrepancy-two hypothesis of
the max-two criterion is unavailable. The fixture
does NOT instantiate the integer premise of the descent theorem.

The complete (9,15), order-three test has 3003 positive words: 180 primitive
constant-mass words, 18 primitive changing-mass words of constant odd part,
and six repeated constant-mass words. Of the primitive constant-mass words,
144 pass the coprimality test and 36 do not. The 18 changing-mass words have
odd mass 3. These are finite diagnostics, not a uniform coverage assertion;
the small-mass family is already within the older small-discrepancy scope.
The order-two (10,16) cell gives 230 primitive constant-mass words and 35
repeated ones, with no new varying-odd-mass coverage.

## Controls and limits

The same identities with multiplier p and forcing b give
2^v Z'=pZ+b and denominator intersection with 2^a-p^t. They do not
assert that every cycle has a suitable normalized trace. The exact evidence
replays the 3x-1 cycles through 5 and 17, negative 3x+1 cycles through
-1,-5,-17, the 5x+1 cycles through 13 and 17, and the trivial 3x+1 cycle.
Their repeated presentations return the original primitive rank, not a
strict descent below it. For 5x+1, mass 9 is not automatically coprime to
the target conductor; the multiplier-three unit argument is specific.
For 3x-1 and negative cycles, the nontrivial positive forcing-one domain
used in the minimum contradiction is absent.

If Q_i has varying odd part, its ratio cannot be absorbed by an integer
dyadic clock. If gcd(K,A)=1, there is no d>=2 to begin with. No source
coverage theorem is asserted for either complement.
