---
name: theory/g1_tower/L3354_critical_density_h1_sources/_proof
desc: Explicit stage estimates prove tending present-dominated depths, one all-time real bank, bounded but subexponentially decaying source, positive family entropy and the single-row projection boundary.
tags: []
sources: []
created: 2026-10-27T10:40:00Z
updated: 2026-10-27T10:40:00Z
---

# theory/g1_tower/L3354_critical_density_h1_sources/_proof

***

Let alpha=log2(3) and delta=alpha-1. Integer comparisons give

    3^12>2^19, 3^5<2^8, hence 7/12<delta<3/5.          (1)

For a binary word, d_t is the number of consecutive ones beginning
at t, s_t the number of ones strictly before t, and B_t=3d_t-2t.
A time is present-dominated if B_t is the maximum of all B_u, u>=t.
Here H1 means that these maxima exist and that d_t tends to infinity
along present-dominated times. We prove this stronger condition, not
only the existence of arbitrarily long runs.

## Construction and positive even gaps

At stage q=20,21,... take q blocks 100 or 110, with h_q<=floor(q/2)
of type 110, followed by 1^(3q)0^E_q. Define

    M_q=sum_(j=20..q)(4j+h_j),
    J_q=floor(delta M_q)-5(q-19), M_19=J_19=0,
    E_q=J_q-J_(q-1)-(2q-h_q).

The blocks have q+h_q ones and 2q-h_q zeroes, so M_q and J_q
are exactly the total counts at the stage endpoint if E_q is
positive. The floor error in a difference has magnitude less than
one. Using (1) and 0<=h_q<=q/2 gives

    E_q>q/3-6>=2/3,
    E_q<6q/5-4.                                      (2)

Thus every gap is a positive integer. Exact generation uses
floor(delta M)=bit_length(3^M)-1-M, without rounded logarithms.

## Tending H1

Let r_q be the start of the long run of depth 3q. Its anchor score
is B_q=9q-2r_q, and

    r_(q+1)-r_q=6q+3+E_q,
    B_(q+1)-B_q=3-12q-2E_q<0.                        (3)

In particular these scores tend to minus infinity. Between the end
of this long run and the next anchor, all depths are at most two.
The next anchor exceeds every such score: its excess is at least

    9(q+1)-2(E_q+3(q+1))-6
      =3q-2E_q-3>3q/5+5>0.                          (4)

Within the long run the score decreases by five per step. All
future maxima are consequently attained, and every anchor is
present-dominated. A present-dominated time r_q+l in that run must
have score at least B_(q+1). By (3), its remaining depth satisfies

    d_(r_q+l)=3q-l >=(3q-2E_q+3)/5
                         >3q/25+11/5.              (5)

Equation (4) excludes every sufficiently late shallow intervening
time. Equation (5) proves tending H1.

## One fixed real depth envelope

Before stage q the logarithmic excess is

    t-alpha s_t=J_(q-1)-delta M_(q-1)<=-5(q-20).

During its short blocks, the excess increases by at most
(3-alpha)q, and their depths are at most two. Thus
t+d_t-alpha s_t<=102-2q<89. At the long anchor, including its depth,
the excess is at most

    -5(q-20)+6q-alpha(q+h_q)
      <=100-delta q<89.                             (6)

During that odd run, t+d_t is constant while s_t increases, so
the expression decreases. During the following even run, d_t=0
and the excess increases only to J_q-delta M_q<=-5(q-19).
Therefore the single bank Y=2^89 satisfies

    2^(t+d_t)<=Y 3^s_t                               (7)

at every time for every choice sequence.

Let e_m count the even steps after m ones and before the next one,
J_m their cumulative count, and define the full positive source

    f_m=2^J_(m-1)(2^e_m-1), g_m=f_m(2/3)^m,
    S_m=sum_(i<=m)g_i.

At time t=m+J_m before the next odd step, (7) implies
Y+S_m>=2^(m+J_m+d_t)/3^m. This proves the real depth envelope.
It says nothing about Y=-sum f_m(2/3)^m in Z_2. That congruence,
and the integrality of every forward state, remain additional
conditions for an actual positive integer orbit.

## Complete source and lack of exponential decay

Each short block contributes one deposit, at the end of its zero
run. Its weight is at most the multiplicative excess there.
The estimate before (6), with alpha>3/2, bounds every such deposit
in stage q by 2^(100-7q/2); there are q deposits. The final deposit
has odd ordinal M_q and weight

    g_(M_q)=2^(J_q-delta M_q)(1-2^(-E_q)).

The floor error is in (-1,0], and E_q>=1, so

    2^(-5(q-19)-2)<g_(M_q)<2^(-5(q-19)).             (8)

For q>=20, q<=20*2^((q-20)/2). Summing the short-block bounds
therefore gives at most (160/7)2^30; the final deposits total less
than 1/31. Their sum is less than 2^35. This includes every deposit
and establishes the infinite source bound.

Uniformly over choices, M_q=Theta(q^2). The lower bound (8) then
contradicts g_m=O(2^(-epsilon m)) for any fixed epsilon>0. The
tail after M_q-1 contains this same atom, so no such exponential
tail estimate holds either. At stage endpoints

    t=M_q+J_q=alpha M_q-5(q-19)-theta_q,
    0<=theta_q<1.

Thus the odd density tends to 1/alpha. An unfinished stage has
length O(q), whereas preceding length is Theta(q^2), proving the
same density at arbitrary times. The endpoint multiplier 3^M_q/2^t
is unbounded but has zero exponential rate per odd ordinal.

## Entropy of the family

At stage q at least 2^(q-1) of the binary choices have at most
q/2 blocks of type 110. The long runs, of distinct lengths 3q
and separated by positive gaps, make the stages uniquely decodable;
the short-block runs have depth at most two. Through stage q there
are at least 2^(sum_(j=20..q)(j-1)) distinct choices. Every endpoint
is before

    T_q=ceil((36/5)sum_(j=20..q)j)

by (2). Extend each word by any permitted continuation to length
T_q. All these prefixes are distinct. Taking log2 of their number,
dividing by T_q, and passing to the limsup gives at least 5/36.
This is family prefix entropy, not an orbit counting assertion.

## What a single current row can certify

Fix C>1 and n<N<=C n. For n<=j<N consider

    z=(Y+S_(j-l))_(l=0..n), B=Y+S_infinity.

The interval [j-n+1,j] contains a final deposit for all large n:
successive final-deposit ordinals are separated by O(q)=O(sqrt(n))
up to ordinal C n. Such a deposit has q=O(sqrt(n)), and (8) gives
weight at least 2^(-O(sqrt(n))). The range R of z is therefore
at least that much, uniformly over all these j and all choices.

Let e(z) be the squared distance from the all-ones vector to the
line spanned by z. Then

    e(z)=(n+1)-(sum z_l)^2/sum z_l^2
        =(n+1)sum(z_l-mean(z))^2/sum z_l^2
        >=R^2/(2B^2).                               (9)

The last inequality uses sum z_l^2<=(n+1)B^2 and the two endpoint
deviations, whose squared sum is at least R^2/2.

For a root coefficient subspace contained in z-perp, let rho be
the least norm of a vector in that subspace whose coefficient sum
is one; assume such vectors exist. Orthogonal projection gives
rho^(-2)=||proj(one)||^2<=e(z), hence rho>=e(z)^(-1/2).
But (9) shows that the best such single-row lower bound, even after
choosing j, is at most 2^(O(sqrt(n))). It cannot itself certify a
positive linear exponent. The true norm for the intersection of
all current-row kernels may be much larger. Its primitive lattice
root also has an additional arithmetic multiplier. Neither is
bounded above here.

## Controls and scope

The constants in (1), the critical density and the positive source
are specific to a=3, eta=1. The word alone is not an orbit for any
multiplier or sign. For a=5 its density does not balance the real
multiplier, and for eta=-1 the positive-source argument is absent.
Thus this construction supplies no false contradiction for either
control. The full contact and filter identities have their separate
algebraic transport in
[[theory/g1_tower/L3353_rectangular_odd_filters/_index|the rectangular filter theorem]].
