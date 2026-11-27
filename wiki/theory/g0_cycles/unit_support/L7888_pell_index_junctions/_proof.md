---
name: theory/g0_cycles/unit_support/L7888_pell_index_junctions/_proof
desc: |
  Endpoint parity, retained-prime valuations and coefficient signs give the exact first-layer restrictions.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7888_pell_index_junctions/_proof

***

## Literal hypotheses and quotient equations

All indices are cyclic. A nontrivial positive cycle has every state greater
than one and prime to 3. Write its fundamental deflations as

    n_i=u_i W_i^2,  n_(i+1)=v_i Z_i^2,
    3u_i+1=2^a_i v_i.

L7884 proves that each u_i and v_i exceeds one, retains at least one
prime of its source state, and loses at least one. All relevant primes
are at least five. Also each source state is a nonsquare. Indeed, a
square successor would force its row exponent even modulo 3, making
the upper neighbor entry square. If t+1=z^2, the full Pell unit for
t,t+1 is the square of z+sqrt(t), so its index is even, a contradiction.
Thus the squarefree part q_i of every n_i exceeds one.

At state i abbreviate N=N_i, U=U_i and V=V_(i-1). These vectors satisfy

    0<=U,V<=N,   U=V=N mod 2.

Both U and V are nonzero and each has a zero coordinate. Their images
modulo Q*N are therefore nonzero. Disjoint state supports make the
original columns B_i=N_(i+1)-N_i independent except for their sum zero.
A relation involving the added columns, after quotienting each state
block by Q*N_i, requires

    lambda_(i-1)*V_(i-1)-lambda_i*U_i=kappa_i*N_i.       (J)

If one lambda vanishes, the nonzero quotient images propagate zero
around the cycle. Hence every lambda in a nonzero relation is nonzero.

## Valuation-one and full-retention anchors

Suppose some coordinate has U_p=V_p=N_p. Its equation is
kappa=L-R, where L=lambda_(i-1), R=lambda_i. Multiply the local
equation by -1 if necessary so L>0. At a zero coordinate of U,
kappa=L*V_p/N_p lies between 0 and L. Thus R=L-kappa>=0,
and R is nonzero, so R>0. At a zero coordinate of V, kappa<=0.
It follows that kappa=0, L=R and U=V.

If N has a coordinate one, parity supplies such an anchor. Therefore
every non-powerful state forces equality of its two coefficients and
endpoint divisors. Here powerful means that every prime exponent is
at least two. If at most one state is powerful, the other k-1 cuts
connect all coefficients around the cycle. They are all equal; at the
remaining cut the zeros of U,V again imply kappa=0 and U=V.

Whenever all coefficients are equal, all deflated endpoints match.
That is impossible, since every u_i<n_i and multiplication gives

    2^A=prod_i(3+1/u_i)>prod_i(3+1/n_i)=2^A.

Thus any dependence needs at least two powerful states and at least two
coefficient changes. This uses the actual positive unit equations.

## Retained primes determine their index valuations

For j=2r+1 and fundamental lower neighbor t_0, the lower odd factor is

    F=sum_(h=0)^r binom(j,2h+1)*(t_0+1)^(r-h)*t_0^h.

If p>=5 divides t_0, the first term has valuation v_p(j). For h>=1,
the identity binom(j,2h+1)=j*binom(j-1,2h)/(2h+1) bounds the
valuation below by

    v_p(j)+h*v_p(t_0)-v_p(2h+1)>v_p(j),

because 5^h>2h+1. Hence v_p(F)=v_p(j). Reindexing the even
binomial sum gives the analogous equality for the upper factor G
when p divides t_0+1. It follows that

    U_p=N_p-2*v_p(j_i)       if U_p>0,
    V_p=N_p-2*v_p(j_(i-1))   if V_p>0.                (I)

There is no assertion at a lost prime. Every prime dividing q_i is
retained in both U and V by parity, so both formulas apply there.

## Same and opposite signs

Again scale L>0 in L*V-R*U=kappa*N. If R>0, a zero of U gives
kappa>=0 and a zero of V gives kappa<=0. Thus kappa=0 and
L*V=R*U. The endpoint divisors have identical prime support.
For L>R, all their retained coordinates satisfy U_p>V_p, so (I)
gives v_p(j_(i-1))>v_p(j_i). In this case

    u_i/v_(i-1)=Q_i^2,
    Q_i=prod_(p retained) p^(v_p(j_(i-1))-v_p(j_i)),
    Q_i divides j_(i-1).

For L<R the reciprocal quotient has a square root dividing j_i.
Therefore an unequal same-sign pair requires every prime of q_i
to divide at least one of the neighboring indices.

If R<0, put B=-R>0. The equation becomes L*V+B*U=kappa*N.
The zero coordinates and nonzero vectors give

    0<kappa<=min(L,B).

For p dividing q_i, if p does not divide j_i, formula (I) gives
U_p=N_p. Since V_p>0 this forces kappa>B, a contradiction.
The argument for j_(i-1) is identical. Thus a sign change requires

    q_i divides rad(gcd(j_(i-1),j_i)).

If q_i has a prime outside j_(i-1)*j_i, (I) supplies a
full-retention anchor. Set

    E={i: q_i divides rad(j_(i-1)*j_i)}.

When |E|<=1, at least k-1 cuts are anchors, forcing equality of
all coefficients and the product contradiction above. If every j_i
is a power of a fixed odd prime ell, pairwise coprimality allows ell
in at most one state. All other nontrivial q_i have a prime outside
ell, proving |E|<=1. Eligible odd indices are prime to 3, so the
nonvacuous single-prime case has ell>=5.

## Kernel, rank and balanced products

In either proved independence case, the k new away-prime columns are
independent modulo the original rank-(k-1) span. The augmented kernel
is Q*(1,...,1,0,...,0). Restoring the 3-coordinate kills this last
relation, since each ratio has 3-valuation -1. The full rank is 2k.

For a prime-balanced family of accepted integer weight-one products,
sum its generator coefficients as (H,K). Its away-prime column sum is
zero, so K=0 and H=t*1. The coefficients are integers, hence t is
integer. Weight one per accepted row makes the row count kt; a
nonempty family gives t>0. Its dyadic exponent total is At. This
does not match literal endpoints or imply integral normalization.

## Exact controls and the surviving case

The vector pattern N=(3,4,4), U=(1,4,0), V=(1,0,2) has N=U+2V.
It satisfies parity, prime loss and an opposite-sign relation. Its
odd-valuation prime has valuation one in both neighboring indices,
consistent with (I). This is not an ordinary cyclic realization.

Two consecutive powerful ordinary states really occur. The fundamental
row 7->11 has neighbor pair (21,22) and X=43. At j=77, put
W=U_38(43)+U_37(43), Z=U_38(43)-U_37(43), where U is the
second-kind Chebyshev polynomial. Then

    3*(7W^2)+1=2*(11Z^2),  7 divides W, 11 divides Z.

The two states are 7^3*(W/7)^2 and 11^3*(Z/11)^2, powerful
nonsquares. This lift introduces primes beyond the fundamental support;
it is a local witness, not a source-supported generation or a cycle.

The evidence checks all 3,948 admissible vector pairs with three
coordinates in {1,...,5} and at least one odd coordinate, seven literal
lifts of 7->11, and the stated ordinary controls. The negative cycles
through 5 and 17 and multiplier-five cycles through 13 and 17 have
full index one throughout. The trivial positive cycle has index two.
None satisfies the all-odd-nonfundamental hypothesis. The unit rational
word (1,1,1,4) and its offset-47 integer clearing fail respectively
ordinary integrality and unit offset. These distinctions are essential.
