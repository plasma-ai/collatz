---
name: theory/models_computation/L11189_positive_common_twist_control/_proof
title: "A common-twist induction with a controlled adjacent ratio"
desc: "Residue lifts preserve both local valuations, while an exponential target interval controls the real ratios."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# A common-twist induction with a controlled adjacent ratio

***

Use a_k=10binom(k,2)+38k+E_k and
b_k=8binom(k,2)+30k+E_k+15. L11178 gives
v2(f_k)=a_k, v3(f_k)=-b_k and no other denominator primes.
Fix M* as stated and S*=-(27M*+35)/(2^11/3^7); then
v2(S*)=a_0, as the explicit congruence in L11184 shows.

Suppose T_k=S*-sum_(i<k)m_i f_i has valuation a_k. Put

```text
D_k=a_(k+1)-a_k=10k+38+epsilon_(k+1),
y=T_k/f_k, R=y modulo 2^D_k, 0<=R<2^D_k.
```

The rational y is a binary unit, so R is odd. In six consecutive
lifts m=R+s2^D_k, one parity of s gives v2(y-m)=D_k. Of the
three lifts with that parity, at least two are prime to 3.
Choosing one such m therefore gives

```text
v2(T_k-mf_k)=a_(k+1), m>0, gcd(m,6)=1.
```

For the small choice use s=0,...,5. Since R is positive and odd,
the resulting multiplier satisfies 0<m<6*2^D_k. For the smooth
choice start with the first lift at least L_k=2^(10k+60), and
test six consecutive lifts. The interval has length less than
6*2^D_k and D_k<=10k+39, hence

```text
L_k<=m_k<L_k+6*2^(10k+39)=L_k(1+eta),
eta=6/2^21.                                         (1)
```

This completes the infinite induction. Because a_k tends to infinity,
the dyadic sum is S*. The original M* was fixed before any deposit
was selected. The multipliers are prime to 6, so both local valuations
are unchanged and no new denominator prime occurs. Their at most
exponential growth, combined with q^binom(k,2) and q<1 in R,
gives real convergence of positive deposits and exponential growth
of h_k*. The positive real sum is not the negative rational dyadic sum.

## The exact real ratio

Put e_k=c0*z0^k+c1*z1^k. These are positive and c0<0<c1,
z0<z1. Direct expansion gives

```text
e_k^2-e_(k-1)e_(k+1)
 = -c0*c1*(z0*z1)^(k-1)*(z1-z0)^2 > 0.
```

Thus, for every binary tape and k>=1,

```text
f_k^2/(f_(k-1)f_(k+1))
 = q^(-1)r^(epsilon_k-epsilon_(k+1))
   *e_k^2/(e_(k-1)e_(k+1))
 > q^(-1)r=2187/512.
```

From (1) and L_k^2=L_(k-1)L_(k+1), the multiplier ratio is
at least (1+eta)^(-2). Multiplying proves the claimed inequality;
its strict comparison with 4 is the integer inequality

```text
2187*2^42 > 2048*(2^21+6)^2.
```

No implication about zeros of the real generating function is required.

## Why the full source price still distinguishes useful directions

The strict binary and ternary assignment proofs use the valuations
of h_k and remain valid for h_k*. So do the conductor lower bound,
the odd-coset equivalence and the complete denominator bounds. The
real bounds in L11179 use only exponential coefficient growth;
changing its linear constant does not change the quadratic leading
price. For the controlled source xi*=M*, every nonzero fully cleared
affine value is an integer at this same M*.

Writing w=8log_2(3)-10 and J=beta*n+O(1), the complete-price
argument would give a contradiction for any nonzero value from a
vector of height at most

```text
[10beta+10-w*beta^2/2-delta]n^2+O(n), delta>0,
```

for sufficiently large n. The binary clearing contributes equally
to valuation and real size; the ternary denominator is paid in full.
Dividing any nonzero pair by its actual content changes their
difference by log_2(g)-v2(g)>=0. Consequently all such affordable
vectors must have zero value at M*. This is why positivity, the
local profile and the common-twist representation do not prove the
useful-value estimate.

For the actual source the exact recurrence is

```text
h_(k+2)=(z0+z1)r^epsilon_(k+2)h_(k+1)
        -z0*z1*r^(epsilon_(k+1)+epsilon_(k+2))h_k.
```

The smooth control does not preserve it. After division by r^E_k,
any solution of this recurrence is a fixed linear combination of
z0^k and z1^k. Its ratio to e_k converges. If that ratio were an
integer sequence m_k, convergence would make it eventually constant;
the invertible recurrence would then make it constant everywhere.
This contradicts m_k>=2^(10k+60). Retaining only the two components
under an arbitrary common twist loses this exact restriction.
