---
name: theory/g1_tower/L850_limiting_growth_evaluated_rows/_proof
title: Odd content pays evaluated nonvanishing at limiting growth
desc: |
  A chronological cube gives subexponential weights at half order.
  Common-root division retains a power of three determined by the
  minimum odd count of a moving interval. Its weighted price is
  absorbed uniformly over every possible root multiplicity.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# Odd content pays evaluated nonvanishing at limiting growth

This is the author proof of
[[theory/g1_tower/L850_limiting_growth_evaluated_rows/_index|L850]],
by Plasma AI. All logarithms below have base two. Put alpha=log_2(3)
and kappa=alpha-1. Every assertion used in the proof is derived below.

## 1. Integral chronological contact and its price

For a width u<N and integer weights W_b, 1<=b<=u, set

```text
Q(z)=sum_(b=1)^u 3^(O_b)W_b z^(u-b),
P(z)=trunc_(degree<u)[Q(z)F_N(z)],
B_u(W)=2^u sum_(b=1)^u |W_b|X_b.
```

The numerator is integral: a contribution to its coefficient of
degree n<u has i=n-j<u-j=b, so O_(i+1)<=O_b. Both coefficient
heights are at most `u 3^(O_u)||W||_infinity`.

Write r=N-u. At degree u+h, 0<=h<r, the remaining contact equation
has active columns b with epsilon_(b+h)=1 and coefficients
`3^[-(O_(b+h+1)-O_b)]`. Multiplying by the largest denominator gives
an integer row V_h with entries zero or powers of three. If
Delta_h is the range of O_(b+h+1)-O_b over active columns, its largest
entry is 3^(Delta_h). A row with no active column is zero.

For an integer B>=0, the box {0,...,2^B}^u has more than 2^(Bu)
points. Its h-th image coordinate has at most
`1+u 3^(Delta_h)2^B <= 2u 3^(Delta_h)2^B` values, with the
same upper bound valid for a zero row if Delta_h=0. Consequently

```text
B(u-r)>r log_2(2u)+alpha sum_(h<r)Delta_h             (1)
```

supplies two points with the same image. Their nonzero integer
difference W satisfies ||W||_infinity<=2^B and QF_N-P=0 mod z^N.

## 2. Common-root removal retains odd content

Suppose (z-2)^g divides both P and Q, with 0<=g<=u-1. Set v=u-g and

```text
m_g=min_(0<=t<=v)(O_(t+g)-O_t),
(P*,Q*)=(P,Q)/[3^(m_g)(z-2)^g].                    (2)
```

Then P*,Q* are integral chronological polynomials of width v and
contact order N. Their coefficient infinity heights do not exceed
the original heights, and their new weights W* obey

```text
B_v(W*) <= binom(u-1,g) B_u(W)/(2^g 3^(m_g)).       (3)
```

For g=0 this is the identity, so assume g>=1. Division by the monic
integer polynomial (z-2)^g first gives integer polynomials P',Q'.
In the expansion at zero, the j-th coefficient of Q' is a rational
combination of Q_0,...,Q_j with only powers of two in its denominators.
Every input is divisible by 3^(O_(u-j)). Hence Q'_j has that same
divisibility. Since

```text
O_(u-j)-m_g >= O_(u-g-j),  0<=j<v,
```

Q* has the chronological divisibilities at width v. Thus it
reconstructs integral weights W*. Division by z-2, a unit at zero,
preserves formal contact order over Q. Therefore P* is exactly the degree-<v
truncation of Q*F_N and is integral by the argument in section 1.
Since the reconstructed polynomials are integral and F_N has only
powers of three in its coefficient denominators, evaluation of the
new contact residual still has 2-adic valuation at least N.
There is no assertion that division by z-2 preserves a nonzero
literal value; both original values at 2 are zero here.

For the bound, the weights of P',Q' before division by 3^(m_g) are

```text
W'_b=(-1)^g sum_(c=b+g)^u
      binom(c-b-1,g-1) 3^(O_c-O_b) W_c / 2^(c-b).
```

The prescribed affine recurrence has nonnegative additive terms, so
`3^(O_c-O_b)X_b/2^(c-b)<=X_c`. Taking absolute values, summing over b
and using the binomial summation identity gives

```text
sum_(b=1)^v |W'_b|X_b
 <=sum_(c=1)^u binom(c-1,g)|W_c|X_c
 <=binom(u-1,g)sum_(c=1)^u |W_c|X_c.
```

Multiplication by 2^v and division by 3^(m_g) prove (3).
For a single root division the coefficients satisfy
R_0=-Q_0/2 and R_j=(R_(j-1)-Q_j)/2; induction bounds each |R_j|
by ||Q||_infinity. Repeat for g roots, apply the same argument to P,
and divide by 3^(m_g). This proves the coefficient-height assertion.

## 3. The limiting profile gives small weights

The affine recurrence gives the exact identity

```text
log_2 X_n=alpha O_n-n+E_n,
E_n=sum_(i<n,epsilon_i=1)log_2(1+1/(3X_i)).
```

Because X_i tends to infinity, E_n=o(n), by averaging a sequence
tending to zero. The assumed limit implies

```text
alpha O_n=(1+d)n+o(n),     0<=d<=kappa.              (4)
```

The lower bound uses eventual X_n>=1; the upper bound uses O_n<=n.
Let h_N=max_(0<=k<=N)|alpha O_k-(1+d)k|. Then h_N=o(N), and
E_N=o(N) bounds the affine correction uniformly for k<=N.

Choose

```text
tau_N=h_N+log_2(2N)+1,
k_N=ceil(sqrt(N tau_N)),
u=ceil(N/2)+k_N,    r=N-u.
```

For sufficiently large N, 0<r<u<N and u=N/2+o(N). The value of
alpha[O_(b+h+1)-O_b] differs from (1+d)(h+1) by at most 2h_N.
Thus alpha Delta_h<=4h_N. Choose an integer

```text
B> [r log_2(2u)+4rh_N]/(u-r)
```

within one of its right side. It satisfies (1) and is o(N), because
its numerator is O(N tau_N) and u-r>=2k_N. The resulting row has

```text
log_2 B_u(W) <=(1+d)u+o(N),
log_2 max(||P||_infinity,||Q||_infinity)
 <=(1+d)u+o(N).                                   (5)
```

For the first bound use ||W||<=2^B and
`log_2 X_b<=db+h_N+E_N`; d>=0 permits replacing b by u.
The second follows from the coefficient bound in section 1 and (4).
All error terms in (5) are independent of any subsequent choice of g.

## 4. Uniform payment over every root multiplicity

Let g be the maximal common multiplicity of P,Q at 2. It is finite
and at most u-1 because Q is nonzero. The row (2) then has a nonzero
evaluated pair. Uniformly for 0<=g<=u-1, (4) gives

```text
alpha m_g >=(1+d)g-2h_N.
```

Combining this with (3) and (5) yields

```text
log_2 B_v(W*)
 <=(1+d)u+log_2 binom(u-1,g)-(2+d)g+o(N)
 <=u log_2(2^(1+d)+1/2)+o(N).                       (6)
```

For the second inequality, the particular term
`binom(u-1,g)2^[-(2+d)g]` is at most the binomial sum
`(1+2^[-(2+d)])^(u-1)`. Since u=N/2+o(N), (6) is the
claimed gamma(d) estimate. Its largest possible coefficient is
`(1/2)log_2(7/2)<11/12`, as `7^6<2^17`. At d=0 it is
`(1/2)log_2(5/2)<2/3`, as `5^3<2^7`.

The coefficient-height bound in (5) is at most
`alpha N/2+o(N)`. It stays valid after (2), and is less than
5N/6 for large N, since `3^3<2^5`. The final width v<=u has
the required upper bound for every fixed eta>0. Relabel v as u.
This proves every clause of L850.

## 5. Literal consequence and the logarithmic-depth specialization

For a fixed rational literal seed nu=a/c, c>0 odd, its prescribed
orbit y_b has denominator dividing c. Put
`S_b=sum_(i<b)epsilon_i 2^i/3^(O_(i+1))`. The affine formula gives

```text
y_b=(3^(O_b)/2^b)(nu+S_b),
X_b=(3^(O_b)/2^b)(1+S_b),
|y_b|<=max(|nu|,1)X_b.
```

The same chronological row satisfies

```text
I=cP(2)+aQ(2)=c2^u sum_b W_b y_b,
2^N divides I,    |I|<=max(|a|,c) B_u(W).            (7)
```

For divisibility, use the literal identity
`nu=-F_N(2)+(2^N/3^(O_N))y_N` and the formal contact.
More explicitly, recompute the finite evaluated error of the new row:

```text
E=Q(2)F_N(2)-P(2),
I=(2^N cQ(2)y_N/3^(O_N))-cE.                       (8)
```

The two terms on the right have valuation at least N; when both
are nonzero and their valuations differ, the valuation of I is
their minimum. A tie supplies only the lower bound. Every
denominator involved is odd, and no evaluated gcd has been cancelled.
This prices the actual finite error and literal tail after root
removal, rather than dividing a zero literal value by zero.
The strict margin in L850
forces I=0 for all sufficiently large N. Evaluated nonvanishing
then forces Q(2)!=0; it supplies equality with nu, not a contradiction.

Finally take d_j=floor(log_2(j+1))+6 and
g_j=floor(kappa d_j)-epsilon_j, epsilon_j in {1,2}. The gaps
are positive, and the homogeneous multiplier across run j and
its gap lies in [2,8). At successive run starts the real orbit
therefore obeys

```text
2 X_(r_j) <= X_(r_(j+1)) <=8(X_(r_j)+1).
```

It increases through the ones and decreases to the next, larger,
anchor through the zeros. Thus X_n tends to infinity at all positions.
The upper recurrence gives log_2 X_(r_j)<=3j+O(1), and values inside
the run add at most kappa d_j+O(1). Since
`r_j>=sum_(i<j)d_i` grows on the order of j log(j+2),
`log_2 X_n/n` tends to zero. These arguments are uniform over all
choice sequences. They prove the stated application without an
external Diophantine theorem or an inference from a finite sample.
