---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/native_contacts
desc: "Native contact normality and its exact identity with the complete rank-one head; finite nonlinear repairs with full price."
tags: []
sources: []
created: 2026-10-29T02:20:00Z
updated: 2026-10-29T02:20:00Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/native_contacts

These are author deductions and exact construction tests. L527 remains open.
The target consumer is always the unchanged positive integer M:

    P(M) != 0  =>  2^v2(P(M)) <= |P(M)| <= ||P||_1 M^deg(P).

A pair with no common positive root can replace an individually guarded
polynomial, provided BOTH degree-normalized gains tend to infinity. Merely
having independent coefficient vectors is insufficient in degree above one.

## The complete native source

Use the original prefix1110 and blocks

    1^(7+5j+epsilon_j) 0(11010)^(5+j), epsilon_j=popcount(j) mod2.

All constants and the source are those of L11045:

    r=2/3, q=2^10/3^8, b=q^4, Q=1/b,
    z0=2^38/3^27, z1=(32/27)z0,
    c0=-51/5, c1=(56/5)(32/27)^5, c=16r^7,
    a0=rq z0^2, a1=rq z1^2, a2=rq^3 z0^2, a3=rq^3 z1^2,
    alpha=(1+r)/2, beta=(1-r)/2, t_k=(-1)^epsilon_k,
    g_k=(alpha+beta t_k)(c0 a0^k+c1 a1^k)
          +r c0 z0 a2^k+r c1 z1 a3^k,
    H_k(X)=27X+35+c h_(2k),
    U_a(X)=Q^binom(a,2) H_a(X)/c.

The unique two-adic source is xi=-(35+c sum f_j)/27. Define

    F_a(z)=sum_(j>=0) b^binom(j,2) g_(a+j) z^j,
    w=b^a.

The COMPLETE source relation is F_a(w)=-U_a(xi). In particular U_a retains
every original head; no real series value replaces xi.

## All-order native rank is available

Put delta=-c0/c1 and eta_k=g_k/(c1 a1^k). The explicit rational constants give

    0<delta<1/2, z1>delta z0,
    r(1-delta)>1/3, 1+r z1<2.

The first two forcing modes give at least r(1-delta), and the remaining
two have positive difference. Dropping all negative terms gives the upper
bound. Consequently 1/3<eta_k<2 at every k, independently of the Thue sign.

For c_j=b^binom(j,2)g_(a+j), reverse the columns of (c_(i+j))_(i,j<n).
After a nonzero common factor and diagonal row/column scalings, it becomes

    K_ij=b^((i-j)^2/2) eta_(a+n-1+i-j).

The square root of b is the rational q^2. The diagonal is greater than1/3,
while every off-diagonal absolute row sum is at most

    4 sum_(j>=1)(q^2)^(j^2) <= 4q^2/(1-q^2) < 1/3.

Thus every such Hankel matrix is nonsingular. The same proof covers each
nonnegative shift and multiplication c_j by w^j. This is a rank statement;
the diagonal scalings have large rational denominators and are NOT a height
bound for integral auxiliary polynomials.

The normal Padé pair Q_n,R_n therefore exists with

    Q_n(0)=1, deg Q_n=n, deg R_n<n,
    Q_n F_a-R_n=O(z^(2n)).

Indeed the equations at degrees n through 2n-1 for q_1,...,q_n
have a coefficient matrix which becomes the order-n leading Hankel
matrix on column reversal. The determinant for q_n is a nonzero shifted
Hankel determinant, so its degree is exactly n. If the residual
coefficient at 2n also vanished, reversing the coefficients of Q_n
would give a nonzero kernel vector of the order-(n+1) leading Hankel
matrix. Thus this residual is nonzero. The cross of adjacent approximants
has degree at most 2n, vanishes below 2n, and has that nonzero residual
as its leading coefficient, up to sign.

Adjacent orders therefore have a nonzero cross kappa z^(2n). Hence their original affine
forms Q_n(w)U_a(X)+R_n(w) cannot vanish simultaneously. Rank and the actual
clock root question are settled for this native family.

## The native band is exactly the old rank-one head

This identity decides whether the rank-band transfer creates a new family.
Let t_j=w^j c_j and S_i=U_a(X)+sum_(j<i)t_j. Replace the last column of the
(n+1)-square Hankel matrix (S_(i+j)) by the linear combination with coefficients
q_(n-j)w^(n-j), j=0,...,n, where q_j=[z^j]Q_n. The determinant is unchanged,
since the coefficient of the old last column is q_0=1. Consecutive entries
of the new column differ by a contact equation, so this column is constant.
Its top entry is exactly Q_n(w)U_a(X)+R_n(w). Subtract consecutive original
rows, working from bottom to top, then expand on that last column. This proves

    det(S_(i+j))_(0<=i,j<=n)
       =(-1)^n det(t_(i+j))_(0<=i,j<n)
          [Q_n(w)U_a(X)+R_n(w)].                       (N1)

Moreover S_i=Q^binom(a,2)H_(a+i)(X)/c, with a SINGLE common scale. Thus after
least denominator clearing and full coefficient gcd division, the displayed
Padé form is exactly the primitive determinant

    primitive det(H_(a+i+j)(X))_(0<=i,j<=n).

For a>=1 this is L11049/L11050's rank-one family. Its maximal cubic content
requirement is unchanged. An apparently small gcd in a normalized rational
Padé row says nothing about the different raw determinant's remaining content:
the Padé denominators have already incorporated part of that normalization.

The 20 inputs a in{0,1,2,4,8}, n in{1,2,4,8} produce40 affine rows, including
repeated outputs at adjacent orders. Every row has a negative root and every
complete primitive norm is strictly greater than2^V. The largest tested gain
is about-30.949. These tests do not establish loss at every order; (N1) is the
all-order result. The inherited content problem, rather than a rank defect,
is the exact failure point of this proposed transfer.

## Nonlinear repair and three price tests

To leave (N1), take d=2 or3 and integer-cleared coefficient tuples satisfying

    sum_(j=0..d) Q_j(z)F_a(z)^j=O(z^T),
    deg Q_j<=n, T=(d+1)(n+1)-2.

The tested rational contact kernels have dimension two. Their original images
are

    P(X)=sum_j Q_j(w)(-U_a(X))^j,

cleared and divided by their ENTIRE original coefficient gcd. Formal contact
alone does not give their primitive precision: denominators, actual w, and
U_a are paid, and V is determined at the literal two-adic source.

At d in{2,3}, a in{0,1,4}, n in{1,2,4,6}, all24 pairs have nonzero exact
resultant. All48 displayed rows lose complete primitive price;42 have no
nonnegative real root. The best row has gain about-104.471. No all-order rank,
resultant, guard or negative-price theorem is inferred from this domain.

The first repair reduces each pair in the Euclidean metric of its ORIGINAL
coefficient vectors, then divides each selected output by its full content.
The two reduced rows retain a nonzero resultant. Every one of the24 pair
prices still loses; the best minimum of the two gains is about-108.281.
The complete finite strip u,v in[-4,4], gcd(u,v)=1, is also tested, with the
original rows included. Twenty-two pairs supply an individually guarded row
in that set, all with negative gain. This is not a global optimization of the
saturated coefficient kernel or of all content layers.

The second repair redistributes degrees. At a=1, d=2, test all28 triples
(n0,n1,n2) of nonnegative degrees summing to6, at the same contact T=7. Every
pair has nonzero resultant; all56 rows lose. The best displayed pair is
(4,2,0), with smaller gain about-275.569. This is a complete finite degree
allocation test, not a cofinal grading theorem.

The third repair lowers the actual output degree. For original polynomials
A,B of degree at most d=max(deg A,deg B), put a_d=[X^d]A and b_d=[X^d]B,
allowing one of these coefficients to be zero, and form

    L=b_d A-a_d B,
    R=(B(0)A-A(0)B)/X.                                (N2)

Both have degree at most d-1. If a_d B(0)-b_d A(0) is nonzero, the coefficient
matrix of this transformation is invertible at every X!=0. Therefore a common
positive root of L,R would already be a common root of A,B. Division by X
is exact and costs no source valuation because xi is odd; subsequent full
content division is still paid. Each tested transformation also has a directly
checked nonzero resultant. Applying (N2) to all52 nonlinear/graded inputs gives
64 lower-degree pairs and128 rows. All128 rows lose exact complete price; the
best individual gain is about-210.810, and the best pair gain about-369.070.

The degree decrease is real. It does not produce an affordable nonzero form.
The exact failure is the complete coefficient norm after the eliminations,
not a missing root test. These are finite failures of the specified sections,
not a theorem against every nonlinear or saturated native-source construction.

## Post-mortem and continuation

The initial rank-band bet was meant to replace the fixed-pencil specialized
value assumption by an independent affine pair at controlled cost. Native
normality and the actual cross are available, but (N1) proves this particular
replacement is the previously priced head family. Nonlinear contacts, original
metric reduction, unequal degree allocations and endpoint elimination were
then tested; they keep genuine nonzero-pair information but do not give the
missing complete height estimate.

Repeating these coefficient sections at larger orders is not the next bet.
Their continuation would need a new quantitative theorem for the FULL native
coefficient image, or a recurrence for its primitive minors that pays the
remaining prime factors. Merely increasing rank or invoking the modified
source's Pascal estimate does not transfer that theorem. The whole-orbit
scalar construction in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_source|the scalar source interface]] now supplies a distinct price interface;
its remaining literal-source head selection is the next whole-L527 link.

## Exact checks

native_contact.py, nonlinear_contact.py, reduced_nonlinear.py,
graded_contact.py and endpoint_elimination.py regenerate the stated domains.
They use the retained complete source utilities under source_rank/evidence/util,
not a different finite realizer. identity_and_replay.py passed770 checks under
Python optimization:20 determinant identities, the uniform rank constants and
129 DISTINCT primitive polynomials replayed against independently composed
literal shortcut words. All reported finite losses in that replay are tested
by the integer inequality ||P||_1>2^V, not by rounded logarithms. Other derived
rows retain their direct exact construction checks. No independent tier is
awarded by any of these author checks.
