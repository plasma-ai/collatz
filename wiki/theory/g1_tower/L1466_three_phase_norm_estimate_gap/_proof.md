---
name: theory/g1_tower/L1466_three_phase_norm_estimate_gap/_proof
desc: |
  An integer normalization cancels dyadic content exactly; rational
  bounds certify the remaining cubic deficit and its shifted repair.
tags: []
sources: []
created: 2026-10-25T01:12:06Z
updated: 2026-10-25T01:12:06Z
---

# theory/g1_tower/L1466_three_phase_norm_estimate_gap/_proof

***

## The norm comparison

Fix d. Real convergence of `sum z^l q^(-phi(l))` bounds the coefficient
norm of v_j by `K_d q^phi(j)` with a fixed finite K_d. This bounds
coefficients; it does not identify the real series with its 2-adic value.
Convex rearrangement gives

```
||A_n||_1 <= n! K_d^n 3^(E_n+d n(n-1)),
E_n=sum_(i<n)phi(2i),     E_n/n^3 -> 2/9.
```

The equality `A_n=2^E_n 3^(d n(n-1))D_n` follows from L1465's
polynomial normalization. Write `C_n=2^c_n C_n^odd`. Dividing by C_n
subtracts c_n from the dyadic valuation and `log2 C_n` from the logarithmic
norm, so c_n cancels in their difference exactly. The raw valuation
17/294 from L1464 and the norm bound give

```
liminf (V_n-log2 ||P_n||_1)/n^3
 >=17/294+(2/9)(1-log2 3)+liminf log2(C_n^odd)/n^3.
```

Since `17/294+2/9=247/882`, this is the first inequality. A strictly
larger odd-content rate than `(2/9)log2 3-247/882` would suffice for
a positive cubic margin. This is a sufficient target, not a necessary
condition on every possible construction.

L1465 gives only `(23/600+C)log2 3`. Its resulting leading expression
eta is negative. To verify its sign without numerical rounding, the first
three terms and an integral tail give

```
sum_(j>=1)(j-1/3)^(-2)<5001/1600,
pi^2>49/5,               C<22843/3810240<3/500,
log2 3>19/12.
```

The pi bound follows, for example, from Machin's identity and the
alternating lower bound
`pi>16(1/5-1/(3*5^3))-4/239`. The logarithmic bound follows from
`3^12>2^19`. Since the coefficient multiplying log2 3 is positive,

```
eta<247/882-(2/9-23/600-3/500)(19/12)
   =-8531/5292000 <0.
```

The actual eta is approximately -0.002076. This number is only the
leading estimate obtained by substituting the proved lower dividends.
It is not an upper bound on `V_n-log2 ||P_n||_1`.

## Shifted windows

Take integer a with a/n tending to sigma>=-1/4 and u=1+sigma. L1464
gives raw cubic valuation `17/294+sigma/14`. Convex rearrangement gives
normalizing degree coefficient

```
E(sigma)=2/9+sigma/3+sigma^2/6=u^2/6+1/18.
```

Negative auxiliary indices require clearing powers of 2 and q only of
order O_d(n) per entry, hence O_d(n^2) in the determinant. The global
q-order floor in L1465 ensures they change no cubic coefficient. The
backward sum has only O(n) terms; its extra real norm cost is also at
most quadratic. Apply the same row operators with
`l_i=min(floor(i/7),floor((n+a)/10))`. Their leading q-order is

```
beta_sigma=u^2/20-7u^3/600,   3/4<=u<=10/7,
           u/14-5/147,       u>=10/7.
```

This is the integral of `u l-5l^2` with
`l=min(t/7,u/10)`, 0<=t<=1. The cyclotomic cost bound is unchanged:
shifting entries changes phase coefficients and row/column units, not
basis degree costs. Thus eta_sigma has the form in the statement.

On the stated range `E-beta_sigma-C>0`. For u<=10/7 this follows
from `E-beta_sigma>=1/18` and C<3/500; for u>=10/7 the corresponding
quadratic is positive and increasing. Substitute the same rational
upper C and lower logarithm. On [3/4,10/7] the result is

```
f(u)=-(133/7200)u^3-(13/720)u^2+u/14
     -2/147-7/216+19/2000.
```

Here `f''<=-1717/14400`. At u_0=6/7,
`f(u_0)=-493/2646000`, `f'(u_0)=-1/4200`. Strong concavity gives

```
f(u)<=f(u_0)+f'(u_0)^2/(2*(1717/14400))
     =-845401/4543182000 <0.
```

For u>=10/7 the upper expression is a concave quadratic with derivative
-47/504 at the boundary. It decreases from the already negative value.
This proves the uniform negative estimate. Negative shifts improve the
estimated deficit, but do not change its sign in this proved range.
The finite shifted certificates in L1464 nevertheless have positive
margins; that is consistent with a negative lower estimate.

## The missing implication

Neither the full coefficient content nor the exact primitive norm has
been bounded sharply enough to decide cofinal growth. The polynomial
factor estimates could miss an arithmetic specialization surplus; the
triangle inequality could miss determinant cancellation. Each possibility
is outside this failure statement. Even an affirmative special-schedule
margin theorem would still need an orbit-selected replacement for the
three-phase expansion to reach all H1 tapes.
