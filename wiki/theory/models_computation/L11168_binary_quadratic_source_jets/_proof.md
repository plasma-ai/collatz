---
name: theory/models_computation/L11168_binary_quadratic_source_jets/_proof
title: "Source jets of binary quadratic filters — proof"
desc: "Exact quadratic propagation, a bounded real decomposition, and the original-coordinate primitive price."
tags: []
sources: []
created: 2026-10-29T03:09:42Z
updated: 2026-10-29T03:09:42Z
---

# Source jets of binary quadratic filters — proof

Use the conventions on the claim card. Squaring the actual recurrence and
using s_i^2=s_i gives

```text
q^2 sum gamma_i w_(i+j+1)^2
 =p^2 sum gamma_i w_(i+j)^2-2pR c+R^2 t.
```

Multiplication by p+q and addition of the constant correction yield
q^2 N_(j+1)=p^2 N_j. Every N_j is integral, including the last endpoint,
so iteration and gcd(p,q)=1 give q^(2L)|N_0. This is the step using
one ordinary integral source throughout the window.

Put a_i=lambda^i. In the formal expression

```text
P_gamma(X)=sum gamma_i[(p+q)(w_i+a_i(X-w_0))^2
                       -2p(w_i+a_i(X-w_0))s_i+R s_i],
```

the coefficient of (X-w_0)^2 is (p+q)sum gamma_i a_i^2=0. Its
derivative is A, proving P_gamma(X)=A X+N_0-Aw_0. This calculation
does not assert propagation of the specialized constraints at other X.

## Bounded real decomposition

Let m=T+L and set

```text
r_m=0,
r_i=(q/p)r_(i+1)+(R/p)s_i,
theta=r_0.
```

Both coefficients are nonnegative and q/p+R/p=1, so 0<=r_i<=1.
Subtracting its recurrence from the actual recurrence gives
w_i=a_i(w_0-theta)+r_i. The r_i are real auxiliary values, not
integral endpoints or substituted originals.

Let h=w_0-theta. On expanding N_0 in this decomposition, the h^2
coefficient vanishes. Its h coefficient is A because the difference
between the formulas using w_i and r_i is
2(p+q)h sum gamma_i a_i^2=0. Thus

```text
N_0=A h+B_r,
B_r=sum gamma_i[(p+q)r_i^2-2p r_i s_i+R s_i].
```

For 0<=r<=1 and s in {0,1}, the bracket has absolute value at most
p+q. For s=0 this is immediate. For s=1 it is a convex quadratic
with endpoint values R and0 and minimum -q^2/(p+q). Also
|(p+q)r-p s|<=p+q. Therefore

```text
|B_r|<=(p+q)||gamma||_1,
|A|<=2(p+q)sum |gamma_i|a_i=2(p+q)H1.
```

Since 0<h<=w_0 and ||gamma||_1<=H1, the displayed size bound follows.
The reverse triangle inequality with h>=w_0-1 proves the sufficient
nonvanishing condition. If A=0, only B_r remains and gives the stronger
bound. In particular, any nonzero value in that sublattice costs
||gamma||_1>=q^(2L)/(p+q).

## Full original-coordinate price

Suppose a native chart is w_0=(R n+c_0+Delta)/Delta at the unchanged
positive integer n. Then the affine source polynomial is

```text
(A R/Delta)n+N_0-Aw_0+A(c_0+Delta)/Delta.
```

Its constant coefficient uses the fixed rational coefficients of the
polynomial, not a refreshed evaluation. Let D be the least positive common
denominator of the two coefficients and g the gcd of their integer
numerators. For a nonzero coefficient pair the primitive value at n is
D N_0/g. When q=2^k its guaranteed precision is

```text
2Lk+v2(D)-v2(g),
```

and its size is bounded by D/g times the theorem's bound. All odd factors
of D and all primitive content remain in this price. A zero coefficient
pair supplies no primitive form. A nonzero pair may still vanish at n.

**Verification.** This is an author proof. The finite evidence checks both
jet orders, all native chart denominators and contents, and an explicit
nonconstant affine polynomial with a positive integer root. It is not a
uniform nonvanishing or admissible-generation theorem.
