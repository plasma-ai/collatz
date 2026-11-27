---
name: theory/g1_tower/L3983_cofinal_critical_faces/_proof
desc: Dyadic resolvent arithmetic and characteristic-two continued fractions settle both prime faces on an infinite critical selection.
tags: []
sources: []
created: 2026-10-29T03:14:08Z
updated: 2026-10-29T03:14:08Z
---

# theory/g1_tower/L3983_cofinal_critical_faces/_proof

***

Use the complete Thue--Morse source after the original prefix 1110:

    epsilon_n=popcount(n) mod 2, E_n=sum_(j<=n)epsilon_j,
    r=2/3, q=2^10/3^8, C=16r^7,
    c0=-51/5, c1=(56/5)(32/27)^5,
    z0=2^38/3^27, z1=(32/27)z0,
    f_n=r^E_n q^binom(n,2)(c0 z0^n+c1 z1^n),
    xi=-(35+C sum_(n>=0) f_n)/27,
    alpha_k=35+C sum_(n<2k) f_n, A_k(X)=27X+alpha_k,
    nu(k)=v2(A_k(xi))=20k^2+67k+11+epsilon_k,
    b(k)=16k^2+37k, v3(alpha_k)=-b(k).

The source sum is two-adic. Its word is
1^(7+5i+epsilon_i)0(11010)^(5+i), for i>=0, after 1110.
[[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_index|L3969 identifies these complete coefficients with that literal word]].
All polynomials use the same original variable X. All results below are
author-recorded. No assertion about arbitrary H1 words is implicit.

For a>=0,N>=2 put

    D_(N,a)(X)=det(q^(-4 binom(a+i+j,2)) A_(a+i+j)(X)),
    S=sum_(i=0)^(N-1)binom(a+2i,2), m=a+N-1,
    k2=min_coeff v2(D)=-40S, k3=min_coeff v3(D),
    C6=gcd_coeff(2^(-k2)3^(-k3)D),
    P(X)=2^(-k2)3^(-k3)D(X)/C6, H=v2(P(xi)).

Here C6>0 is coprime to six and P is fully primitive, up to sign.
[[theory/g1_tower/L3981_two_prime_complete_price/_index|L3981 supplies the conditional binary and ternary faces]].
The binary face is valid also at a=0, since its first omitted tail
mode is still at least 28 binary places later. When W_(a,N) has
binary valuation below 28+10a, it gives
H=40S+87Nm+11N+v2(det W_(a,N)). For a>=1, ternary valuation
below ten of W_(a-1,N-2) gives the coefficient formula in L3981.

## Exact dyadic residual arithmetic

Put t_n=(-1)^epsilon_n, T_N=(t_(i+j)),
D_N=(t_(i+j+1)-t_(i+j)), W_(0,N)=(5J_N+T_N)/2, where J_N is
the all-ones matrix. Here D_N is a numerical difference matrix,
not the pencil D(X). Take N=2^m.

### Dyadic resolvent recurrence

Even/odd permutation and the unit triangular operation adding each
even row to the corresponding odd row, and likewise on columns, give

    T_(2N) -> diag(T_N,D_N),
    D_(2N) -> [[-2T_N,D_N],[D_N,0]].               (K)

Both transformations send the all-ones vector to (1,2). Consequently

    det T_(2N)=det T_N det D_N,
    det D_(2N)=(-1)^N (det D_N)^2.

Starting with T_1=(1),D_1=(-2), these determinants have absolute
values 2^(N-1) and 2^N. The sign of det T_N is negative only at N=2.

Let F_N(z)=1^t(T_N+zD_N)^(-1)1, as a rational function. Schur
complement in (K) gives, with b_N=1^t D_N^(-1)1,

    F_(2N)(z)=4b_N+(1-2z)F_N(-z^2/(1-2z)).       (L)

Set z=1/(1-w). The map -z^2/(1-2z) becomes 1/(1-w^2).
There are exact integer polynomials R_N of degree N-1 such that

    F_N(1/(1-w))=(1-w)R_N(w)/(1+w^N),
    R_1=-1,
    R_(2N)(w)=[2R_N(1)(1+w^(2N))
                 -(1+w)^2 R_N(w^2)]/(1-w).       (M)

The numerator vanishes at w=1, so the division is exact over Z.
These R_N(w) encode a numerical residual resolvent; they are not
polynomials in the original X. Their height bound below does not
bound the height of the complete source pencil P(X).
Also b_N=R_N(1)/2 and a_N:=F_N(0)=-lead(R_N), whence

    a_(2N)=a_N+2R_N(1),
    R_(2N)(1)=8R_N'(1)-4(N-1)R_N(1).             (N)

R_2=w-1. Induction gives R_N(1)==0 modulo eight and
a_N==-1 modulo sixteen for every dyadic N>=2. The determinant lemma
therefore gives

    det W_(0,N)=sign(det T_N)(1+5a_N)/2,
    v2 det W_(0,N)=1,  N=2^m>=2.                 (O)

This is an actual nonzero determinant, not a rank lower bound.
The recurrence also gives

    ||R_(2N)||_1 <=16N ||R_N||_1,
    log2 |det W_(0,2^m)| <=(m^2+7m)/2+log2(3).   (P)

Indeed the numerator in (M) has norm at most 8||R_N||_1 and
division by 1-w costs at most its degree 2N. This proves the
logarithm-squared height bound and corresponding prime-valuation
bound, without inferring a constant ternary valuation.

At start zero the complete critical pencil consequently has, at every
dyadic order N>=2,

    H=(80N^3+81N^2-128N)/3+1.                    (Q)

The entrywise tail error starts at valuation 28, while (O) is one,
so the conditional binary face of L3981 applies with its residual
condition discharged. The
four full source tests N=2,4,8,16 have gains 7.631897,-46.489655,
-1486.143940,-19306.236788; all have positive coefficients and C6=1.
These finite losses are not an all-order bound on C6.

### An infinite ternary-unit selection

**Proved:** infinitely many m>=1 have

    3 does not divide det W_(0,2^m).              (R)

Suppose instead that all sufficiently late determinants are divisible
by three. Formula (O), as an integer determinant identity, gives
a_(2^m)==1 modulo three. The first recurrence (N) then forces
R_(2^m)(1)==0 modulo three at every sufficiently late m. These
polynomials are nonzero modulo three, since their leading coefficient
is -a_(2^m)==-1. If a nonzero R_N has multiplicity d>=1 at w=1
over F_3, the recurrence (M) with R_N(1)=0 lowers that multiplicity
by exactly one: w -> w^2 is unramified at 1, (1+w)^2 is a unit,
and division removes one factor 1-w. A finite multiplicity cannot
decrease forever. This is a contradiction. In particular a good m
can be found after every starting m; (M) is an exact selection rule.

The full polynomial recurrence was checked through m=15, with direct
rational matrix inverses and determinants through N=64. Exact Taylor
jets at w=1 modulo 3^20 extend the ternary first test through m=96
without constructing matrices of size 2^96. The observed maximum is
two, NOT a proved upper bound. In fact m=39 already gives valuation
two, refuting the tempting extension of the early valuation-at-most-one
pattern. The exact jet recurrence reproduces this counterexample
from the retained parameters.

### Start-one binary parity at every order

**Proved:** det W_(1,n) is odd exactly when

    n == 0,3,4,5 modulo six.                     (S)

Here is a self-contained derivation. Work over F_2, put
f_n=3-epsilon_n modulo two and F(z)=sum f_n z^n. The TM equations
give

    F(z)=(1+z)F(z)^2+z/(1+z^2).

Writing (1+z)F=1+B and x=1/z gives B^2+B=1/(x+1). Let y=1/B
be the Laurent branch y=x+O(x^-1), and v=y+1. Then

    y^2+(x+1)y+(x+1)=0,
    (y+x)v=1,  v=x+1+1/v.

The Laurent series for the shifted moments is
g(x)=F(1/x)-1=sum_(j>=0) f_(j+1)x^(-j-1). Its reciprocal is

    1/g=x^3+x+1+x/v^2.

The successive complete quotients after its polynomial part are

    v^2/x,
    x v^2/y^2,
    y^2/x,
    x v^2=x^3+x+x/v^2,

and then v^2/x repeats. Their polynomial parts are x,x,x,x^3+x.
Thus the continued fraction of g has denominator degrees
3,4,5,6,9,10,11,12,... . All these identities were checked exactly
in F_2[x,y]/(y^2+(x+1)y+(x+1)); in particular
(v^2+x^2)v^2=y^2 is the identity used at the second quotient.

To recall why the denominator degrees give Hankel nonsingularity,
write g=sum s_j x^(-j-1). The system for a monic Q of degree n
with Qg minus its polynomial part of order at most x^(-n-1) has
coefficient matrix (s_(i+j))_(i,j<n). A continued-fraction
convergent of denominator degree d_k has this error of exact
degree -d_(k+1). At n=d_k it supplies the required solution, and
any lower-degree homogeneous solution has zero polynomial cross
determinant with it, hence is zero by coprimality. If
d_k<n<d_(k+1), that convergent itself is a nonzero homogeneous
solution. This proves the criterion, and therefore (S).

Exact binary Gaussian elimination checked (S) for n=1,...,128 and
n=130,258. These are tests of the written continued-fraction proof.

## A cofinal critical family with both prime faces settled

Select the infinite set of m>=1 satisfying (R), and take

    a=1, N=2^m+2, p=-40, ell=32.

Since N is 0 or 4 modulo six, (S) gives omega2(1,N)=0.
The ternary Schur residual of L3981 has order N-2=2^m and
start zero, so (R) gives omega3(0,N-2)=0<10. Thus, without an
irrationality or empirical-rank premise,

    H=(80N^3+201N^2+13N)/3,
    k3=-37N^2-38N+31,
    eta2=0, eta3=16N^2-38N+31.                  (T)

All source values here are proved nonzero. Every coefficient has
been pulled to the original X and all head terms remain in k3.
These statements settle the binary and ternary cancellation inputs
on a cofinal selection, not on every start or order.

There is also a uniform real norm comparison. The inequalities
c0+c1>0 and z1>z0>0 make every block summand positive. Since
C<1 and c1/(1-z1)<29, every head satisfies 35<=alpha_k<64.
After diagonal normalization the Gaussian matrix has
off-diagonal entries q^(2(i-j)^2), and the head matrix has entries
bounded by (64/35) times these. Since q<4/25, their row sums are
less than 1/16 and 1/8 respectively. Both matrices are positive
definite. The generalized eigenvalues mu of the head against the
Gaussian matrix therefore obey

    27 < 35(7/8)/(17/16) <= mu
       <= 64(9/8)/(15/16) < 81.

The roots of the pencil are -mu/27. Every primitive coefficient
has the same positive sign, and, writing E_N for log2(norm/leading),

    N < E_N < 2N.                               (U)

This comparison also covers start zero in (Q). It retains a genuine
integer-root guard, not a small value at a negative real source.

For the selection (T), set l=log2(3),
S=N(N-1)(4N+1)/6, and

    V_N=-sum_(d=1)^(N-1)(N-d)log2(1-q^(4d)).

Then 0<V_N<N/100, and the exact ordinary-height identity is

    H-log2||P||_1 = log2 C6
       -(64l-80)N^3/3 +(67-21l)N^2
       +(13-107l)N/3 +31l +V_N-E_N.              (V)

Indeed the leading coefficient has logarithm
l(32S-k3+3N)-V_N-log2 C6, and (U) supplies the full coefficient
norm. The inequality for V_N follows already from q<1/4 and
-log2(1-u)<=2u for 0<=u<=1/2.

**Exact remaining selected-pencil gap:** obtain a cofinal lower bound
on C6 that pays (V), or prove that this selected family cannot do so.
Binary or ternary excess valuation cannot supply the missing cubic
gain on this selection; their contributions are now explicit.
A subcubic log2 C6 loses eventually. The needed cubic coefficient
is (64log2(3)-80)/3, about 7.14587. Since C6 divides

    product_(d=1)^(N-1)(3^(32d)-2^(40d))^(N-d),

this demands asymptotically about 4-5/log2(3), or 84.5 percent, of
the maximal Vandermonde logarithmic content, with lower-order terms
still paid. No such dividend or upper bound is proved here.

Fresh complete-price tests at N=4,6,10,18 agree with (T) and (U):

| N | H | k3 | gain | C6 |
|---|---:|---:|---:|---:|
| 4 | 2796 | -713 | -83.615307 | 1 |
| 6 | 8198 | -1529 | -602.904024 | 1 |
| 10 | 33410 | -4049 | -4262.318565 | 1 |
| 18 | 177306 | -12641 | -31668.540900 | 1 |

[[theory/g1_tower/L3982_affine_mode_image/_index|The affine primitive image of L3982]] escapes this selected
determinant bill. Its exact reduction to specialized irrationality
explains why that success is not an unconditional supplier either.

## Integrality and controls

For a positive integer M and nonzero integer polynomial P(M),
v2(P(M))<=log2||P||_1+deg(P)log2 M. The same M must realize every
prefix. A formal two-adic word or independently chosen finite realizers
does not satisfy that requirement. The special TM identities are extra
hypotheses, not consequences of recurrent deep pd anchors.

The root Delta(s)=9(s-7)/4096 remains an actual zero at seven.
Reflection to 3x-1 changes the signs of constants and can turn a
negative-root guard into a positive root; its cycle 5,7,10,5 is retained.
Replacing three by five changes both prime costs and multiplier
coefficients; the cycle 1,3,8,4,2,1 does not satisfy this growing grammar.
No ternary formula is asserted for multiplier five. Exact-zero source
forms are not actual-nonzero certificates, even when a negative rational
source admits a positive-coefficient zero such as X+1.
