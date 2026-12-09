---
name: theory/g1_tower/L758_small_model_literal_exit/_proof
title: Small rational models and the literal seed
desc: |
  The discrete binary ratios provide a common valuation floor
  after the first discrepancy. A finite recurrence test then
  gives an exact arithmetic-or-literal-exit alternative.
tags: []
sources: []
created: 2026-10-20T20:19:31Z
updated: 2026-12-09T08:21:53Z
---

# Small rational models and the literal seed

***

This is the author proof of
[[theory/g1_tower/L758_small_model_literal_exit/_index|L758]],
by Plasma AI. Write

```text
G=A/B=sum_(n>=0)g_n z^n,
B=sum_(i=0)^h B_i z^i,       B_0 odd,
c_n=2^s_n,                  0<=s_(n+1)-s_n<=1.
```

Extend the finite c sequence arbitrarily with the same binary
ratio rule when a coefficient beyond M is mentioned below.
The comparison with H_M instead uses zero coefficients from
M onwards; this will be addressed explicitly.

## 1. A finite test for a binary rational continuation

The proper rational function G has a homogeneous linear
recurrence of order h for g_n, valid from n=h:

```text
B_0 g_n + sum_(i=1)^h B_i g_(n-i)=0.                (1)
```

Take the state vector v_n=(g_n,...,g_(n+h-1)).
A fixed h by h rational matrix T sends v_n to v_(n+1).
The scalar

```text
e_n=(g_(n+1)-g_n)(g_(n+1)-2g_n)
```

is a quadratic form in v_n; for h=1 use (1) to express
g_(n+1) in terms of g_n. The induced linear action on
symmetric quadratic coordinates has dimension
R=h(h+1)/2. By its characteristic polynomial, e_n satisfies
a monic recurrence of order R.

If g_0=1 and g_(i+1)/g_i belongs to {1,2} for
0<=i<R, then e_0,...,e_(R-1) are zero. The recurrence
makes every e_n zero. Starting with g_0=1, induction gives
g_(n+1) in {g_n,2g_n} and g_n nonzero for every n.

Thus either the entire Taylor sequence is a binary-ratio
sequence, or its first failure of the binary-ratio condition
occurs at an index at most R, including index zero if g_0!=1.
This is a quadratic contact test; no linear contact bound is
being assumed.

## 2. A binary first discrepancy has a valuation floor

Suppose the model is not globally binary. By Section 1 and
M>R, its first disagreement with c_0,...,c_(M-1)
has an index j<=R. Write

```text
delta_j=c_j-g_j,              tau=v_2(delta_j).
```

All g_n are in Z_(2), since B_0 is odd. If j<h, set
gamma=0. Then every coefficient of H_M-G has valuation
at least gamma. The recurrence with the possible numerator
term A_j gives

```text
B_0 delta_j=sum_(i=0)^min(j,h) B_i c_(j-i)-A_j.
```

This nonzero integer has absolute value at most

```text
(j+1)K 2^j+K <= U 2^j,       U=(h+2)K.
```

Division by the odd B_0 changes no 2-adic valuation, hence
tau<=j+log_2 U<h+log_2 U.

If j>=h, set gamma=s_(j-h). The matched coefficients
g_(j-h),...,g_(j-1) are all divisible in Z_(2) by
2^gamma. Since A_n=0 for n>=h, (1) shows inductively
that every subsequent g_n is also divisible by 2^gamma.
The coefficients c_n with n>=j have the same property.
Zero coefficients of H_M after M do as well. Therefore

```text
v_2([z^n](H_M-G))>=gamma       for every n>=j.
```

Moreover,

```text
B_0 delta_j=sum_(i=0)^h B_i c_(j-i),
|2^(-gamma)B_0 delta_j|
   <=(h+1)K 2^(s_j-gamma) <= U 2^h.
```

It follows that tau-gamma<=h+log_2 U<a.
Also gamma<=j-h, so tau<=j+log_2 U.
The j<h case gives the same two useful conclusions:

```text
0<=gamma<=tau<gamma+a,       tau<=j+log_2 U.          (2)
```

This is where the exact ratios one and two enter. A continuous
ratio bound on positive integer coefficients does not imply
the common power-of-two divisibility used here.

## 3. A nonbinary model cannot be the row value

Apply
[[theory/g1_tower/L757_first_discrepancy_collision/_index|L757]]
to H_M and G with (2). A collision would imply

```text
2^(a(M-j)-tau) <= C D^ell/(1-q).
```

Since j<=R and tau<=j+log_2 U, it would follow that

```text
2^(a(M-R)-R) <= U C D^ell/(1-q).
```

This contradicts the strict inequality on the card. Hence
every comparison model satisfying the hypotheses and
representing the row value must be globally binary.

## 4. A globally binary model is a different literal seed

For a globally binary model, g_n=2^t_n with t_0=0
and t_(n+1)-t_n in {0,1}. Define the infinite word

```text
v=1^d 0^(g+t_1-t_0) 1^d 0^(g+t_2-t_1) ...
```

Every zero-gap is positive. Summing the contribution of each
one-run in the parity-seed series gives, in Q_2,

```text
nu(v)=-(1-u) sum_(n>=0)g_n q^n=-(1-u)G(q).          (3)
```

The Taylor evaluation equals G(q) because B_0 is odd.
It also converges at the real place, since g_n<=2^n
and q<1/2, so G(q)>0. The real sign is not needed for
the next argument.

Binary parity coding is injective. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) If two infinite words
first differ at position t, their seed series agree through
t-1. At t their difference has valuation exactly t, and
all later summands have larger valuation. Thus their
2-adic seeds differ.

Every maximal one-run of v has length d. The hypothesis
on w therefore gives w!=v, hence y=nu(w)!=nu(v).
Combining (3) with P(q)/Q(q)=G(q) and Q(q)!=0 proves

```text
y Q(q)+(1-u)P(q)!=0.
```

There was no restriction on the real sign or rationality
of y.

## 5. The logarithmic-window price

For the logarithmic-depth application,
a=log_2 D+O(1), M tends to infinity exponentially in d
up to a polynomial factor, and the allowed row parameters are

```text
ell<=5M/8+o(M),
log_2 C<=(M/4)log_2 D+o(Md).
```

For fixed h,K the first size condition eventually holds,
and R is fixed. The base-two logarithm of the ratio between
the two sides of the second strict inequality is at least

```text
(M/8)log_2 D-o(Md).
```

This tends to infinity. The same conclusion holds for
growing models under h+log_2 U<a and h^2=o(M):
R=o(M) and log_2 U=O(d). These are sufficient conditions
on a model that has been supplied. They do not construct
one from an arbitrary rational row value.
