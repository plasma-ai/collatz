---
name: theory/g0_cycles/L2919_explicit_one_sided_log_bound/_proof
desc: "Exact denominator clearing, positive residues, explicit real integral estimates and a one-sided integer transfer."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2919_explicit_one_sided_log_bound/_proof

All logarithms are natural. The elementary least-common-multiple estimate
used below is proved in [lcm.md](lcm.md):

    log lcm(1,...,P) < (28/25)P,  P>=16384.           (1)

There is no ineffective constant or external logarithm theorem in the proof.

## An integral construction with exact denominators

Let P be a positive multiple of 2048, and put

    (r1,r2,r3)=P(507,512,517)/1024,
    (c1,c2,c3)=(1176,1200,1225),
    R_i(x)=x^2-70x+c_i,
    F_P(x)=prod_i R_i(x)^r_i/[x^(P+1)(70-x)^(P+1)].

All r_i are even and sum to 3P/2. The roots of the three factors are
(28,42), (30,40), and (35,35), respectively. Define positive integrals

    I1=integral_35^40 F_P(x)dx,
    I2=integral_40^42 F_P(x)dx,
    D_P=lcm(1,...,P),
    Q=2^(527P/1024)3^(5P/1024), M=70 D_P Q.

We first prove that

    M I1=B1+a log(4/3), M I2=B2+a log(9/8),
    B1,B2,a integers, a>0.                           (2)

The symmetry F_P(70-x)=F_P(x) gives a partial-fraction expansion

    F_P(x)=V(x)+sum_(l=1)^(P+1) A_l[x^(-l)+(70-x)^(-l)].

The polynomial V has integer coefficients: division by
x^(P+1)(70-x)^(P+1) has unit leading coefficient. Its degree is at most P-2.
If a_j is the coefficient of x^j in prod R_i^r_i, expansion at zero gives

    A_(P+1-k)=sum_(j=0)^k a_j binom(P+k-j,k-j)
                         /70^(P+1+k-j),  0<=k<=P.  (3)

Only the primes 2,3,5,7 occur in these denominators or in the endpoints
35,40,42 and their complements. For any one of these primes write
gamma=v_p(70), beta=v_p(840), alpha_i=v_p(c_i). The rows of values are

| p | gamma | beta | alpha1 | alpha2 | alpha3 |
| --- | --- | --- | --- | --- | --- |
| 2 | 1 | 3 | 3 | 4 | 0 |
| 3 | 0 | 1 | 1 | 1 | 0 |
| 5 | 1 | 1 | 0 | 2 | 2 |
| 7 | 1 | 1 | 2 | 0 | 2 |

In particular beta>=gamma and alpha_i<=beta+gamma. A monomial contribution
of degree j_i from R_i^r_i selects u_i nonconstant factors, where
u_i<=j_i<=2u_i. Its prime valuation is at least

    alpha_i r_i-gamma j_i+(2gamma-alpha_i)u_i.

Substituting this term into (3), with j=sum j_i<=k and l=P+1-k,
its contribution to A_l/840^(l-1) has valuation at least

    sum alpha_i r_i-(gamma+beta)P-gamma
       +(beta-gamma)k+sum(2gamma-alpha_i)u_i.

The last two terms equal

    (beta-gamma)(k-sum u_i)+sum(beta+gamma-alpha_i)u_i>=0.

This lower bound holds for every summand, so also for their sum. The first
line's four bounds, in increasing prime order, are

    -527P/1024-1, -5P/1024, 10P/1024-1, -1.

Consequently 70 Q A_l/840^(l-1) is an integer for every l. For l>=2,
integration introduces only the additional denominator l-1<=P, which D_P
clears. All relevant endpoints divide 840. The polynomial integral has
denominators at most P-1, also cleared by D_P. The l=1 term integrates to
A1 log(x/(70-x)). This gives the two logarithms in (2), with a=M A1 an
integer and B1,B2 integers.

To prove the residue's sign without approximation, set t=x/(70-x).
Invariance of a differential's residue gives

    A1=70^(-2P-1)[t^P]
       prod_i [c_i t^2+(2c_i-4900)t+c_i]^r_i /(1+t)^P. (4)

Every coefficient of each numerator polynomial has sign (-1)^degree,
and the expansion of (1+t)^(-P) has the same alternating signs. In a
fixed total degree all products therefore have the same sign. The constant
numerator coefficient times the degree-P denominator coefficient is
nonzero. Since P is even, (4) is strictly positive. This proves (2).

## An explicit upper bound for the logarithm coefficient

Set w_i=r_i/P and

    d=28/25+(527/1024)log2+(5/1024)log3,
    f_-=w1 log3551+w2 log3575+w3 log3600-log2375.

Exact rational logarithm intervals, described below, give

    d<1483/1000, f_-<4501/1000, d+f_-<6.             (5)

On |x|=25, write z=cos(theta). For every root alpha in [28,42],

    alpha/(625+alpha^2-50alpha z)
       >70/(625+4900-3500z),

because the numerator of the difference has sign
(70-alpha)(70alpha-625)>0. The derivative with respect to z of the log
modulus of each numerator factor (x-alpha) is the negative of 25 times
the left fraction. The denominator contributes +(P+1) times 25 times
the right fraction. There are 3P numerator roots counted with multiplicity.
Thus this derivative is negative for P>=1. The maximum of |F_P(x)| on
the circle is at x=-25. Cauchy's residue estimate yields

    0<A1<=25|F_P(-25)|=exp(P f_-)/95.

For P>=16384, (1) and (5) give

    0<a=M A1<(70/95)exp(P(d+f_-))<exp(6P).           (6)

The absolute value is necessary: F_P(-25) itself is negative for even P.

## Explicit upper and lower bounds for the integrals

With z=(x-35)^2, put

    f(z)=w1 log|z-49|+w2 log|z-25|+w3 log z-log(1225-z).

On 35<x<42, the integrand is exp(P f(z))/(1225-z). The function f is
strictly concave on each interval (0,25) and (25,49): its second derivative
is a sum of three negative terms and +(1225-z)^(-2), and already

    w3/z^2 >= w3/49^2 > 1/1176^2 >= 1/(1225-z)^2.

It tends to minus infinity at every endpoint of these intervals. Its
unique critical points are enclosed by the exact rational brackets

    10716200867/10^9 < z1 < 10716200868/10^9,
    38998908531/10^9 < z2 < 38998908532/10^9.          (7)

These follow by substituting the four rational endpoints into

    f'(z)=w1/(z-49)+w2/(z-25)+w3/z+1/(1225-z)

and checking positive sign at the left endpoint and negative at the right.
A concave tangent at a left endpoint bounds the maximum above by
f(left)+f'(left)(right-left). Rational logarithm intervals give

    max_(0<z<25) f(z)<-277/100,
    max_(25<z<49) f(z)<-2769/1000.                   (8)

On x in [41.24,41.25], z lies in [24336/625,625/16]. The same intervals
give f(z)>-6923/2500 at both endpoints, hence throughout that interval by
concavity. Its x-length is 1/100. Taking the extreme denominators and
the lengths of the original integration intervals now gives

    0<I1<(1/240)exp(-277P/100),
    0<I2<(1/588)exp(-2769P/1000),
    I2>(1/122500)exp(-6923P/2500).                   (9)

Every numerical comparison just used is reproducible by rational arithmetic.
For positive rational r, remove an integer power of two to put it in [1,2).
With z=(r-1)/(r+1), use the first N=90 terms of

    log r=2 sum_(j>=0) z^(2j+1)/(2j+1),

and bound its remaining positive tail by
2z^(2N+1)/((2N+1)(1-z^2)). The same series at z=1/3 bounds log2.
The retained checker uses floor rounding at scale 2^160 and adds all
rounding errors to the upper endpoint. It checks (5), (7), (8), and the
two lower endpoint inequalities exactly; decimal displays are not inputs.

For P>=10000, (9) implies

    I2/I1>(12/6125)exp(P/1250)>1/2.                  (10)

Indeed exp(P/1250)>=e^8>2^8 and 24*2^8=6144>6125. Combining the upper
bound for I2 with M<70exp(dP), for P>=16384, gives

    M I2<(5/42)exp(-643P/500)<(5/42)exp(-9P/7).      (11)

## The one-sided integer argument

Suppose n,c satisfy the claim. Choose

    P=2048 ceil((7/9)log(n)/2048).

Since log2>2/3 and n>=2^65536, this P exceeds 32768, so all previous
estimates apply. It also satisfies

    (7/9)log n<=P<(7/9)log n+2048.

By c/n<1/2 and (10), the number epsilon=M(cI1-nI2) is strictly negative.
Equation (2) gives

    epsilon=J+a Lambda, J=cB1-nB2 an integer.

Because a>0 and Lambda>0, J<=-1. Moreover (11) and the choice of P give

    |epsilon|<n M I2<5/42.

Thus a Lambda=epsilon-J>37/42. Using (6) proves

    Lambda>(37/42)exp(-6P)
           >(37/42)exp(-12288)n^(-14/3),

as claimed. The sign comparison supplies the nonzero integer directly;
there is no determinant, linear-independence hypothesis, or asymptotic
nonvanishing assertion hidden in this step.
