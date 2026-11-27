---
name: theory/g1_tower/L3442_gaussian_pencil_height/_proof
desc: Gaussian Pascal recursions identify the scalar rows, while unique valuation extrema give the exact ordinary-height requirement.
tags: []
sources: []
created: 2026-10-26T21:35:00Z
updated: 2026-10-26T21:57:57Z
---

# theory/g1_tower/L3442_gaussian_pencil_height/_proof

***

Use the parameters and ranges of the claim. Every Gaussian binomial
is the polynomial with nonnegative integer coefficients determined by
Pascal recursion; its constant and leading coefficients are one and
its degree is j(K-j). All identities in an indeterminate h are proved
before specializing h=(2/3)^8.

## A Gaussian Wronskian

For any K>=1 put

    E_K(w)=sum_j [K choose 2j]_h h^(j(j-1)) w^j,
    O_K(w)=sum_j [K choose 2j+1]_h h^(j^2) w^j.

Terms outside the Gaussian binomial's range are zero. The two forms
of Pascal recursion give

    E_K(w)=E_(K-1)(h^2 w)+w O_(K-1)(h w)
          =E_(K-1)(w)+h^(K-2)w O_(K-1)(w/h),
    O_K(w)=h O_(K-1)(h^2 w)+E_(K-1)(h w)
          =O_(K-1)(w)+h^(K-1)E_(K-1)(w/h).              (1)

Write

    Z_K(w)=E_K(w)E_K(h w)-w O_K(w)O_K(h w),
    W_K(w)=E_K(h^2 w)O_K(w)-h E_K(w)O_K(h^2 w).

The consecutive-coefficient identities are

    O_K(w)-h O_K(h^2 w)=E_K(h w)-h^K E_K(w/h),
    E_K(w)-E_K(h^2 w)=w(O_K(h w)-h^(K-1)O_K(w/h)).      (2)

Substitution gives W_K(w)=Z_K(w)-h^K Z_K(w/h).
Use the first forms of (1) at w and the second forms at h w.
The two mixed terms cancel in Z_K, giving

    Z_K(w)=Z_(K-1)(h w)
             +h^(K-1)w(W_(K-1)(w)-Z_(K-1)(w))
           =Z_(K-1)(h w)-h^(2K-2)w Z_(K-1)(w/h).       (3)

Starting at Z_0=1, Pascal recursion verifies from (3) that

    Z_K(w)=sum_(r=0..K) (-1)^r [K choose r]_h
                         h^((K-1)r-r(r-1)/2) w^r.

Finally, (1-h^(K-r))[K choose r]_h
=(1-h^K)[K-1 choose r]_h, so

    W_K(w)=(1-h^K) sum_(r=0..K-1) (-1)^r
                 [K-1 choose r]_h h^((K-1)r-r(r-1)/2) w^r. (4)

This is an exact polynomial identity, not an extrapolation from
evaluated determinants.

## The normal pair and its adjacent release

Let Q0^t,Q1^t be the claim's basis and put

    B_t=Q0^t(1)=-h^(m-t) O_K(w_t),
    A_t=Q1^t(1)=E_K(w_t)/c,    delta_t=A_t-B_t.

These A_t,B_t are unconstrained multiplier values; below,
(A_t^*,B_t^*) denotes a released raw evaluation pair.

The normal combination is delta_1(Q0^0,Q1^0)
-delta_0(Q0^1,Q1^1). Its common multiplier value is

    A_1 B_0-A_0 B_1
      =h^(m-1) W_K(z h^(2m-2))/c.                     (5)

By (4), this is kappa times the value of the scalar multiplier
in the statement at l=m, where

    kappa=h^(m-1)(1-h^K)/c.                           (6)

To identify its numerator as well, temporarily regard z as a formal
variable, keeping c fixed. Its normal truncated numerator has degree
at most m+N-1 in z. The cancellation described next makes its error
start in z-degree at least m+2N. The scalar numerator is the
truncation of the same denominator times F_0+c F_1 below degree
m+N. Thus the numerators also differ by exactly kappa. Primitive
normal pairs coincide, including full evaluated content.

Here is the cancellation calculation. On the nodes y_r=h^(-r),
-1<=r<=2N, put

    d_r^t=y_r^(t-m)/product_(s!=r)(y_r-y_s),
    c_t=(-1)^K h^(t-m+K(K-1)/2)/product_(i=1..K)(1-h^i).

The displayed Q0^t,Q1^t equal the barycentric coefficients

    d_(2j)^t z^j h^(-j(j+1))/c_t,
    d_(2j-1)^t (zh)^j h^(-j(j+1))/(c c_t).

For k>=N, their product coefficient, divided by
z^k h^(k(k-1)), is

    (1/c_t) sum_r y_r^(k+t-m)/product_(s!=r)(y_r-y_s).  (7)

The sum vanishes for exponents 0,...,K-1. The normal pair therefore
cancels k=m,...,m+2N-1. Each product coefficient has z-degree k
before multiplication by a delta polynomial of degree at most N,
which also justifies the formal-z argument following (6).

For the released combinations let U_ij denote delta_j Q^i-delta_i Q^j,
with both multipliers included. There is the exact identity

    delta_1 U_02=delta_2 U_01+delta_0 U_12.             (8)

The basis t=1,2 at m is exactly the basis t=0,1 at m-1. Its
coefficient at k=m-1 vanishes by (7). Hence U_12 evaluates to the
normal pair v_(m-1), regardless of whether truncation is below m
or below m-1. Section below gives v2(delta_t)=-11. The raw common
values of U_01 and U_12 have valuations 8m-19 and 8m-27,
respectively; U_02 also has valuation 8m-27. Their numerators have
the same respective valuations. Dividing (8) by full evaluated
contents therefore gives

    p_0=u 2^8 v_m+v v_(m-1),     u,v in Z_2^*,
    p_1=v_(m-1).                                       (9)

The signs are fixed by positive second coordinates. This proves the
claimed Z_2 span and, equivalently for finite-index integer row
modules, equality after odd saturation. It does not assert equality
of the two unsaturated integer images or a raw-height bound after
lifting from one to the other.

## Exact dyadic normalization

Each G_j is a dyadic unit. The unique least terms give

    v2(B_t)=8(m-t),    v2(A_t)=v2(delta_t)=-11.

In the common value of U_t2, t=0,1, the two summands have different
valuations; thus its valuation is s=8m-27. For the remainder in
(7), the first nonzero term of U_t2 occurs at

    k0=m+2N-1,    S(k)=8k^2+17k,

and belongs to basis 2. Its first moment is one. Subsequent moments
are complete homogeneous polynomials in the y_r; their unique
least-valuation term uses only h^(-2N), so the degree-l moment has
valuation -16Nl. This proves that later terms have strictly larger
valuation than the first one. After subtracting s the exact error is

    E=S(k0)-4K(K-1)
     =8m^2+(32N+1)m+16N^2-6N-9.                        (10)

In particular E>0 and f is a dyadic unit, so both coordinates have
valuation s before normalization. The same argument for the normal
pair at l gives

    E_normal(l)=8l^2+(32N+17)l+16N^2+26N.

Its second coordinate is an odd integer. Adjacent normal errors are
distinct, and E_normal(m-1)=E. Their cross determinant therefore
has valuation E. Equation (9) adds exactly eight to this valuation
for the released primitive pencil. In particular both images have
rank two at every order.

## Exact ternary normalization

For l=m-t define

    J_B(t)=8N^2+16lN+23N+8l,
    J_A(t)=8N^2+16lN+31N-10,
    J_P(t)=8l^2+7l+16N^2+24N-7.                       (11)

The unique largest ternary denominator of B_t and A_t is at j=N.
Their denominator exponents are J_B(t),J_A(t); their difference is
8(l-N)+10>0. Thus delta_t has denominator exponent J_B(t) as well.

Let P_t be the truncated numerator of the unconstrained basis.
For N<=k<l, the negative barycentric moment in (7) is

    (-1)^K H_(l-k-1)(y_r^(-1))/product_r y_r.

Here H_a is the complete homogeneous polynomial of degree a. Its
unique least ternary term uses h^(2N), so its valuation is -16Na.
Also v3(c_t)=8(l+K). Consequently the denominator exponent of the
coefficient at k is

    8k^2+(15-16N)k+(16N+8)l+16N^2+8N.                (12)

It strictly increases for k>=N, reaching J_P(t) at k=l-1.
For l<=k<m the coefficient vanishes by (7). For k<N the largest
possible denominator is that of the Q0 term with j=k. Its maximum
is at k=N-1, and its exponent is

    8N^2+39N-31+16lN-8l.

It is smaller than J_P(t) by
8(l-N)^2+15(l-N)+24>0. The restriction m>=N+3 ensures l>=N+1
for all three bases. Thus P_t has exact valuation -J_P(t).

The raw denominator of U_t2 is A_2 B_t-A_t B_2. Its two terms
have denominator exponents differing by 8(2-t)>0, so its exponent
is J_B(t)+J_A(2). The raw numerator is delta_2 P_t-delta_t P_2.
Its first term has the larger denominator: the exponent difference
is 32(m-N)-34 for t=0 and 16(m-N)-25 for t=1, both positive.
Its exact exponent is therefore

    J_t=J_B(2)+J_P(t).                                 (13)

The numerator denominator exceeds the second-coordinate denominator
by 8(m-N)^2+7(m-N)-13 for t=0 and
8(m-N)^2-9(m-N)-4 for t=1, again positive. Thus 3^J_t clears both
raw coordinates and leaves the numerator prime to three. Their
gcd has exact dyadic valuation s=8m-27 and no ternary factor.
This proves that the C_t in the statement is an integer prime to six.

## The guaranteed odd divisor

The coefficient difference between bases t and 2 contains
[K choose k]_h(h^((2-t)k)-1), with k=2j+1 or 2j. Use

    (1-h^k)[K choose k]_h=(1-h^K)[K-1 choose k-1]_h.

Every such difference is divisible by 1-h^K over Z[h,h^(-1),z,c^(-1)].
The same is true of delta_t-delta_2 and hence of U_t2. For t=0
the difference contains the additional factor 1+h: if k is odd it
divides 1+h^k; if k is even it divides [K-1 choose k-1]_h, as follows
by pairing factors in the Gaussian finite product at h=-1.
Since K is odd, 1+h and 1-h^K are relatively prime over Q[h], and
their product divides these integer polynomials.

After specialization, all remaining denominators are powers of two
and three. Hence A_K=3^(8K)-2^(8K) divides C_t, and A_K(3^8+2^8)
divides C_0; those two odd factors are coprime. These are lower
divisors, not upper bounds on full evaluated content.

## Keeping all three actual pairings

The raw matrix with rows (P_t,B_t,delta_t), t=0,1,2, has the exact
determinant

    D=z^k0 h^(k0(k0-1)+2m-3-K(K-1)/2)
          (1-h^K)^2 product_(j=1..K-1)(1-h^j)/c,
    k0=m+2N-1.                                        (14)

To prove it, work again with formal z. Replacing delta_t by A_t does
not change the determinant. Its degree is at most m+2N-1, since
P_t has degree at most m-t-1 and B_t,A_t have degree at most N.
Replace the first column by minus the remainders
R_t=B_t F_0+c A_t F_1-P_t. Formula (7) shows that R_t starts at
z-degree m+2N+1-t. Hence the determinant has order at least k0
and must be a single monomial. Only R_2 contributes at that order.
Its leading coefficient is h^(k0(k0-1))/c_2; the remaining minor
at z=0 is h^(m-1)(1-h^K)/c. Since K is odd, substitution of c_2
gives exactly (14). This also proves D is nonzero.

All three raw pairings U_01,U_02,U_12 have integer primitive
evaluations v_m,p_0,p_1. Their pairwise minors equal, up to sign,
delta_t D before normalization. At primes other than two and three,
the factor of D is exactly

    A_K^2 product_(j=1..2N) A_j,
    A_j=3^(8j)-2^(8j).

Every pairing's content contains A_K. Consequently the odd part
of each primitive minor divides delta_t's numerator times
product_(j=1..2N) A_j. Taking the gcd of all three minors proves

    Omega divides G product_(j=1..2N) A_j,             (15)

with G as in the statement. This step retains the full contents;
the known lower divisor is used only in the valid direction.

The pair v_m,v_(m-1) has exact dyadic cross valuation E, whereas
p_0,p_1 has E+8. All three rows have common error precision E,
so the index's exact dyadic exponent is E. Put s=m-N-1. The
ternary valuations of their second coordinates, from (11)-(13), are

    v3(b(p_1))=8s^2+7s-5=:U,
    v3(b(p_0))=8s^2+23s+2>U,
    v3(b(v_m))=8(s+1)^2+7(s+1)-5>U.

Their first coordinates are units modulo three. Thus all minors
are divisible by 3^U and the adjacent scalar minor has exact
valuation U. This proves the asserted complete index shape.
No assertion G=1 is used; for example the actual parameters
N=9,m=18 have 13 dividing all three delta numerators.

## Ordinary height with the full content retained

Set H=h^(m-2). The elementary product bound
product_(j>=1)(1-h^j)>=1-h/(1-h)>1/2 shows every Gaussian
coefficient has real value below two. Since h,z,c<1/16 and
1/c<32, the positive sums E_K(w_t),O_K(w_t) lie between one
and three. Moreover w_t<=w_2. The common raw value is

    B_t^*=H/c [E_K(w_t)O_K(w_2)
                         -h^(2-t)E_K(w_2)O_K(w_t)].

Thus (1-9h)H/c<=B_t^*<=9H/c, in particular it is positive
and at most 288H. The positive real value f_real=F_0(1)+cF_1(1)
is below two. It is used only for a real estimate and is not
identified with any purported rational dyadic value.

For k>=m, the absolute product coefficients of each unconstrained
basis are at most

    4(N+1) z^k h^(m^2-3+6(k-m)).

Indeed at k=m the exponents in the two ladders are respectively
2j^2+(1-2t)j+m^2-t and 2j^2-(2t+1)j+m^2, both at least m^2-3.
Their increments in k are at least six because k-j>=m-N>=3.
Summing this bound shows each real remainder has absolute value
at most H/2. Also |delta_t|<100. The raw numerator of U_t2 is
B_t^* f_real minus its remainder, so it has absolute value at most
2 B_t^*+100H. We obtain the generous uniform bounds

    H <= |A_t^*|+243|B_t^*| <= 2^20 H.                 (16)

Multiply by 3^J_t/(2^(8m-27) C_t). Since
h^(m-2)=2^(8m-16)/3^(8m-16), (16) is exactly

    2^11 3^(J_t-8m+16)/C_t <= |a_t|+243|b_t|
        <= 2^31 3^(J_t-8m+16)/C_t.                    (17)

At m=2N the two exponents of three in (17) are
88N^2+29N-7 and 88N^2-3N-6, whereas (10) is
112N^2-4N-9. The coefficient 88 log2 3-112 is positive.
Thus the individual-generator route needs quadratic logarithmic
content beyond the known Gaussian divisor. Nothing here bounds that
extra content from above or excludes short escaping combinations.
