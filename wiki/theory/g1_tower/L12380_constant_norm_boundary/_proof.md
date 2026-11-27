---
name: theory/g1_tower/L12380_constant_norm_boundary/_proof
desc: A one-direction plateau and an independent contact of constant norm.
tags: []
sources: []
created: 2026-10-29T15:06:18Z
updated: 2026-10-29T15:06:18Z
---

# theory/g1_tower/L12380_constant_norm_boundary/_proof

***

## Complete source and plateau

The source is the complete literal coefficient polynomial of the parity word

    E O^d (E O E E) O^(d+2) (E O O E O E E) O^(d+4) E E O.

Here E denotes one even shortcut step and O one odd shortcut step. The
nonzero source letters are 1 at index 0; 2 and 12 at d,d+1; 16,32,192
at 2d+3,2d+5,2d+6; and 768 at 3d+10. They follow directly from
c_j=2^E_j(2^r_j-1). Each finite parity word can be checked on its retained
positive realizer. Varying d varies that integer; it does not produce H1.

Direct multiplication gives

    qF_d-r=z^(3d)(768a z^10-2b^2)-768b z^(4d+10).

Its exact order is m=3d+6, with leading coefficient -128. Also
r-q=2a^2 z^d, q(0)=1, and B is congruent to 1 modulo a. Hence q,r
are coprime over Q[z]. If U=(U_Q,U_R) is any grade-n contact, then

    qU_R-rU_Q=U_Q(qF_d-r)-q(U_Q F_d-U_R)

has order at least m and degree at most d+6+n. When n<2d this forces
it to vanish. Coprimality gives U=h(q,r) for a rational polynomial h.
Since q(0)=1 and hq is integral, coefficient induction shows that h is
integral. Contact requires ord_z h>=5. Because both q,r have degree
d+6 and R has degree strictly below n, writing h=z^5 h1 gives

    deg h1<=n-d-12.

This proves the full lattice formula, including its zero cases. Every
nonzero specialization in this band has the same primitive image direction.
A complete original-prefix map preserves that property. Rank gained by
monomial padding therefore supplies no second direction.

## Explicit independent contact

Let K,h,P,Q,R be as in the statement. The identity

    a(1-16z^(d+5))=q+8z^(d+3)

implies, after squaring and substituting r=q+2a^2 z^d,

    rP-128z^(3d+6)=q[P+2z^d q+32z^(2d+3)].

Adding h(q,r) preserves the cross, proving qR-rQ=-128z^(3d+6).
Polynomial division 32z^13=BL+remainder with degree below 3 shows
that the high terms cancel for K=L+1/72. The finite polynomial
certificate below gives deg Q=2d and deg R<2d.

At the low end,

    Q=1-4z^2-24z^3+18z^4 modulo z^5,
    (768a z^10-2b^2)/z^6=-128(B^2-6az^4).

The product of the latter expression and this Q jet is -128 modulo z^5.
Using the monomial cross gives

    q(QF_d-R)=Q(qF_d-r)+128z^(3d+6)=0 modulo z^(3d+11).

Since q(0)=1, QF_d-R has full contact through N. This checks all rows,
including those from the short stretches and the last complete even block.

The full rational clearing is H=2^7*3^11=22674816. The coefficients of
HK in increasing order are

    [343261,-55194,73908,-229608,514512,-427680,
     1726272,-5318784,1679616,-10077696,60466176].

Thus H(Q,R) is integral. Its Q constant coefficient is H and its
coefficient at d-6 is 343261. These are coprime, proving primitivity
for every d>=13. The monomial cross is nonzero at 2/3, so this pair
crosses the first possible independent grade 2d.

## Finite polynomial norm certificate

Put h0=-4z^2+18z^4 and define

    A0=1+a h0,
    MQ=aK-z^6 b h0-32z^11,
    MR=aK+z^6[(2a^2-b)h0-32z^5+2a],
    TQ=256z^16-bK,
    TR=(2a^2-b)K+256z^16-2b z^6+32z^9.

Expanding the construction gives the exact identities

    Q=A0+z^(d-6)MQ+z^(2d-6)TQ,
    R=A0+z^(d-6)MR+z^(2d-6)TR.

The degrees of A0,MQ,MR,TQ,TR are 5,16,16,6,5; the leading coefficient
of TQ is -4/3. This proves the stated actual grades. The six integral
cluster norms for H(A0,MQ,TQ,A0,MR,TR), obtained by summing their
explicit coefficients, are

    3514596480, 56638793737, 39504168,
    3514596480, 104208878089, 50161478.

For d>=17 the three supports in each component are disjoint. Their sum
is therefore exactly 167966530432, independent of d. The coefficient
arrays of these fixed polynomials are retained and checked by exact
rational arithmetic. This finite certificate, not extrapolation from
a list of d values, proves the uniform norm.

## Guaranteed-price limitation

For an image (A,B)=3^n(Q(2/3),R(2/3)), its complete content is gcd(A,B).
The primitive bit-height is the bit length of (|A|+|B|)/gcd(A,B).
Guaranteed bit-margin means the common orbit valuation floor minus the
binary valuation of that gcd and this height. Actual values may have
additional direction-specific binary precision.

At n=2d the new pair has the cleared cross

    -H*2^(3d+13)*3^(d-6)

with (q,r) padded to the same grade. Its image content therefore has no
prime factors other than 2 and 3. A fixed original prefix with a odd
steps, E even steps and H_head=3^a P_head(2/3) acts by

    (A,B) -> (3^a A,H_head A+2^(a+E)B).

This integer matrix has determinant 3^a 2^(a+E), so it introduces no
other content prime. The same argument applies to the transformed cross.

The low cluster has A0(2/3)=89/9, so it gives a nonzero constant vector.
In the cleared image it is multiplied by 3^(2d); all other clusters
acquire growing powers of 2. Thus the minimal binary image valuation
is eventually constant after any fixed prefix. Conversely the high
cluster is multiplied by 2^(2d-6) times the fixed vector
3^6 H(TQ(2/3),TR(2/3)), while all lower clusters acquire growing powers
of 3. That high vector is nonzero: the fixed arrays give
TQ(2/3)=-15877601/86093442 and TR(2/3)=1671018539/2754990144. The fixed prefix map
is invertible over Q. Hence the minimal ternary image valuation is also
eventually constant. Complete content is eventually constant.

The real image divided by 3^(2d) tends to the nonzero low-cluster vector
and its fixed prefix transform. Its primitive bit-height is consequently
2d log2(3)+O(1). Using [[theory/g1_tower/L12378_literal_orbit_floor/_index|the integral
orbit floor]], at the cut N-n=d+11 the local even count E' is 4 for
all d>=13, so the full original guaranteed floor is

    a+E+N+E'_(N-n)=3d+a+E+15.

Subtracting the content and height proves the negative leading price
(3-2log2(3))d+O(1), since 9>8. This disproves automatic payment by
this explicit construction at its guaranteed precision. It is not a
lower bound for all selections or for their possible extra actual values.

The algebra is compatible with signed specialization and with multiplier
five; it does not exclude their cycle roots. The corresponding formal
leading coefficient 3-2log2(5) is also negative. No prescribed native
initial pair has been proved to acquire this output cheaply.
