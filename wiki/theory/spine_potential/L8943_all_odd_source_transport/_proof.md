---
name: theory/spine_potential/L8943_all_odd_source_transport/_proof
desc: "The source-pair bijection, finite shifted-horizon accounting, exact prefix correction, and summable power majorant."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8943_all_odd_source_transport/_proof

***

Write m+1=3^r b with 3 not dividing b, and set n=2^r b-1. Then n>=1,
3 does not divide n+1, and 0<=r<=a_n:=v_2(n+1). Conversely every such
pair (n,r) gives precisely one m=3^r(n+1)/2^r-1. This is a bijection
between original sources and these pairs, not an injection into n alone.

The first r inputs from n are odd: at time j<r the value plus one is
3^j*2^(r-j)*b. Therefore T^r(n)=m and lambda_r(n)=(3/2)^r. With
c=2^(alpha+s+1)/3^(alpha+s)=sqrt(32/27), direct substitution gives

```text
v(m) = (n+1)^(-alpha)c^r lambda_r(n)^s,
v(m)lambda_t(m)^s = (n+1)^(-alpha)c^r lambda_(r+t)(n)^s.  (1)
```

The same original m and all its future times t occur in (1). For example,
7 reaches 26 in three odd steps, and 13 reaches 20 in one odd step.
The depth-16 counterexample's two sources 129166955118530643879 and
193750432677795965819 also differ by this one actual odd step. No
same-time lift, resampling, or assumption about future termination is used.

## Finite boundary accounting

Let S_a(c)=sum_(r=0)^a c^r. Restrict the new source to n<=M and its
ordinary horizon to 0<=j<=J. The exact portion of the original sum
whose image under (1) is in this finite box is

```text
sum_(n<=M, 3 does not divide n+1) (n+1)^(-alpha)
    sum_(j=0)^J S_min(a_n,j)(c) lambda_j(n)^s.             (2)
```

For a pair with r>J no original time occurs in this box. For r<=J its
last original time is exactly J-r. Thus (2) keeps the shifted boundary.
Replacing S_min(a_n,j) by S_a_n overcounts only j<a_n. Taking increasing
finite boxes proves the desired extended equality by nonnegative
rearrangement, once the total overcount is shown finite.

For j<a_n all steps are odd, so lambda_j(n)^s=b0^j. Write n+1=2^a b,
where b is odd and 3 does not divide b. The overcount is

```text
Delta = sum_(b odd, 3 does not divide b) b^(-alpha)
          sum_(a>=1) z^a sum_(j=0)^(a-1) b0^j
                                      sum_(r=j+1)^a c^r.  (3)
```

The excluded n=0 would have a=0 and contributes nothing to (3). Sum
first over a>=r, then over 0<=j<r. With zc<1 and zcb0<1 this yields

```text
sum_(a>=1) z^a sum_(j<a) b0^j sum_(j<r<=a)c^r
  = zc / [(1-z)(1-zc)(1-zcb0)].                          (4)
```

The b-sum is (1-z)(1-3^(-alpha))*zeta(alpha), giving the displayed
Delta. These rearrangements involve only nonnegative quantities.
Here zc=2^(5/4)/3^(3/2)<1/2, certified by 2^9<3^6, and
zcb0=2/3^(5/4)<2/3. The integral bound zeta(5/4)<=5 consequently gives
Delta<15. Thus the equality is meaningful even when both full Green
sums are infinite, and their finiteness is equivalent.

## A smooth source majorant

Since c>13/12, as certified by 32*144>27*169,

```text
S_a(c) < [c/(c-1)] c^a < 13 c^a.
```

Also 2^a<=n+1. The strict integer inequality 2^19<3^12 gives
c<2^(1/8), and hence

```text
u(n) < 13(n+1)^(-5/4+1/8) = 13(n+1)^(-9/8).            (5)
```

In particular u is summable. A useful termwise version, with
w(n)=(n+1)^(-9/8) and d_*=(2^19/3^12)^(1/8)<1, is

```text
v(m) <= d_*^r w(n) lambda_r(n)^s.                       (6)
```

Its eighth-power comparison leaves precisely b^(-10)<=b^(-9).
Equation (5) does not bound the Green factor. The all-odd identity uses
the positive ternary map; its literal source pair does not have the same
endpoint under native minus or native five. No global conclusion for any
of these maps follows just from summability of their source prices.
