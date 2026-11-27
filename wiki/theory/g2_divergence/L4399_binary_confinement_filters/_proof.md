---
name: theory/g2_divergence/L4399_binary_confinement_filters/_proof
title: "Proof: Exact confinement and sourceful filters"
desc: "Nearest-integer error signs give the exact binary map; digit coefficients and independent torus toggles prove the two uniform filter limitations."
tags: []
sources: []
created: 2026-10-27T16:47:25Z
updated: 2026-10-27T16:47:25Z
---

# Proof: Exact confinement and sourceful filters

***

## One fixed integer source and its nearest integers

Put lambda=P/Q, rho=Q/P and D=P-Q. For an infinite integer orbit
y_n>1 write y_n=Q a_n+s_n, s_n in {0,1}. Define

```text
e_n=(1-rho) sum_(j>=0) s_(n+j)rho^j,
c=y_0-e_0>0,
y_n=c lambda^n+e_n,
alpha=c/Q,
eta_n=a_n-alpha lambda^n=(e_(n+1)-s_n)/P.
```

The expression for y_n follows by iterating
y_(n+1)=lambda y_n-(lambda-1)s_n. If the digit tail were constant
zero, divisibility by every Q^k would force its initial y to be zero.
A constant-one tail similarly forces y=1. Neither is possible for this
orbit, so 0<e_n<1. Consequently |eta_n|<1/P, a_n is the unique
nearest integer, and eta_n is negative exactly when s_n=1.

Conversely suppose alpha>0 and ||alpha lambda^n||<=1/P for all n.
Since P>=3, nearest integers a_n are unique. Put E_n=P eta_n. Then

```text
delta_n=P a_n-Q a_(n+1)=E_n-rho E_(n+1) in {-1,0,1},
E_(n+1)=lambda(E_n-delta_n),   |E_n|<=1.
```

If E_n=0, the recurrence forces delta_n=0 and zero errors forever.
The integers a_n would then follow lambda exactly forever, so Q^k
would divide a_n for every k, forcing alpha=0. If E_n=1 or -1,
the same recurrence forces the next error to be zero. Thus all errors
are strictly between -1 and 1 and are nonzero. For delta=0 their
sign is preserved; for delta=1 it changes from positive to negative;
for delta=-1 it changes from negative to positive. With
s_n=1_(E_n<0), one obtains delta_n=s_(n+1)-s_n. Hence

```text
y_n=Q a_n+s_n,
Q y_(n+1)=P y_n-D s_n,
y_n mod Q=s_n.
```

Since alpha>0, a_n>=0. If a_n=0 then the negative error gives
y_n=1, whose future is fixed, contradicting eventual growth from
alpha>0. Thus y_n>1 throughout. Its exact asymptotic source is
lim lambda^(-n)y_n=Q alpha; the two constructions are inverse.

The original binary Collatz problem additionally requires y_0=107
modulo 115 when P=243,Q=128. The class is invariant. An arbitrary
alpha satisfying confinement in some other class is not substituted
for this original arithmetic restriction.

## Uniform real-error filters

For an integer vector h=(h_0,...,h_d), let R=sum h_j eta_j and
interpret eta_j as its explicit binary-tail function above. In P R,
the coefficient of the earliest digit with h_j nonzero is -h_j,
a nonzero integer. All digit coefficients are absolutely summable and
their sum is zero. Their positive sum therefore equals the absolute
negative sum and is at least one. Binary tails choosing each sign
independently attain these extrema, so sup |R|>=1/P.

For clarity the exact formula is

```text
w_l=-h_l+(1-rho)sum_(j<l) h_j rho^(l-j-1),
K=sum_(j=0)^d h_j rho^(d-j),
sup_s |R|=[sum_(l=0)^d |w_l|+|K|]/(2P).
```

The coefficients after index d form one geometric tail with total
K. A single shift attains radius 1/P. Filters (P,-Q) and
(P,-P-Q,Q) have radii one and two: annihilating the geometric
source is not an approximation of a surviving nonzero source.

This is a uniform assertion over formal tails. It does not assert that
every such tail belongs to an infinite positive integer orbit.

## Retaining the original conductor before filtering

For P=243,Q=128, write D=115. The original class implies

```text
a_n=79-62s_n mod115,
v_n=(a_n-79+62s_n)/115 in Z,
beta=alpha/115,
P v_n-Q v_(n+1)=-79+131s_n-69s_(n+1).
```

The formal error function is

```text
f_n=v_n-beta lambda^n
   =[(e_(n+1)-s_n)/P-79+62s_n]/115.
```

For arbitrary formal tails this defines f_n without asserting integral
v_n. Nevertheless P f_n-Q f_(n+1) is the displayed integer-valued
finite digit expression. Adding a multiple of P-QX to a filter H
therefore does not change its torus image.

If P divides h_0, subtract (h_0/P)(P-QX) and remove the zero
constant coefficient by shifting the remaining polynomial left. The
set of all tail images is unchanged because shifting arbitrary tails
is onto. Each operation divides H(lambda) by lambda. A nonzero
H(lambda) has denominator a power of two and finite nonnegative
3-adic valuation; this valuation drops by five at each operation.
The process terminates with P not dividing h_0.

In the reduced filter's error the first digit has coefficient
131h_0/P. Since gcd(131,P)=1, toggling that digit moves the torus
point by a nonzero multiple of 1/P. Its shorter distance d_0 is
at least 1/P. Independently toggling a digit at index L>deg H moves
the point by

```text
epsilon_L=rho^(L-1)H(lambda)/P^2 != 0.
```

Choose L so that 0<|epsilon_L|<d_0/4. The four independent digit
choices give a translate of {0,delta,epsilon_L,delta+epsilon_L} on
the circle, with shorter distance d_0 between the two base points.
The largest complementary gap has length 1-d_0-|epsilon_L|;
their shortest containing arc has length d_0+|epsilon_L|>1/P.
No closed arc of length 1/P contains the full formal error family.

For H=P-QX, the error is an integer and its torus image is a point.
Here H(lambda)=0: the entire source is annihilated. This exception
explains why nonzero source is a necessary hypothesis.

The finite exact span calculation uses rho>1/2: the binary geometric
tail fills [0,1], since the two contractions cover [0,rho] and
[1-rho,1]. Recursive branch choice proves this interval filling.
The four-point proof itself needs no such premise. The evidence checks
5645 sourceful filters and 357 exact reductions. Its observed least
width 2/243 is only a statement about that finite domain; the theorem
proves the strict universal bound >1/243, not a universal optimum.

For the quinary macro, P=3125,Q=128,D=2997 and the original class
is y=881 mod D. Its conductor quotient has A=1201,B=2318 and
K=2417, giving P v_n-Q v_(n+1)=-1201+2417s_n-99s_(n+1).
The same source-zero exception and four-point calculation apply with
their changed constants. The finite control does not claim an infinite
quinary realization or an exclusion specific to 3x+1.
