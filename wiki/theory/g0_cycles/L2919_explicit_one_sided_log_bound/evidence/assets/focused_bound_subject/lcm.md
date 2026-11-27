---
name: theory/g0_cycles/L2919_explicit_one_sided_log_bound/lcm
desc: "Elementary factorial and prime-power proof of an explicit least-common-multiple bound."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2919_explicit_one_sided_log_bound/lcm


For real x>=1 define

    psi(x) = sum_{p^a<=x} log p = log lcm(1,...,floor x),
    B(x) = log floor(x)! - log floor(x/2)! - log floor(x/3)! - log floor(x/5)! + log floor(x/30)!,
    c = (log2)/2+(log3)/3+(log5)/5-(log30)/30
      = (7/15)log2+(3/10)log3+(1/6)log5.

Then

    psi(x) < (6/5)c*x
             +5(log x/log6+1)( (log x)/2+log2+1).       (1)

In particular, for every integer n in the indicated range,

    n>=16384  ==> psi(n)<(28/25)n,
    n>=65536  ==> psi(n)<(111/100)n.                    (2)

The threshold and constants are explicit. The unrounded bound (1) is available
if a later consumer needs a different tradeoff.

### The kernel and prime-power identity

Put

    h(t)=floor t-floor(t/2)-floor(t/3)-floor(t/5)+floor(t/30).

Since 30-15-10-6+1=0, h(t+30)=h(t) for every real t>=0.
All breakpoints are integers. On the thirty intervals [j,j+1), h is one
exactly for

    j in {1,2,3,4,5,7,8,9,11,13,14,17,19,23,29},

and zero for the other j. Thus h>=0 and h=1 throughout [1,6).

Counting the multiplicity of p in each factorial gives the exact finite sum

    B(x)=sum_{p^a<=x} h(x/p^a) log p.

Every prime power in (x/6,x] contributes once, and all remaining contributions
are nonnegative. The endpoint x/6 is correctly excluded because h(6)=0.
Consequently

    psi(x)<=B(x)+psi(x/6).                             (3)

This also proves that exp(B(x)) is a positive integer. Neither an asymptotic
prime number theorem nor a bound for the distribution of primes is used.

### Factorial error with the floors retained

Let F(y)=y log y-y for y>0, F(0)=0, and m=floor y. For m>=1 the elementary
integral comparison for the increasing function log t gives

    F(m)+1 <= log m! <= F(m)+1+log m.

Also 0<=F(y)-F(m)<=log y when y>=1. Hence

    |log floor(y)!-F(y)| <= log(y+1)+1                 (4)

for y>=1. For 0<=y<1, the left side is y-y log y, which is between zero
and one, so (4) remains valid, including y=0 by continuity.

The coefficients of x log x and x cancel in the five-term expression for
B. Substitution of F therefore gives exactly c*x. Each of the five errors
in (4) is at most log(x+1)+1. Thus

    B(x)<=c*x+5(log(x+1)+1).                          (5)

For k=floor(log x/log6), iterate (3) through x/6^k; the remaining psi has
argument less than one and is zero. The main terms sum to less than (6/5)c*x.
For 0<=j<=k, y=x/6^j>=1, so log(y+1)<=log y+log2. The error sum is at most

    5(k+1)(log x+log2+1-(k/2)log6).                  (6)

Write a=log6, b=log2+1, t=log x/a and theta=t-k in [0,1). Replacing k by t
in the factor in (6) increases it, because the exact difference is

    theta*(b-a/2+a*theta/2)>=0.

Here b>a/2 follows from log(3/2)<1/2<2. This proves (1).

The cruder bound originally proposed is valid as well:

    psi(x)<(6/5)c*x+5(log x/log6+1)(log(x+1)+1).

The only improvement in (1) is to sum the decreasing errors before bounding
them uniformly.

### Rational logarithm bounds and a monotone tail

All numerical guards can be certified by the rational atanh expansion. For
r>1 and z=(r-1)/(r+1), define

    S_N=2 sum_{j=0}^{N-1} z^(2j+1)/(2j+1).

Then

    S_N < log r < S_N + 2z^(2N+1)/((2N+1)(1-z^2)).     (7)

The lower bound is the positive truncated series; the upper bound replaces
each omitted denominator by 2N+1 and sums a geometric series. With N=32,
exact rational arithmetic certifies

    2/3 < log2 < 6932/10000,
    log3 < 10987/10000,
    log5 < 16095/10000.

Consequently

    c < 138203/150000,
    (6/5)c < 138203/125000.                           (8)

Let E(x) be the error term in (1). For x>=6, E(x)/x strictly decreases.
Indeed, apart from the positive constant 5/a, E is u*v with
u=log x+a and v=(log x)/2+b. Here u>2 and v>1, and

    x(uv)'-uv = v+u/2-uv
              < 1-u/2 < 0.

The guards follow already from log6>log4>1 and b>1.

At N=16384=2^14, N^2<6^11, so log N/log6<11/2. Moreover

    (log N)/2+log2+1=8log2+1<131/20.

Thus E(N)<1703/8. Exact rational comparison gives

    138203/125000+(1703/8)/16384 < 28/25.

At N=65536=2^16, N^4<6^25, so log N/log6<25/4, and

    (log N)/2+log2+1=9log2+1<181/25.

Thus E(N)<5249/20, and

    138203/125000+(5249/20)/65536 < 111/100.

Monotonicity proves both tails in (2), without a finite prime census.
