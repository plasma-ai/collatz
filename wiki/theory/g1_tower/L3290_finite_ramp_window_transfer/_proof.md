---
name: theory/g1_tower/L3290_finite_ramp_window_transfer/_proof
desc: |
  Rectangular moment minors bound every jet; a finite reset cylinder
  preserves the least value and a full affine pullback pays for all history.
tags: []
sources: []
created: 2026-10-26T21:45:00Z
updated: 2026-10-26T21:45:00Z
---

# theory/g1_tower/L3290_finite_ramp_window_transfer/_proof

***

Use the notation on the claim card. Hasse derivatives are the
coefficients Hasse_k(D_n)(rho) in D_n(rho+Y), denoted D_n^[k] below.
Write v2(0)=infinity.
The q parameter is a/2, so v2(q)=-1 and v2(z)=d+1.

## Rectangular tail minors

At the compatible bank, prefix subtraction gives

    v_(3i+j)(rho)=eta sum_(l>=1) mu_l^i C_(j,l),
    mu_l=z^3 q^(-l),
    C_(j,l)=z^(j+l) q^(phi(j)-phi(j+l)).                 (1)

Consider any r-by-r minor with increasing nonnegative row indices
I and column indices J. A finite truncation of (1), followed by
Cauchy--Binet, expresses it as a sum over increasing positive levels
l_1<...<l_r. All omitted terms have valuations tending to infinity,
so valuation lower bounds pass to the infinite expansion.

The determinant on the row nodes has valuation at least its minimum
assignment cost. Since v2(mu_l)=3(d+1)+l is increasing, that cost
pairs increasing rows with decreasing levels. Row indices are at
least 0,...,r-1 and levels are at least 1,...,r. Its valuation is
therefore at least

    3(d+1)r(r-1)/2+(r^3-r)/6.                           (2)

For the coefficient determinant, each entry has valuation

    (d+1)(j+l)+phi(j+l)-phi(j).

This is nondecreasing in each nonnegative j and positive l: the
difference phi(j+l)-phi(j) is nondecreasing in j by discrete
convexity. Thus the minimum assignment cost cannot decrease when
either ordered set increases. At J={0,...,r-1}, levels {1,...,r},
reverse pairing minimizes sum phi(j+l), with value r phi(r).
The coefficient determinant consequently has valuation at least

    (d+1)r^2+r phi(r)-sum_(j<r)phi(j).                  (3)

Adding (2) and (3) proves the lower bound R_(r,d) for every such
tail minor, including those on nonconsecutive row or column sets.
No noncancellation of these smaller minors is required.

For the full n-by-n minor with 3|n,
[[theory/g1_tower/L3335_three_phase_mixed_grid_supplier/_index|L3335]]
proves noncancellation of the first n levels and exact value R_(n,d).
To match its normalization, its w_j equals q^(dj) v_j. Transposition
and extraction of the row and column powers give

    D_n(X)=q^(-2dn(n-1)) Z_n(q,-a^d X).                 (4)

Its displayed valuation formula, plus 2dn(n-1), is exactly R_(n,d).
The generalized Vandermonde leading coefficient also proves degree n.

## Every Hasse derivative and the stability radius

The coefficient of Y^k in D_n(rho+Y) is a signed sum of products
of a k-by-k homogeneous minor and a complementary tail minor.
Every homogeneous entry is -a^d q^phi(3i+j). Its valuation is at
least -phi(4n-4), so every homogeneous minor has valuation at least
-k phi(4n-4). The preceding bound for the complementary minor gives

    v2(D_n^[k](rho))>=R_(n-k,d)-k phi(4n-4).            (5)

This includes k=0 and k=n, with R_(0,d)=0. Direct subtraction yields

    R_(r,d)-R_(r-1,d)
      =r(r-1)/2+(d+1)(5r-4)+r ceil(r/3),   r>=1.       (6)

These differences are increasing in r. With A=A_(n,d), (5)-(6)
imply, for k>=1 and v2(delta)>=A+1,

    v2(delta^k D_n^[k](rho))
      >=k(A+1)+R_(n-k,d)-k phi(4n-4)
      >=R_(n,d)+k.

All positive-degree Taylor terms have valuation strictly greater
than the nonzero constant term. Therefore

    v2(D_n(rho+delta))=R_(n,d).                         (7)

Multiplication by the fixed rational scalar making P_n,d primitive
shifts every value valuation equally. It preserves the exact finite
value assertion, not just a divisibility lower bound.

## A finite ramp supplies the required precision

Suppose an odd bank M_0 has odd banks M_j through J resets, with
d_j=d+ceil(j/3) and unit gaps. Set

    S_j=sum_(i<j)d_i,
    T_j=sum_(i<j)(1+d_(i+1))=(d+1)j+phi(j).

Unrolling 2^(1+d_(j+1)) M_(j+1)=a^d_j M_j+eta gives

    M_0=-eta sum_(j<J)2^T_j/a^S_(j+1)
                      +2^T_J M_J/a^S_J.               (8)

The infinite compatible series is the same sum without the endpoint.
The first omitted term has valuation T_J; its odd part and that of
the endpoint in (8) sum to an even number. All later terms have
larger valuation. Hence

    v2(M_0-rho)>=T_J+1.                                (9)

This uses only the finite prefix and oddness of M_J. It asserts no
particular continuation. For n=3m and J=5n, direct use of (6) gives

    T_(5n)-A_(n,d)=6m^2+19m-1+4(d+1)>0.                (10)

Equations (7)-(10) prove finite-window stability uniformly in d.
Finite positive integer realizers exist, and their ordinary sizes
pay the corresponding polynomial evaluation cost. Their existence
does not supply one bounded bank as n grows.

## Uniform height when the initial depth grows slowly

The finite estimates in L3335 permit d to vary. Its backward-extension
cost is C_d=3d(d+1)/2. With

    l_j=min(floor(j/3),floor((n-1+2j)/12)),
    Q_(n,d)=max(0,sum_(j<n)[l_j(n-1+2j+3d)-6l_j^2]-n C_d),

the q-power content bound is exact at every n,d. Its Riemann-sum
estimate, with the depth terms retained, is

    Q_(n,d)=(25/144)n^3+O(n^2+dn^2+d^2 n),              (11)

whenever d=o(n); the expression inside the maximum is then eventually
positive. The constants in this bound are absolute. For the canonical
Z pencil, its denominator-clearing exponent is

    E_(n,d)=sum_(i<n)(4di+phi(4i))
           =(8/9)n^3+O(n^2+dn^2).

Its exact dyadic value is (5/18)n^3+O(n^2+dn^2).
The real coefficient constant may be taken to be

    K_(a,d)=a^d+sum_(j>=0)2^j q^(-dj-phi(j)).

For fixed a>=3 and d>=1 the sum is bounded by its d=1 value,
so log2 K_(a,d)=O_a(d+1), uniformly. Thus n! K_(a,d)^n contributes
only O_a(n log n+dn) to logarithmic height. Repeating L3335's full
primitive division, including all odd content, gives uniformly for
d=o(n)

    liminf (V_(n,d)-log2||P_n,d||_1)/n^3
      >=7/6-(103/144)log2 a.                            (12)

At a=3 this is greater than 1/45. At a=5 it is negative.
The dyadic coefficient gcd cancels exactly from the difference in
(12); it has not been estimated by discarding any prime factors.

A quantitative version retains a small linear depth. The same
piecewise-linear Riemann sum gives sum_j l_j=(7/48)n^2+O(n).
Put beta=d/n. Uniformly for 0<=beta<=1/20+o(1), the finite estimates are

    Q_(n,d)/n^3=25/144+7 beta/16-3 beta^2/2+o(1),
    E_(n,d)/n^3=8/9+2 beta+o(1),
    v2(Z_n(q,-a^d rho))/n^3=5/18+beta/2+o(1).

The expression for Q remains positive on this interval. With
L=log2 a and gamma=7/6-(103/144)L, primitive normalization therefore
gives the pointwise asymptotic lower bound

    (V_(n,d)-log2||P_n,d||_1)/n^3
      >=gamma+beta(5/2-25L/16)-(3L/2)beta^2+o(1).       (12a)

The errors are uniform for bounded beta: every retained remainder is
O(n^2+dn+n log n), and log2 K_(a,d)=O(d+1). At a=3 the linear
coefficient is positive, since L<8/5.

## Paying for the complete prefix

Let N be one positive integer and use the shortcut 3x+1 map. At time
s, write its exact affine prefix as

    x_s=(3^o N+b)/2^s,
    0<=b<=3^s-2^s,

where o is the number of odd steps before s. The bound on b follows
by induction for both parity branches. If a ramp block begins there
with depth d, its bank is

    M_0=(A N+C)/2^K,
    A=3^o, C=b+2^s, K=s+d.

All intervening shallow bursts and resets remain in A,C,K. In
particular A+C<=2*3^s. Define the integer polynomial

    Q_n(X)=2^(nK) P_n,d((A X+C)/2^K).                  (13)

Its degree is n, and finite-window stability proves
v2(Q_n(N))=nK+V_(n,d), with Q_n(N) nonzero. Coefficient expansion gives

    ||Q_n||_1<=||P_n,d||_1 max(2^K,A+C)^n,
    v2(Q_n(N))-log2||Q_n||_1
      >=V_(n,d)-log2||P_n,d||_1-n log2 Lambda,
    Lambda=max(1,(A+C)/2^K)<=2(3/2)^s.                 (14)

Complete primitive division of Q_n cannot decrease this surplus:
its dyadic content cancels and its odd content improves it.
If n tends to infinity through multiples of three, d=o(n) and
s=o(n^2), equations (12)-(14) give a positive cubic lower rate.
But an integer polynomial nonzero at the same fixed positive integer
N always satisfies

    2^v2(Q_n(N))<=|Q_n(N)|<=N^n ||Q_n||_1.

The resulting upper bound n log2 N contradicts that rate. More
generally, if limsup d/n<=1/20 and limsup s/n^2<=1/100, combine
(12a) and (14), discarding the positive linear beta term. Since
gamma>1/45 and L-1<3/5, the lower limit of the transported surplus
divided by n^3 is at least

    1/45-(12/5)(1/20)^2-(3/5)(1/100)=23/2250>0.         (15)

The same integer upper bound contradicts (15). This proves the
explicit-constant version too, without resetting the original integer
when a new window is selected.

## A nonperiodic formal H1 family covered by the criterion

The window criterion is not limited to eventually regular tapes.
Here is an explicit example with infinitely many depth drops. Set
c_1=0. In block m>=1 put n_m=3m(c_m+1), prescribe the consecutive
reset depths

    m+ceil(j/3),   0<=j<=5n_m,

and put one even gap after each run, including the last. Start the
next block at depth m+1. Its shortcut start time is exactly

    c_(m+1)=c_m+(5n_m+1)(m+1)+phi(5n_m).

The initial depths satisfy m/n_m=1/[3(c_m+1)]->0, and
c_m/n_m^2->0. Thus (13)-(14) exclude a positive integer realizing
this entire tape. The downward jumps between successive blocks show
that it is not eventually a single affine ramp.

For completeness, it has formal H1. The reset-anchor scores
3d_j-2c_j strictly decrease inside a block, since the depth increases
by at most one while the time increases by d_j+1. They decrease at
the depth drops too. Hence every future-score maximum is finite.
Every sufficiently late reset depth is at least the block index,
which tends to infinity. The next-anchor comparison used below
forces every present-dominated remaining depth to tend to infinity.
The compatible dyadic series realizes the word, but is not being
called a positive ordinary integer. This is a genuinely nonperiodic
subclass reached by finite certificates, not a solution of L527.

There is also a sparse perturbation with no depth drops of large size:

    d_j=1+ceil(j/3)+1_(j is a positive power of 64), g_j=1.

Take K_m=64^m+2, n_m=9K_m for m>=1. Then K_m is divisible by
three, and the next defect at 64^(m+1) lies beyond K_m+5n_m=46K_m.
The block starting at K_m is an exact ramp of base depth 1+K_m/3.
Its shortcut start time is

    s_m=2K_m+phi(K_m-1)+m.

Consequently d/n_m tends to 1/27<1/20 and s_m/n_m^2 tends to
1/486<1/100. The explicit bounds exclude a positive integer realizer.
The depths tend to infinity and their linear growth gives finite
future-score maxima; the next-anchor inequality again proves formal
H1. The infinitely many defects prevent eventual equality with one
exact ramp. The regular windows, not the defective unshifted pencils,
are the certificates used here.

## Why formal H1 does not supply these windows

Let t_j be binary digit-sum parity and d_j=1+ceil(j/3)+t_j, with
unit gaps. Its compatible dyadic bank realizes these reset data.
The reset depths tend to infinity, and the start times grow
quadratically, so every future present-depth score is finite. Inside
run j, a state with remaining odd-run depth r can be present-dominated
only if it beats the next anchor, which is r+1 steps away:

    3r>=3d_(j+1)-2(r+1),  hence 5r>=3d_(j+1)-2.

This lower bound tends to infinity. The intervening even state is
dominated by the next anchor. Thus the formal word satisfies H1;
no positive integer realization is asserted.

An exact ramp starting at reset K would force

    t_(K+j)=t_K+ceil(K/3)+ceil(j/3)-ceil((K+j)/3).       (16)

The right side has period three in j. But every aligned pair of
Thue bits t_(2m),t_(2m+1) is complementary. Seven consecutive positions
contain three such complete aligned pairs; their starting positions
cover all residues modulo three. A period-three word would therefore
have to change bit at every edge of a three-cycle, which is impossible.
There is no exact ramp of seven consecutive reset depths. In particular
the required 5n+1-depth windows do not follow from formal H1.

Nor can even one internal depth defect simply be ignored in the fixed
polynomial. Take d_j=1+ceil(j/3)+1_(j=2n), with unit gaps, and rebuild
the unshifted mixed grid using its actual recurrence. At n=9 its
complete coefficient content at 3 is 70, below the periodic lower
bound Q_(9,1)=78 in (11)'s finite formula; its primitive (V,H) is
(1071,1098). At n=12 the corresponding numbers are 156<232 and
(2332,2501). These exact finite counterexamples are recomputed by
the evidence. They refute literal inheritance of the content bound,
not a weakened bound with a proved defect cost. A tape with only
finitely many defects is already covered by moving past the last
one and paying that fixed prefix in (13).

This failure leaves the height problem for genuinely nonperiodic
samples open. It does not rule out a theorem using positive-integer
realizability, a different selected family, or a separately proved
content estimate tolerating defects within a window. The multiplier
and sign controls preserve the algebra above; none deletes the
seed-seven root from its own determinant or excludes a cyclic bank
by treating it as this ramp.
