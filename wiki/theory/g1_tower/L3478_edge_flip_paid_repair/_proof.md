---
name: theory/g1_tower/L3478_edge_flip_paid_repair/_proof
desc: A factored rank-one contact update gives the exact expensive primitive pair; shifting the constant-window order supplies a fully paid repair.
tags: []
sources: []
created: 2026-10-28T03:25:11Z
updated: 2026-10-28T03:25:11Z
---

# theory/g1_tower/L3478_edge_flip_paid_repair/_proof

***

Write v=U^7, m=4n, p=2n, d0=D_p, and use the source from the
statement. All bits before p and at or after 5n are arbitrary. For comparison
put a^0_k=q^binom(k,2)z^k and b^0_k=Uv^k a^0_k. In the contact range,
every source index is at least p. There

    b_k=U^(d0+1)b^0_k,
    a_k=U^(d0+1)a^0_k  for k>p,
    a_p=U^d0 a^0_p.

Thus only the entry at the first row and last column changes in the a
component, after removing the common factor. No earlier prefix is discarded
from the integral polynomial P.

## The unique double-contact polynomial

Associate to Q the polynomial R determined by

    Q_j=z^j q^(-j(j+1)/2) [X^j]R(X).

For the unperturbed a component, the coefficient at index k divided by
a^0_k is R(q^(-k)); the b component uses R(v^(-1)q^(-k)). The n b
contacts and the last n-1 a contacts therefore require R to be divisible by

    G(X)=product_(k=m+1)^(m+n-1)(1-q^k X)
         product_(k=m)^(m+n-1)(1-vq^k X).

These 2n-1 roots are distinct. Equality between the two root families would
require an integer t satisfying 36t=21, which is impossible. For degree at
most 2n, write R=G(A+BX). Define

    J=G(q^(-m))=(1-v) product_(s=1)^(n-1)(1-q^s)(1-vq^s),
    K=v^n q^(n(n-1))/8.

The remaining a contact is

    U J A + q^(-m)[U J-(1-U)v^n q^(n(n-1))]B=0.

Here the extra last-column coefficient is obtained from
a^0_(m-2n)/a^0_m=z^(-2n)q^(-2nm+n(2n+1)) and
[X^(2n-1)]G=-v^n q^((2n-1)m+n(n-1)). Since J is nonzero, the
solution space is exactly one line, with representative

    R=G[(J-K)-q^m J X].                                (1)

Let Q* be its associated polynomial and put

    B_bad=290n^2-46n-1+2d0,
    Q=3^B_bad Q*,   P=(QH)_<m.                         (2)

## Exact clearing and full primitivity

At two, J and J-K are odd units. The two summands in each nonconstant
coefficient of (1) have different valuations: the smaller one includes the
missing smallest root q^m. Hence Q* has exactly the same dyadic coefficient
valuations as the constant-window polynomial with all 2n roots. They are

    c_j=36[mj+floor((j-1)^2/4)-j(j+1)/2]+19j+21floor(j/2).

At three put T=29n^2-15n. Choosing the dominant denominator term in
each factor gives

    v3(J)=-T,   v3(J-K)=-T+2.                           (3)

For the second equality, after multiplication by 3^T the leading term of
J is -2^(21n+36n(n-1)). Every correction is divisible by 3^14. The
numerator of K is 2^(21n+36n(n-1)-3), so subtracting it leaves
-9*2^(21n+36n(n-1)-3) modulo 3^14. This also covers n=1.

Let Q^0 be the unscaled constant-window polynomial of L3477. For j<2n
the least-valuation coefficient of G uses the j largest three-denominator
roots and the constant J-K; exchanging one of them for q^m loses at least
14 denominator powers, more than the two powers in (3). At j=2n all
roots are used. Consequently

    v3(Q*_j)=v3(Q^0_j)-T+2,  j<2n,
    v3(Q*_(2n))=v3(Q^0_(2n))-T.

The actual paid denominator exponent b(m-1-j), with
b(k)=29binom(k,2)+32k+2D_(k+1)+2, exceeds the zero-tape exponent
by 2d0+2 for j<2n and by 2d0 for j=2n. L3477's exact maximum
deficit 261n^2-31n-1 therefore becomes

    261n^2-31n-1+T+2d0=B_bad.

The maximum is attained uniquely at j=2n. The next, odd-column maximum
is 15 lower; all other even-column maxima are lower too. Thus (2) is
integral in every paid coordinate W_j=2^c_j 3^b(m-1-j), all
u_j=Q_j/W_j are odd, and u_(2n) is also a three-adic unit. Every
coefficient of the full prefix P is integral, since b(k) is increasing.
In P_(m-1) the last-column term has three-valuation zero and every other
term has positive three-valuation. In particular P_(m-1) is a three-adic
unit.

There is no removable content at other primes. Work in Z[1/6]. The
polynomial G is primitive because its constant term is one. A common
nonunit divisor of J-K and q^m J would divide K, a unit in this ring.
Gauss's lemma makes (1) primitive over Z[1/6]. The coefficient
transformation to Q* multiplies each coefficient by a unit of that ring.
It preserves this assertion. Finally Q_0 is odd and P_(m-1) is a
three-adic unit. Hence the full integral pair (P,Q) has coefficient content
one. The paid u is primitive as well. Every other integral pair on the
double-contact line is an integer multiple of this pair.

## The obstruction is an exact price obstruction

The odd-coordinate guard from L3473 applies to the entire later tail,
with no condition on bits from 5n onward. Its error is nonzero and

    E_bad=v2(Q(1)H_2(1)-P(1))=414n^2-10n+3d0+3.        (4)

For the ordinary lower bound, q<1/512 and v<1/2. The elementary
inequality product(1-x_i)>=1-sum x_i gives J>0.49, while
0<K<=1/16. In particular J-K>1/4. Therefore

    ||P||_1+||Q||_1 >= Q_0 > 3^B_bad/4.                (5)

This bound is already larger than 2^E_bad for n>=2. Indeed 3^12>2^19
gives L=log2(3)>19/12, and

    B_bad L-2-E_bad
      =(290L-414)n^2+(10-46L)n-L-5+(2L-3)d0
      > (542n^2-754n-79)/12 > 0,  n>=2.

The last quadratic is positive at two and increasing thereafter. Integer
multiples cannot improve the gain, because v2(t)<=log2|t|. Thus even one
edge bit destroys positive gain for this double-contact line at every order
at least two. It is not a lower bound for the entire actual contact kernel.

## A shorter pair repairs the same tape

The constant-window computation permits a contact order r and start m to
be chosen separately. Suppose m>=2r+1 and the bits are constant epsilon
on [m-2r,m+r). Put d=D_(m-2r). With

    R_r(X)=product_(k=m)^(m+r-1)(1-q^k X)(1-vq^k X),
    Qhat*_j=(zU^epsilon)^j q^(-j(j+1)/2)[X^j]R_r,
    B(r,m)=b0(m-1)+29r^2+15r+2d+4epsilon r,
    b0(k)=29binom(k,2)+32k+2,
    Qhat=3^B(r,m) Qhat*,  Phat=(Qhat H)_<m,

all contacts at m,...,m+r-1 vanish. The three-deficit calculation of
L3477 uses the same two quadratics in floor(j/2), with n replaced by r;
its maximum is b0(m-1)+29r^2+15r. The extra d and epsilon terms
are exactly as displayed. The dyadic coefficient exponents are c_j with
this m and r, plus 3epsilon j. Hence the pair is fully integral, and the
last term uniquely dominates every later error coefficient. The comparison
with an even column 2(r-a) gains at least 36a^2+15a-6a; with an odd
column 2(r-b)+1 it gains at least 36b^2-21b-3(2b-1). These are
positive. They increase with the tail index. The complete error is nonzero
and has valuation

    E(r,m)=18m^2+36mr-18r^2+m-14r+3d+9epsilon r.        (6)

The full norm is less than 2*3^B(r,m). To check the uniform constant,
the jth coefficient before clearing is at most
binom(2r,j)(z q^(m-r-1/2))^j. Since m>=2r+1 and q,z<1/4,
2r z q^r<=r/(2*4^r)<=1/8; their sum is at most 8/7<4/3.
Combining this with H_R(1)<1/4 proves the stated full norm bound.
This argument pays for every earlier coefficient of Phat.

For the edge-flip tape choose r=n-1 and m=4n. The new constant window
is [2n+2,5n-1), d=d0+1 and epsilon=0. Formula (6) and the clearing
formula become

    E_good=414n^2-118n-1+3d0,
    B_good=261n^2-89n+15+2d0.                           (7)

Thus the paid gain is greater than

    (414-261L)n^2+(89L-118)n+(3-2L)d0-15L-2
      >= (414-261L)n^2+(85L-112)n-15L-2.              (8)

Here 0<=d0<=2n and 3-2L<0. The quadratic coefficient is positive
because 2^46>3^29. Using 19/12<L<8/5, the linear coefficient is
greater than 271/12 and the final loss is less than 26. The expression
is therefore positive for every n>=2 and tends to infinity.

If one tape has these windows for unbounded n and H_2(1)=a/b with
fixed integers a,b, b>0, then aQhat(1)-bPhat(1) is a nonzero integer.
It has valuation E_good+v2(b) and absolute size at most
(|a|+b)(||Phat||_1+||Qhat||_1). The unbounded gain in (8) is
impossible. This is a fixed-bank conclusion, not an assertion that the
windows occur along every formal binary tape or actual H1 orbit.

## Controls and remaining scope

The failed pair and its repair use the complete source, including the
unrestricted prefix and later bits. Full coefficient content is paid. The
repair changes both degree and the number of contacts; it does not assert
that the old one-dimensional line becomes cheap.

The growing, strictly convex binary clocks and a nonzero error certificate
are essential. A geometric source H(Y)=c/(1-rY) from a cyclic control has
affine valuation clock: a contact beyond degree Q forces Q(1/r)=0, so
QH-P=0 and the integer consumer has no nonzero input. The original
constant-bank 3x+1, 3x-1 and 5x+1 product controls are untouched, including
Delta(s)=9(s-7)/4096. Replacing three by five in the displayed clearing
budget gives 414-261log2(5)<0, so this sufficient norm argument does
not give a five-map contradiction.

An interior change need not leave a sufficiently long constant subwindow.
The full nonconstant-source price and the arbitrary-H1 selector are open.
