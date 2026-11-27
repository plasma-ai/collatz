---
name: research/models_computation/native_source_modules/surplus_degree
title: "Complete contact multipliers and usable surplus degree"
desc: "Exact source-preserving degree elimination, the constant-head obstruction to mixing refreshed banks, and a wider signed-height supplier with fully paid finite certificates."
tags: []
sources: []
created: 2026-10-29T19:38:00Z
updated: 2026-10-29T20:27:53Z
---

# Complete contact multipliers and usable surplus degree

**Standing.** These are author-recorded arguments and exact finite checks,
without independent review or a uniform price theorem. They continue the
[complete endpoint refresh](endpoint_refresh.md), retaining every coefficient,
clearing, original affine content and native endpoint. The algebra resolves
degree elimination, but its price can be large. The signed-height route can
instead use surplus degree directly; it does not require compression to
balanced degree.

Fix one positive ordinary literal ternary source N. Use the normalization
of [the endpoint construction](endpoint_refresh.md):

    e_j=x_j mod 2, o_j=sum_(i<j)e_i,
    y_j=x_j/3^o_j, f_j=e_j/3^o_(j+1),
    E_M(X)=sum_(j<M)f_j X^j,
    t_j=2^j y_j, g_j=2^j f_j=t_(j+1)-t_j.

A degree-D contact is a rational pair (A,P), both degrees at most D,
with A E_M-P divisible by X^M. Its full bill is
W=N||A||_2+||P||_2, where ||A||_2=sum_j |A_j|2^j.
The complete source value is N A(2)+P(2). The
[bounded native completion argument](boundary_compactness.md) supplies
t_j increasing to a finite L>N under hypothetical ternary divergence.
That conditional input is used only in the asymptotic signed bound below.

## Exact polynomial coordinates, including both original images

At a unit parity Hankel order d, put M=2d. Let
Q_0=(A_0,P_0), Q_1=(A_1,P_1) be the degree-d image basis of the
[full-conductor quotient](full_conductor.md), normalized by

    A_0(2)=1, N A_0(2)+P_0(2)=0,
    A_1(2)=0, N A_1(2)+P_1(2)=2^M.

Its coefficients have odd denominators. Contact makes
A_0 P_1-A_1 P_0 divisible by X^M. Its degree is at most M, and its
value at two is 2^M. Therefore

    A_0 P_1-A_1 P_0=X^M.                         (S1)

For every degree-(d+k) contact, its unique polynomial coordinates are

    R=(P_1 A-A_1 P)/X^M,
    S=(A_0 P-P_0 A)/X^M,
    (A,P)=R Q_0+S Q_1, deg R,deg S<=k.            (S2)

Both numerators are divisible by X^M by contact. Their degree bounds
give the stated bounds on R,S, and (S1) proves reconstruction and
uniqueness. Conversely every such polynomial combination is a contact.
These are the full rational spaces, with no selected-bank restriction.
The original images are exactly

    A(2)=R(2), N A(2)+P(2)=2^M S(2).              (S3)

Projection to balanced degree is thus evaluation of both multipliers at
two. Its kernel consists precisely of pairs with R,S divisible by X-2.
All these assertions retain odd denominators when the input coefficients
have odd denominators, because (S2) divides only by a monomial.

For k=1, let alpha=A_(d+1), beta=P_(d+1), and define

    h_0=P_(1,d) alpha-A_(1,d) beta,
    h_1=-P_(0,d) alpha+A_(0,d) beta.

The leading two-by-two coefficient matrix has determinant one by (S1).
Subtracting

    (X-2)(h_0 Q_0+h_1 Q_1)                       (S4)

removes both excess coefficients and preserves both original images.
This is an exact algebraic elimination, not a bound on its full norm.

For two unit orders d<e, the later basis has the unique representation
Q_e=Q_d T_(d,e), with polynomial entries of degree at most e-d. It obeys

    det T_(d,e)=X^(2(e-d)),
    T_(d,e)(2)=diag(1,4^(e-d)).                   (S5)

The coefficients have odd denominators. Such a transition cannot have
all coefficients nonnegative: the two off-diagonal entries would vanish
by their zero evaluations; the diagonal entries would then have to be
2^(-(e-d)) X^(e-d) and 2^(e-d) X^(e-d). The first has an even
denominator. Thus a nonnegative-coefficient transport argument cannot
pay these unit-order transitions. Signed estimates remain possible.

## Mixing refreshed banks retains a hidden constant-head constraint

Every refreshed family in [the endpoint construction](endpoint_refresh.md)
has A(0)=1 and value 2^M. A mixture of base rows whose coefficients sum
to one, together with any of their parameter slopes or base differences,
still has A(0)=1 and the same value. At balanced degree it must be
u Q_0+Q_1, so when A_0(0) is nonzero its head image is forced to be

    u=(1-A_1(0))/A_0(0).                          (S6)

Nothing makes this rational number an integer. The point is a real image
restriction, not merely the dimension of a selected integer lattice.
For N=27, M=6, two neighboring banks have Q=4,5. Their three nominal
mixing parameters have rank two after the two high coefficients and head
image are measured. The balanced constant-head row has u=7/3. Its least
coefficient clearing is 27, its entire affine content is 9, and its
primitive pair is (7,3), with value 192=3*2^6. The odd endpoint is three.
The fully paid price is 1415/144 times its dyadic divisor.

Adding a complete row (X-2)Q_i with nonzero constant head removes this
constraint. The finite two-bank tests all recover the full desired
balanced odd-head row after that correction. Its cost remains the cost
of that balanced row; the correction has no separate refund.

There is an exact lower certificate covering every bank and every
primitive endpoint at a fixed balanced cut. Write

    nu_d=min_(u real) W(u Q_0+Q_1).

For any nonzero rational balanced contact, homogeneity gives
W/|N A(2)+P(2)|>=nu_d/2^M. Clear its coefficients by D, divide the
entire original affine gcd h, and write its primitive value as 2^K v,
where v is an odd nonzero integer. Its actual paid bill satisfies

    D W/(h 2^K)
      =|v| W/|N A(2)+P(2)|>=nu_d/2^M.            (S7)

This includes mixtures formed before primitive division, even or odd
head images, and nonunit endpoints. No additional content credit evades
the real lower certificate.

At N=63728127, M=96, the exact weighted-median certificate gives

    14.625 < nu_48/2^96 < 14.626.

The entire odd-head, unit-endpoint minimum is approximately
14.625526642718341. The old width-16, Q=65 refreshed row has price
approximately 3.7723082758712163 and degree 79. Its two polynomial
multipliers in (S2) have degree 31. This rules out free compression at
this actual cut across the full balanced space, beyond one bank's head
progression. It does not rule out a source-conditioned cofinal choice
of different cuts or wider spaces.

## Surplus degree can be used without compression

Let D<M-1, b=M-D-1. If a high contact window belonging to some head
coefficient j has no odd letter, the actual orbit has b consecutive
even steps starting at s=D+1-j. Hence x_s>=2^b. The literal positive
source bound x_s+1<=(3/2)^s(N+1), with s<=D+1, implies

    2^M < 3^(D+1)(N+1).

Consequently the exact ordinary-source guard

    3^(D+1)(N+1)<2^M                              (S8)

ensures that every high window is nonzero. This uses one ordinary
integer at every endpoint. Formal words or moving positive lifts do not
supply the inequality with the same N.

Here is the full signed estimate without a balanced-degree assumption.
Put a_j=2^j A_j and

    r_j=sum_(i=D+1-j)^(M-1-j) g_i.

The high contact equations imply sum_j a_j r_j=0. Let V_+,V_- be
the total positive and negative weighted head masses. If all r_j>0,

    V_- >= (min r_j/max r_j) V_+,
    Z=N A(2)+P(2)<=t_M V_+,
    W-Z>=2N V_-

for Z>0. Therefore every such real contact satisfies

    W/Z-1 >= 2N min r_j/(t_M max r_j).             (S9)

This is a finite bound with actual endpoints. Under hypothetical
divergence, t_M<=L, max r_j<=L-N, and an odd input at i<M has
g_i>=2^i/3^(i+1)>=(1/2)(2/3)^M. Thus (S8) gives

    W/Z-1 >= N/(L(L-N))*(2/3)^M.                  (S10)

Any fixed c with 1/2<c<log_3 2 allows D=floor(c M) eventually in
(S8). A contradictory cofinal upper need therefore act on this larger
space, not necessarily at D=M/2. At a unit balanced order its entire
space has the explicit coordinates

    Q_1+u Q_0+(X-2) sum_(j=0)^(k-1) X^j
                         (h_(0,j) Q_0+h_(1,j) Q_1),
    D=d+k, u real.                                (S11)

It has 2k+1 free real parameters after fixing the endpoint image to one.
Rational coefficients and an odd integer u produce primitive pair
(u,2^M-Nu): the least clearing equals the entire affine content, including
any even part. Rounding only u leaves the complete zero-image correction
unchanged and gives an explicitly paid feasible upper. It need not give
the integer minimum.

A sufficient proposed supplier is a bound

    inf W/2^M-1=o((2/3)^M)

along cofinal actual unit cuts, with degree at most floor(c M), under
hypothetical literal ternary divergence. Equations (S8)-(S10) would then
give a contradiction. Universalized over divergent sources this remains
L529-equivalent by the contradiction and vacuity, not a strictly weaker
keystone. The acting tool is full signed polynomial-multiplier optimization
in a space with linearly many surplus directions. A source-specific
estimate for its actual coefficient units is still missing.
The [native first-odd estimate](first_odd.md) gives a stronger separation
at degree scale (2/3)^D, or reciprocal actual odd-part height, and reduces
the corresponding real-rate supplier to the complete signed head kernel.
Its required upper remains open.

## Finite evidence, controls and exact scope

The [portable evidence](evidence/_index.md), with
`--part degree_completion`, reconstructs 25 one-extra-degree contacts,
19 neighboring-bank mixtures and their paid repairs, 17 cycle-control
contacts and 70 full cross-order transitions. All 19 uncorrected mixing
systems have rank two and a noninteger forced head. The transitions
contain negative coefficients; their real balanced minima rise in 39
cases, fall in 26 and stay equal in five. No monotone price claim follows.

Seventeen full surplus spaces have exact retained primal and dual
certificates. Seven prove their real minimum; ten prove intervals with
an exact feasible upper and a separately checked lower. All seventeen
have every high window nonzero; fourteen satisfy (S8). Every rounded
row pays its whole original pair and has odd endpoint one. Representative
prices, rounded for display, are:

| N | M | D | Real lower or minimum | Fully paid feasible upper |
| --- | --- | --- | --- | --- |
| 27 | 64 | 36 | Exact minimum 1.9431695675 | 1.9431695676 |
| 871 | 96 | 52 | Exact minimum 3.0482197214 | 3.0482197215 |
| 63728127 | 198 | 107 | Exact interval, plus (S9) | 4.5186576379 |
| 27 | 124 | 74 | Exact minimum 1.0132214442 | 1.0132214443 |
| 871 | 200 | 119 | Exact interval, plus (S9) | 1.0001783108 |

All listed rows satisfy (S8). These are finite prefixes of the named
ordinary sources, not samples of hypothetical divergent sources. No
displayed finite discount supplies the rate required after (S11).
In particular the two prices closest to one contain the terminal cycle:
N=27 first repeats state 2 at times 69,71, and N=871 at times 112,114.
They are cycle-containing calibrations. The other fifteen surplus tests
have no repeated state through their full cut, including N=63728127
through time 198; the replay checks that distinction explicitly.

For 3x-1, the normalized increments lose positivity, so (S9)-(S10) do
not follow. For 5x+1 the analogous ordinary-source ceiling would require
5^(D+1)(N+1)<2^M. It gives no surplus interval D>=M/2, since sqrt(5)>2.
The exact 3x-1 cycles through 5,17 and 5x+1 cycles through 13,17 also
lack cofinal unit Hankel orders. Their finite full bills remain at least
their divisors. The algebra (S1)-(S7) applies without implying an exclusion.

The post-mortem is specific. Neighboring refresh banks do not remove the
constant-head restriction; complete zero-image corrections do remove it,
but their full cost is still subject to (S7). Nonnegative coefficient
transport fails by (S5), while a signed selected transport remains open.
The direct surplus-degree route removes an unnecessary compression step
and passes its finite construction tests. Its uniform signed upper is
unproved. The next attack must use the literal +1 coefficient units to
control that upper, rather than infer it from rank, determinant, or a
finite discount.

The [seven original application suppliers](argument.md#controls-integrality-and-remaining-applications)
remain distinct: GE root credit, three different ratio languages, mixed
phase, complete growing resets, fixed-source H1 stabilization, paid native
re-entry and collective common-endpoint tails. No weight-two contact
construction here transfers to them automatically. Admissible generation,
universal occurrence and nontrivial cycle exclusion for the full conjecture
also remain open.
