---
name: theory/models_computation/L11194_thue_recurrence_product_leakage/_proof
title: "Proof: Exact Thue leakage of quadratic recurrence products"
desc: "The first modulated tail survives every further recurrence factor, and its full primitive price retains an explicit odd-content term."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Proof: Exact Thue leakage of quadratic recurrence products

***

Put x0=3^(-27), x1=32*3^(-30). The complete dyadic tail identity is

```text
T_k(xi)=-3^(-7) sum_(t>=0) q^C(t) r^(E_(k+t)-E_k)
         [c0*z0^t*(x0*q^t)^k+c1*z1^t*(x1*q^t)^k].
```

It follows by substituting the full identity
27xi+35+cH_k=-c sum_(l>=k)f_l and writing l=k+t.
The t=0 contribution to Q_a(P;xi) is
-3^(-7)[c0*x0^a*P(x0)^2+c1*x1^a*P(x1)^2]. It vanishes exactly
when P has both roots. Otherwise a nonzero rational square would equal
51*3^(3a+15)/(7*2^(5a+28)). For odd a its binary valuation is odd;
for even a its odd unit is 7 modulo 8. Neither is a binary square.
Thus the first required factor is
P_1=(3^27 X-1)(3^30 X-32)=32-59*3^27 X+3^57 X^2.

For P_m=sum p_j X^j, the distinct constant-term binary valuations
0,5,...,10m-5 give a unique minimum in each coefficient:

```text
v2(p_j)=5C(2m-j),    p_(2m)=3^(8m^2+49m).
```

The polynomial is primitive, since its constant and leading
coefficients are respectively a power of two and a power of three.
For m>=2, min_j(v2(p_j)+10j)=20m-15, attained just at
j=2m-3,2m-2. In the first exponential at t=1, the two corresponding
diagonal terms involve epsilon_(4m-4) and epsilon_(4m-2), respectively
epsilon_(m-1) and 1-epsilon_(m-1). Exactly one is a binary unit after
the common valuation is removed. The mixed term has an extra factor
2, and every other coefficient term has valuation at least five higher.
The resulting t=1 valuation is 38+10+2(20m-15)=40m+18.

For 1<=t<m the first exponential has lower valuation bound
F_m(t)=40mt-15t^2+33t, from
min_j(v2(p_j)+10tj)=20mt-10t^2-5t and E_(k+t)-E_k>=0.
For 2<=t<m, concavity reduces comparison to the two endpoints:
F_m(2)=80m+6 and F_m(m-1)=25m^2+23m-48, both strictly larger
than 40m+18 on their nonempty domains. For t>=m the lower bound
is 5t^2+43t+20m^2-10m, increasing from an already larger value.
The second exponential's corresponding lower bound has the extra
positive amount 20m+23-15t for t<m, or 33+5t for t>=m.
Thus no later term cancels the first unit. At m=1 the unique t=1
minimum is j=0 and epsilon_2=1 gives valuation 59; the same later
bounds are larger. The t=0 term vanishes throughout.

For the original coefficients, the unique largest binary denominator
comes from i=j=2m in the moment k=L=4m+1. All other moments have
strictly smaller binary denominator and their coefficients are integral.
It gives D2 as stated. At three, v3(p_j)>=27j, while the constant
moment has valuation -22k+epsilon_k. Therefore i=j=0 uniquely gives
v3(B_m)=-21. The leading moment valuation at k=1 is 4, and
v3(p_j)>=27j makes every other contribution to A_m have larger
valuation. The only denominator primes are 2 and 3; the apparent
factor 5 cancels in the complete source numerator. These unique minima
prove the least D and gcd(g,6)=1. They give no estimate for the other
prime divisors of g.

For the real size, the sum of the positive roots of the monic P_m is
less than 3^(-26). Consecutive diagonal leading moments, moving down
by two indices, have square-root ratio less than 2^35: the squared
ratio at k>=3 is q^(2k-3)r^(E_k-E_(k-2))*2^76, and q<1/4.
The elementary-symmetric coefficient bound therefore makes the total
relative contribution of lower coefficients in this diagonal norm
at most exp(2^35/3^26)-1<1/31. The leading moments are log-convex,
so each mixed moment is at most the geometric mean of its diagonal
moments. The absolute sum of all terms other than the top diagonal
is less than (2/31+1/31^2)A_top<A_top/2. Hence A_m>A_top/2.

Primitive division changes the binary valuation by zero at g, since
g is odd. Thus K_m=D2+40m+18 for m>=2. Finally
|a_m|+|b_m|>=a_m>2^D2*3^21*(A_top/2)/g. Substitution proves the
stated inequality with the entire possible odd refund visible.
