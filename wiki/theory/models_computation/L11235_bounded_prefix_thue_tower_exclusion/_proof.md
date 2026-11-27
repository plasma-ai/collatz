---
name: theory/models_computation/L11235_bounded_prefix_thue_tower_exclusion/_proof
title: "Proof of separation by varying tail Pade rows"
desc: "An elementary bounded coefficient construction, a negative-or-small real root, and the full native conductor give a tower source bound."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T12:26:06Z
---

# Proof of separation by varying tail Pade rows

***

Put p=243, q=128, R=115 and beta=q/p. All native endpoints in this
argument belong to one unchanged ordinary integer source. The proof
uses no theorem about Mahler functions or linear forms in logarithms.

## A finite pair with a uniform coefficient bound

Let f=(f_0,f_1,...) be a sign word, and fix d>=1. Put c=floor(d/2)
and nu=d+1. Seek integer polynomials P_0,P_1 of degree at most d
for which

    P_0(z)+P_1(z) sum_(j>=0) f_j z^j = O(z^(d+c+1)).

Only c equations are imposed on the coefficients of P_1: the
coefficients at powers d+1,...,d+c vanish. Each matrix entry is 1
or -1. Map all vectors in {0,...,2nu}^nu through these c integer
linear forms. Each output coordinate lies in [-2nu^2,2nu^2]. There
are at most (4nu^2+1)^c outputs, while

    (2nu+1)^nu > (4nu^2+1)^c,

because nu>=2c+1 and (2nu+1)^2>4nu^2+1. Two distinct vectors have
the same output. Their difference supplies a nonzero integer P_1
whose coefficients are at most 2nu in absolute value.

Take P_0 to cancel the first d+1 coefficients. Its coefficients are
bounded by

    H_d=2(d+1)^2.

This is an effective finite construction: enumeration of the displayed
box finds a collision. A faster lattice construction may find the
same kind of certificate, but is not assumed to attain an optimum.

Let a be the order of P_1 at zero. P_0 is divisible by the same z^a,
because their combination has order at least d+c+1 and f_0 is nonzero.
Divide both polynomials by z^a. Reuse the names P_0,P_1. They now have
degree at most d-a, coefficients bounded by H_d, and

    P_1(0)!=0,
    P_0(0)=-f_0 P_1(0),
    E(z)=P_0(z)+P_1(z) sum_(j>=0) f_j z^j=O(z^N),
    N=d+floor(d/2)+1-a.                                (1)

Only the first d+floor(d/2)+1 signs were used. E may vanish
identically; no irrationality or exact-order premise is needed.
Removing a common integer content is optional and only improves the
coefficient bound. The extra freedom in the finite system is what
permits this quadratic bound, instead of a cofactor bound with
logarithm of order d log d.

## A uniform real root guard

Set K=2^i and zeta=beta^K. Assume

    (4H_d+1)q^K<=p^K,

equivalently H_d zeta/(1-zeta)<=1/4. Since P_1(0) is a nonzero
integer,

    |P_1(zeta)|>=3/4.

The constant coefficient of P_0+f_0P_1 is zero; its other coefficients
are at most 2H_d. Consequently

    |P_0(zeta)/P_1(zeta)+f_0|<=2/3,
    |P_0(zeta)/P_1(zeta)|<=5/3.                          (2)

In particular no denominator vanishes at this real rational point.
This bound is uniform in the binary tail, even when the pair changes
from one level to the next.

## Transport the full prefix and terminal endpoint

For a finite sign word v of length m put

    Q_v(z)=sum_(j<m) v_j z^j,
    A_i(z)=product_(j<i)(1-z^(2^j)),
    B_i(z)=z^m A_i(z).

The identity for the substitution mu(h)=(h,-h) is exact:

    D_(mu^i(f))(z)=A_i(z)D_f(z^K).

The native prefix v mu^i(f_0,...,f_(N-1)) has length T=m+NK, and
its complete sign polynomial is Q_v+B_i D_(f,<N)(z^K).
Telescoping the actual native recurrence gives, with its nonunit
terminal endpoint retained,

    p b_0+R Q_v(beta)+R B_i(beta)D_(f,<N)(zeta)
       =p beta^T b_T.                                  (3)

Define the rational affine form

    F_raw(b)=R B_i(beta)P_0(zeta)
                -P_1(zeta)(p b+R Q_v(beta)).             (4)

Equation (3) shows

    F_raw(b_0)=R B_i(beta)
                 (P_0(zeta)+P_1(zeta)D_(f,<N)(zeta))
                 -p beta^T P_1(zeta)b_T.                (5)

By (1), the polynomial in parentheses has order at least N. Every
coefficient is integral. In the 2-adic valuation, beta has valuation
7, every factor 1-beta^(2^j) is a unit, p and R are odd, and b_T is
an integer. Therefore

    v2(F_raw(b_0))>=7(m+NK)=7T.                         (6)

There is no replacement of b_T by a unit or a bound obtained by
choosing a different original. Equation (5) uses the actual endpoint.

The degrees of the three terms in (4), as polynomials in beta before
evaluation, are at most

    D=m+(d-a+1)K-1.

Indeed deg B_i=m+K-1, deg Q_v<=m-1, and each P_j(z^K) has degree
at most (d-a)K. If m=0, Q_v=0. Hence

    F(b)=p^D F_raw(b)=A b+C

has integer coefficients. This pays the whole prefix denominator p^m,
the substitution product, and both Pade polynomial degrees. Since p
is odd, (6) gives q^T dividing F(b_0).

## Nonzero value and its full size

The real root of (4) is

    r=(R/p)(B_i(beta)P_0(zeta)/P_1(zeta)-Q_v(beta)).

The sign coefficients give
|(R/p)Q_v(beta)|<=1-beta^m. Also 0<A_i(beta)<=1, so (2) and
5R<3p imply

    |r| <= 1-beta^m+(5R/(3p))beta^m < 1.                (7)

The slope -p P_1(zeta) is nonzero. Thus F(b_0)!=0 for every b_0>1.
This supplies nonvanishing at the actual source, not only a nonzero
symbolic coefficient pair.

The same guard implies zeta<1/2 and |P_j(zeta)|<=2H_d.
Using |Q_v(beta)|<=p/R and |B_i(beta)|<=1 in (4),

    |F(b_0)| <= 2H_d[p(b_0+1)+R]p^D
               <=716H_d(b_0+1)p^D.                    (8)

Together (6)--(8) prove

    0<q^T<=|F(b_0)|<=716H_d(b_0+1)p^D.                 (9)

Every parameter in this bound is explicit. The source constant is
b_0+1. The tail may be different at every application.

For the physical source n=36t_0-5, b_0=(115n+269)/18. Multiplying
F(b_0)=A b_0+C by 18 gives the original pair

    (115A,269A+18C).

Let g be its complete positive gcd. Dividing by g gives a primitive
nonzero evaluation, with guaranteed precision 7T+1-v2(g) and magnitude
at most (18/g)716H_d(b_0+1)p^D. All content and the original chart
denominator have been charged. No joint-module inverse is assumed:
(4) directly constructs the original affine form with the full price.

## Bounded prefixes and a larger covered class

Now suppose an infinite sign word has a tower
h^(j)=r_j mu(h^(j+1)), with length(r_j)<=L and L>=1.
At level i it has the form v_i mu^i(h^(i)), with

    m_i=sum_(j<i)2^j length(r_j)<=L(2^i-1)=L(K-1).

Choose d=2L. The real guard holds for all sufficiently large i,
because H_(2L) is fixed and beta^K tends to zero. The pair at each
level can be different. With a its removed power at that level,

    7T-8D=-m_i+(5L-1+a)K+8
           >=(4L-1+a)K+L+8
           >=3LK.

As p<2^8 and D>=0, (9) gives

    716H_(2L)(b_0+1)>=q^T/p^D>=2^(3LK).

This is impossible at a fixed b_0 when K tends to infinity. The
directive need not be periodic, automatic or recurrent. In particular,
any choice of two fixed finite prefixes, including a Sturmian choice,
lies in the excluded class.

There is a useful quantitative extension. For i>=1 put
L_i=max(1,ceil(m_i/(K-1))) and use d=2L_i. If
(4H_(2L_i)+1)q^K<=p^K at cofinally many levels, the preceding
argument gives 716H_(2L_i)(b_0+1)>=2^(3L_i K). The guard gives
H_(2L_i)<2^K, since p/q<2. Hence 716(b_0+1)>2^(2K), again
impossible. In particular

    m_i=o(K (p/q)^(K/2))

implies the guard eventually: L_i=o((p/q)^(K/2)) and
H_(2L_i)=2(2L_i+1)^2=o((p/q)^K). Thus the claimed
m_i=o(2^i (243/128)^(2^(i-1))) class is excluded. This does not
bound m_i for an arbitrary tower or assert that every native word
admits one.

## Thinner rectangular systems

The same transport permits a different ratio of degree to contact.
Fix 1<=c<=d, put nu=d+1, and let B be the least positive integer
with

    B^(nu-c)>=(3nu)^c,       H=nu B.                  (10)

Impose only the c equations at degrees d+1,...,d+c. The box
{0,...,B}^nu has more points than the at most (2nu B+1)^c outputs:

    (B+1)^nu>B^nu>=(3nu B)^c>=(2nu B+1)^c.

A collision gives nonzero P_1 with coefficients at most B; cancelling
the low coefficients gives P_0 with coefficients at most H. Removing
their common initial power z^a gives contact N=d+c+1-a and degrees
at most d-a. Equations (2)--(9) remain valid with this H and N, under
the guard (4H+1)q^K<=p^K. In particular the entire extra degree is
still charged in D=m+(d-a+1)K-1.

For an explicit consequence, let
L=max(1,ceil(m/(K-1))) at a tower level K>=2, and choose

    d=24L,       c=4L.

Here c/(nu-c)<1/5, so B<=ceil((3nu)^(1/5)) and H=O(L^(6/5)),
with absolute constants. The complete conductor-to-height comparison is

    7T-8D=-m+(4L-1+a)K+8
           >=(3L-1+a)K+L+8>=2LK.

At any cofinal levels satisfying the real guard, (9) implies
716H(b_0+1)>=2^(2LK), while H<2^K. This is impossible at one fixed
b_0. Consequently the larger growth class

    m_i=o(K (p/q)^(5K/6)),        K=2^i,              (11)

is excluded: its L satisfies L=o((p/q)^(5K/6)), so
H=O(L^(6/5))=o((p/q)^K) and the guard holds eventually.

More generally put alpha=log2(p/q). Every fixed

    0<gamma<1-alpha/7                              (12)

gives an excluded class m_i=o(K(p/q)^(gamma K)). To see this, choose
alpha/7<theta<1-gamma and set c=floor(theta d). In (10),
H=O_theta(d^(1/(1-theta))). Set d=ceil(C L), where the fixed C is
large enough that

    (7theta-alpha)C>=alpha+3+7+alpha.

The floor in c and the constant in d+1 cost at most 7+alpha, so
7c-alpha(d+1-a)>=(alpha+3)L. Paying m<=L(K-1) then gives
7T-log2(p)D>=3LK. Meanwhile (12) and the choice of theta imply
H=o((p/q)^K), so the real guard holds eventually and again yields a
contradiction at the fixed source. The bound in (12) is the limiting
balance of this particular degree/contact estimate, not a barrier to
other constructions. No delay bound is asserted for arbitrary native
words or arbitrary towers.

The evidence includes a finite L=40, K=16 test. The thin choice gives
d=960, c=160, B=5 and H=4805, and its uniform guard holds. The
quadratic choice d=2L would have H_(2L)=13122 and its uniform guard
fails at these parameters. The retained certificate has both norms at
most 481; it is an independently obtained bounded pair, not a claimed
realization of the stronger P_1 coefficient bound B=5. Every one of its
18536 native transitions and its full primitive source price is checked.

## Controls and remaining scope

The positive source guard fails at the rational centered seeds b=1
and b=-1, which the root interval is allowed to contain. A formal
2-adic source is not an ordinary positive integer b_0 with all the
integral endpoints used in (3).

The complete 3x-1 cycles through 5 and 17 have multipliers 9/8 and
2187/2048, not the specified 243/128 recurrence; their relevant
homogeneous expanding coordinate is zero. The complete 5x+1 cycles
through 13 and 17 have multiplier 125/128<1. Applying the literal
seven-letter words to 5x+1 instead gives multiplier 3125/128, with
different corrections and source chart. None satisfies the theorem's
fixed native identity. The larger-alphabet floor control retains the
ratio but loses the binary tail used in (1), (2) and (7). The ordinary
ceiling-3/2 control has a different denominator and no asserted bounded
Thue--Morse tower for its itinerary.

The general binary-GE target is open: an arbitrary hypothetical source
has not been shown to supply these factorizations with the stated
prefix growth. Other expanding block languages, full reset endpoints,
mixed-source control and universal H1 occurrence are not supplied.
