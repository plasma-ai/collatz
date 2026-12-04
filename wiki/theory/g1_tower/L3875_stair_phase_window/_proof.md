---
name: theory/g1_tower/L3875_stair_phase_window/_proof
desc: Formal determinant nonvanishing, complete stair connectors, and an explicit weighted-volume sufficient bound.
tags: []
sources: []
created: 2026-10-28T18:35:00Z
updated: 2026-10-28T18:35:00Z
---

# theory/g1_tower/L3875_stair_phase_window/_proof

***

## Formal nonvanishing

Put e(s)=floor(s^2/4), t=2/q and F(X)=sum_(s>=0)t^e(s)X^s.
The coefficient identity e(s)=e(s-2)+s-1 for s>=2 proves, formally,

    F(X)=1+X+tX^2 F(tX).

Write R=QF-P and N=m+r. Then

    W=Q(X)[(1+X)Q(tX)+tX^2P(tX)]-P(X)Q(tX)
     =R(X)Q(tX)-tX^2 Q(X)R(tX).

Thus W is divisible by X^N. Its degree is at most m+n+1: the first product
has degree at most 2n+1, and m>=n; the other products meet the same bound.

If W were identically zero, the rational function f=P/Q would satisfy
f(X)=1+X+tX^2 f(tX). A nonzero finite pole beta of f would force a pole
at beta/t, then beta/t^2, and so on, impossible for a rational function
because 0<t<1. A pole at zero is also impossible: multiplication by X^2
strictly lowers its pole order on the right. Hence f would be a polynomial.
Its highest degree cannot equal the degree, two larger, contributed by
tX^2 f(tX). The zero polynomial also fails the equation. This contradiction
proves W!=0.

Therefore W/X^N has degree at most n-r+1. Its values at the J=n-r+2
distinct positive points z,tz,...,t^(J-1)z cannot all vanish.

## Complete rows and the original-source connector

Fix h>=1 and sigma in {-1,1}. Suppose the finite path has positive odd banks
u_i and the complete unit-gap rows

    q^(d_i)u_i+sigma=2^(1+d_(i+1))u_(i+1),
    d_i=h+floor(i/2).

These are affine identities, not a claim that arbitrary banks realize the
required shortcut charts. Multiplier-five applications additionally retain
2^(d_i)u_i=1 modulo 3. The finite evidence constructs and checks that chart.

For k rows let K_k=e(k)+(h+1)k and
P_k=kh+e(k)-floor(k/2). Expanding every row without omitting any toll gives

    q^h u_0+sigma F_k(z)=2^K_k q^(h-P_k)u_k,
    z=2t^h,  F_k(X)=sum_(s<k)t^e(s)X^s.

For j>=0 put

    z_j=t^j z,
    S_j=F_(2j)(z),
    T_j=t^(j^2)z^(2j).

The elementary identity e(2j+i)=j^2+ji+e(i) implies

    F_(2j+N)(z)=S_j+T_j F_N(z_j),
    q^h u_0+sigma S_j=T_j q^(h+j)u_(2j).

Consequently the local polynomial form, multiplied by its full connector,
is the following form on the same original bank:

    L_j=a_j u_0+b_j,
    a_j=q^h Q(z_j),
    b_j=sigma[S_j Q(z_j)+T_j P(z_j)],
    L_j=E_j-R_j,
    E_j=T_j Q(z_j) 2^(K_(2j+N)-K_(2j))
                    q^(h+j-(P_(2j+N)-P_(2j))) u_(2j+N),
    R_j=sigma T_j[Q(z_j)F_N(z_j)-P(z_j)].

Neither residual nor endpoint is discarded. At j=1 the connector is equivalently

    q^(2h)u_0+sigma(q^h+2^(h+1))=2^(2h+3)u_2.

The binary valuation of E_j, when nonzero, is K_(2j+N)+v2(Q(z_j)),
because all banks and powers of q are odd. The connector retains the original
toll labels: multiplying the i-th local toll by T_j converts its exponent to
e(2j+i) and its power to z^(2j+i). These algebraic tags can overlap. They do
not themselves supply disjoint intervals or injective ranks in a source
capacity argument.

Since S_(j+1)=S_j+T_j(1+z_j) and T_(j+1)=T_j t z_j^2,

    a_j b_(j+1)-a_(j+1)b_j=sigma q^h T_j W(z_j).

The prefactor is nonzero. Some adjacent pair in j=0,...,J-1 thus has nonzero
determinant. For any fixed u_0 its two forms cannot both vanish.

## Fully paid integer comparison

For each nonzero rational coefficient pair (a_j,b_j), clear its coefficient
denominators with D_j and divide the full positive gcd g_j of the resulting
integer pair. Set

    A_j=D_j a_j/g_j,  B_j=D_j b_j/g_j,
    V_j=min(v2(E_j),v2(R_j))+v2(D_j)-v2(g_j),
    M_j=max(|A_j|,|B_j|),

where v2(0)=infinity. The pair has at least one finite endpoint or residual
valuation on an actual source. Both contributions imply
v2(A_j u_0+B_j)>=V_j. Distinct endpoint and residual valuations give equality
and nonvanishing; the determinant window gives nonvanishing without that
inequality. For a nonzero form at a positive integer source,

    2^V_j <= |A_j u_0+B_j| <= M_j(u_0+1).

These are the same primitive coefficients on both sides. A fixed positive
integer u_0 supplies a fixed ordinary-size bound; a 2-adic integer has no such
bound. Separate finite words with growing sources cannot replace this step.

## A sufficient bound on the entire window

Take any integral basis of a nonzero lattice of rational polynomials Q satisfying
the middle cancellations; P is the associated low part. Evaluate every basis
vector into all J+1 pairs (a_j,b_j). Let D clear these coefficients' denominators.
For phase j let G_j be the positive common gcd of all entries of its two
columns. If those columns are zero, set G_j=1. The normalized integer image has
entries D(a_j,b_j)/G_j.

Choose a valid common lower valuation nu_j for all its integer combinations,
by taking the minimum over basis vectors of

    min(v2(E_j),v2(R_j))+v2(D)-v2(G_j).

Ignore infinite entries; if all are infinite, any finite nu_j is valid. This
minimum is valid for every integer combination by the valuation inequality.
Put nu_max=max_j nu_j. Multiply both coordinates at phase j by
2^(nu_max-nu_j), and call the resulting integer basis matrix B. Its row rank
d is full: a nonzero kernel polynomial cannot have all evaluated pairs zero,
by the determinant-window proof above. Thus det(B B^T)>0.

For a nonzero lattice vector of weighted coordinate maximum H, every nonzero
normalized phase pair has height at most H*2^(nu_j-nu_max) and valuation at
least nu_j. Dividing by any additional full pair gcd improves the gain by
log2(g)-v2(g)>=0. Thus every such primitive pair satisfies

    V_j-log2 M_j >= nu_max-log2 H.

For completeness, a rank-d Euclidean lattice with covolume Delta has a nonzero
vector of length at most sqrt(d)*Delta^(1/d). In orthonormal coordinates of
its span, a cube of side L>Delta^(1/d) has volume greater than a fundamental
domain. The sum of the volumes of its translates intersecting that domain
exceeds the domain's volume, so two points in the cube differ by a nonzero
lattice vector. Their distance is at most sqrt(d)*L. Let L decrease to
Delta^(1/d); discreteness gives the non-strict limiting bound.
Here Delta=sqrt(det(B B^T)), so some nonzero image vector has

    H <= sqrt(d)*det(B B^T)^(1/(2d)).

For that vector, at least one phase form is nonzero on u_0, and its gain is
at least

    Gamma=nu_max-(log2 d)/2-log2(det(B B^T))/(2d).

An integer lower certificate L<Gamma can be checked without floating point by

    d^d det(B B^T) < 2^(2d(nu_max-L)).

This is a sufficient estimate. Its negativity neither proves a lower bound on
the best possible height nor excludes a cheaper pair outside the determinant-zero
set. The evidence distinguishes this uniform-window bound from selected
finite pairs with larger gains.

## Verification scope and controls

The proof covers q=3 or 5 and either sign whenever the complete rows exist.
The elementary formal algebra does not distinguish the Collatz controls.
Only an additional quantitative source-price theorem could do so. The finite
suite checks q=3 with both signs and q=5 with positive toll, including its
source chart, full connectors, endpoint and residual factors, and Delta(7)=0.
No general H1 supplier, sign-specific contradiction or whole-pillar theorem
is claimed.
