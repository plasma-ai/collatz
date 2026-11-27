---
name: theory/g1_tower/L3345_sheared_carry_image/_proof
desc: |
  A leading-coefficient divisibility bound makes band deflation sublinear; weighted derivatives retain the height gain and a unique tail valuation certifies a nonzero value.
tags: []
sources: []
created: 2026-10-26T23:21:48Z
updated: 2026-10-27T00:12:25Z
---

# theory/g1_tower/L3345_sheared_carry_image/_proof

***

The norm is the sum of absolute coefficients. The source records every
even step separately; repeated odd ordinals s_j remain present. All
polynomials use the original bank kappa M, without restarting it.

## Counting in a band

Write A=sum a_(i,l)x^i q^l on Sigma. A term in the coefficient
of x^e q^k has e=i+j and k=l+s_j. Therefore

    e-lambda*k-c=(i-lambda*l-c)+(j-lambda*s_j).

For fixed k the possible integers e lie in an interval of length
at most 2D+delta_k. This proves the stated bound on m. Each
scalar equation has coefficients zero or eta and contains at most
J+1 distinct unknowns. Distinctness uses the different x-exponents
j, even when s_j is repeated. It need not contain at most n+1
unknowns.

There are (B+1)^v arrays in {0,...,B}^v and at most
((J+1)B+1)^m images. The hypotheses give

    ((J+1)B+1)^m <= (J+2)^m B^m <= B^v < (B+1)^v.

The difference of two colliding arrays gives nonzero A with
||A||_1<=vB. Put C_0=[A f_x]_(q-degree<=n). Then
A f_x-C_0 vanishes through q-degree N-1.

## The two specialization factors

Use the integral x-2 deflation from L3344 until A_1(2,q) is
nonzero. It preserves the coefficient norm. It also preserves the
band: for each nonzero q-column, multiplication by x-2 preserves
its least x-exponent, and division reduces its greatest x-exponent.
Thus every surviving column remains inside its original interval.
Let L=||A_1||_1<=vB, P_0=A_1(2,q), and C_1=C_0/(x-2)^t
specialized at x=2. Equivalently C_1=[P_0 f_2]_(degree<=n).

Let r be the largest common multiplicity of 2-aq in P_0,C_1.
L3344's integral rational-point deflation gives

    P=P_0/(2-aq)^r,       C=C_1/(2-aq)^r.

The quotient pair is integral, has degrees at most n-r, and its
point image is nonzero. Also Pf_2-C is a polynomial divisible by
q^N: division has order zero over the formal series ring over Q, and the quotient is an
integer polynomial. No dyadic precision is lost.

The useful multiplicity bound comes from the highest nonzero
q-column d of P_0. If its smallest allowed x-exponent is b,
its coefficient has the form 2^b h with h a nonzero integer and

    |h| <= 2^(2D)L.

Its divisibility by (2-aq)^r forces a^r to divide 2^b h.
Since a is odd, a^r divides h. Consequently

    a^r <= |h| <= 2^(2D)L <= 2^(2D)vB.                (1)

This argument does not require a bound on the first q-exponent.
It works at every allowed slope, including the endpoint
lambda=log2(a/2).

## Weighted evaluation and derivatives

For a polynomial H(q)=sum h_k q^k put
W_q(H)=sum |h_k|q0^k, where q0=2/a. Define

    W_A=sum |a_(i,l)|2^i q0^l

using A_1. Since 2^i q0^l is at most
2^(c+D)(2^(1+lambda)/a)^l, it is at most 2^(c+D).
Truncation and the triangle inequality give

    W_q(P_0)+W_q(C_1) <= W_A(1+S_n)
                         <= 2^(c+D)L(1+S_n).          (2)

For a polynomial H of degree at most n divisible by (2-aq)^r,
differentiation at q0 gives

    |(H/(2-aq)^r)(q0)|
      = |H^(r)(q0)|/(a^r r!)
      <= 2^(-r) binom(n,r) W_q(H).                   (3)

Clearing the quotient pair by a^(n-r), applying (2)-(3), and
using kappa>=1 gives the stated W. The point image is nonzero,
so F is a nonzero polynomial, though F(M) may be zero.
The order-N relation and the compatible bank congruence imply
2^N divides F(M). If M>=1 and F(M) is nonzero,

    2^N <= |F(M)| <= M||F||_1 <= MW.

For full coefficient content g=2^u g_odd, division by g changes
the value precision by -u and the height by -log2 g. The margin
therefore improves by log2 g_odd. This is the complete-content
calculation of L3344, not a statement about endpoint content.

One may also use the universal inequality
binom(n,r)/(2a)^r<=(1+1/(2a))^n. At a=3 this gives a clearing
base 7/2 for any r. The sharper consequence below uses (1) to
recover the base 3 when the band width is sublinear.

## Explicit sublinear-width parameters

Set c=D as in the statement. Each q-column then has the
unclipped interval [lambda*l,lambda*l+2D], containing at least
2D integers. Thus v>=2D(n+1). Also N-n-1<=theta*n and
theta(delta+2)<=(1-theta)D, so

    m <= theta*n(2D+delta+2) <= (1+theta)Dn,
    v-m >= (1-theta)Dn+2D > 0.

The exponent chosen for B is at least m/(v-m), proving its
power inequality. Under delta=o(n) and J=O(n), D=o(n),
log2(vB)=O(log n), and (1) gives r=o(n). The elementary bound
binom(n,r)<=(en/r)^r for r>0 shows
log2 binom(n,r)=o(n); the r=0 case is immediate. Substitution
in W proves the claimed leading margin. In particular no
o(n/log n) width assumption is needed.

For the positive 3x+1 map use Y_t=x_t+1. If s_t is the odd
count before t, put Z_t=2^t Y_t/3^(s_t). Odd steps leave Z
unchanged; at an even step e,

    Z_(e+1)=Z_e(1+1/Y_e),       Z_(e+1)-Z_e=2^e/3^(s_e).

For distinct positive integer states the Y_e are distinct positive
integers. Sorting the at most t even-step values bounds the product
by product_(h=1..t)(1+1/h)=t+1. Hence

    Z_t<=Y_0(t+1),       2^t<=3^(s_t)Y_0(t+1).         (4)

Let t_N be the time just after the Nth odd step. Its earlier
even steps are exactly j=0,...,J, so t_N=N+J+1. From (4),
t_N=O_(Y_0)(N+1), since log2(t+1)<=t/2 for t>=6.
Also S_n<=Z_(t_N)-Y_0<=Y_0 t_N. This supplies the two growth
hypotheses claimed for an injective positive integer orbit. It
does not bound delta. A limiting even-to-odd ratio does give
delta=o(n) at its limiting slope; existence of that ratio is
not asserted for H1.

## Weighted precision survives rational-point deflation

Assume c=D and retain the full infinite source at the same bank.
After x-2 deflation, every coefficient p_l of P_0 satisfies
v2(p_l)>=ceil(lambda*l). The leading coefficient -a of 2-aq
is a dyadic unit. If H=(2-aq)Q, backwards coefficient division gives

    Q_l=-sum_(h>=0) 2^h H_(l+h+1)/a^(h+1),

a finite sum in the dyadic rationals. Hence
v2(H_l)>=lambda*(l+b) for every l implies
v2(Q_l)>=lambda*(l+b+1). Repeating r times proves

    v2(P_l)>=ceil(lambda*(l+r)).                     (5)

This proof uses backwards division, not a geometric expansion evaluated
at its pole q=2/a. The latter would not converge.

Let E=J+1 be the number of source terms with s_j<N, and set

    gamma=min({0,E-lambda*N} union {j-lambda*s_j:s_j<N}).

The quotient remainder P f_2-C has no coefficient below q^N.
Each remaining elementary term has l+s_j>=N. If s_j<N,
its valuation is at least

    lambda*(l+r)+l+j+s_j
       >= (1+lambda)N+lambda*r+gamma.

If s_j>=N, then j>=E, and its valuation is at least
lambda*r+N+E, which has the same lower bound. Summing the
convergent dyadic tail and clearing the odd denominator proves

    v2(F(M)) >= ceil((1+lambda)N+lambda*r+gamma),     (6)

with infinity allowed at a root. This uses the complete source identity;
compatibility with only the finite source modulo 2^N would not suffice.
Since gamma>=-lambda*N, this bound is at least N. It does not
change W. The exact-root alternative and full content are retained.

## A finite nonzero-value certificate

Now let the source be infinite with s_j tending to infinity and
kappa M=-eta sum_(j>=0)2^j q0^(s_j) in Z_2. Let A be any
nonzero kernel polynomial and let C_0 be its degree-n truncation.
Every elementary remainder term has l+s_j>=N and value

    eta a_(i,l)2^(i+j)q0^(l+s_j),

of valuation v2(a_(i,l))+i+l+j+s_j. For each occupied coordinate
(i,l), the unique first eligible source term has valuation
v2(a_(i,l))+i+l+T(N-l): j+s_j strictly increases with j.
If these coordinate minima have a unique smallest value mu,
there is exactly one elementary term at valuation mu. All other
terms have larger valuation, so their convergent 2-adic sum has
valuation mu. Multiplication by the odd clearing a^n does not
change it. The resulting image at M is finite and nonzero.

The criterion is sufficient, not necessary, and applies to the
image before division by 2-aq. No counting argument above forces
its short output to meet this criterion. For a completely
primitive image, subtract the valuation of its full coefficient
gcd from mu.

## Controls

The algebraic construction and Newton test transport to eta=-1
with the constant coefficient of the image negated. The positive
3x-1 cycles give exact positive roots and no Newton certificate.
The same is true for the 5x+1 cycle control in its chart
Y=3x+1. The unweighted asymptotic window N<2n cannot exceed
n log2 5, so that budget gives no positive leading margin at a=5.
The weighted precision formula (6) transports literally; any useful
application must separately pay its slope, width and source costs.
The explicit multiplier input in the original positive leading
margin is log2 3<2.
The distinct-positive-integer argument in (4) is specific to its
stated positive-offset hypothesis. The seed-seven control still
has Delta(s)=9(s-7)/4096 and original bank M=1.
