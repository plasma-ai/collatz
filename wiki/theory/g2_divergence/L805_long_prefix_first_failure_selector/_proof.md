---
name: theory/g2_divergence/L805_long_prefix_first_failure_selector/_proof
desc: |
  A cross polynomial turns a long exact prefix and a unit discrepancy
  into an actual jump without minimality. An integer triangular pivot
  constructs the same-level escape and bounds every coefficient.
tags: []
sources: []
created: 2026-10-21T01:10:15Z
updated: 2026-10-21T01:10:15Z
---

# theory/g2_divergence/L805_long_prefix_first_failure_selector/_proof

***

Use the statement's conventions. Let n=N-2 and write G=(1-X)C.
Then C is integral, deg C<=L and C(0)=G(0) is a unit modulo p.
Let

```text
B=sum_(j=0)^n (a_(j+2)-a_(j+1)) X^j,
P=(CB)_[0,L-1],  delta=[GF]_N.
```

For j>=L, every index used in [CB]_j is at least2. Direct telescoping
therefore gives [CB]_j=[GF]_(j+2). The exact prefix hypotheses imply

```text
CB-P = delta X^n modulo X^(n+1),   deg P<=L-1.       (1)
```

In particular C/C(0) is a recurrence of order at most L on the first
n differences. This proves L_g(n)<=L; it makes no minimality assertion.

## The actual jump from the length threshold

Work over F_p. Suppose E is a normalized order-h recurrence on the
first n+1 differences, so E(0)=1, deg E<=h, and for some A,

```text
EB-A=0 modulo X^(n+1),  deg A<=h-1.
```

For h=0 this convention means A=0. Multiply this identity by C and
subtract E times (1). The polynomial C A-E P has

```text
C A-E P = delta X^n modulo X^(n+1),
deg(C A-E P)<=L+h-1.
```

Its degree-n coefficient is nonzero because delta is a unit modulo p.
Thus L+h-1>=n and h>=n+1-L. Since n>=2L,

```text
L_g(N-2)<=L<N-1-L<=L_g(N-1).                         (2)
```

This is the actual difference-complexity jump at N_1=N-2. Its prescribed
level is ceil((N_1+1)/2)=floor(N/2)=r. The proof requires neither a
minimal connection nor uniqueness. In particular, a numerator of degree
L-1 with a connection of degree less than L causes no difficulty.

The length condition cannot simply be dropped. With L=2, N=5,
a=(1,1,-1,-1,1,-1,1) and G=(1-X)(1+X^2), one has [GF]_4=0 and
[GF]_5=-2, but the complexities of the first three and four differences
are both2 over5 and23. Here N-2=2L-1. The evidence checks these ranks
directly. This finite counterexample concerns a weakened hypothesis,
not the theorem above.

## An integral pivot at that same level

Since N>=2L+2, r>=L+1>=deg G and r>=2. Put s=2r+1-N in{0,1}.
For 0<=j<r let the j-th column of V be the coefficients of X^(s+j)G
in degrees0,...,2r. Its degree is at most deg G+s+r-1<=2r.
Convolution gives

```text
(M_r V)[i,j]=[GF]_(N+i-j).
```

When i<j this index is at least N-r+1>=L+2 and less than N,
so every such entry is zero. Every remaining coefficient is even:
all signs are congruent to1 modulo2, and the sum of G's coefficients
is zero. Consequently

```text
M_r V=2D,  D lower triangular Toeplitz,  det D=d^r.
```

The first discrepancy makes d=delta/2 a unit modulo the odd prime p.
Hence M_r has row rank r over F_p. For h=M_r e_0 and v=adj(D)h,
the adjugate identity gives Dv=d^r h over the integers. Thus

```text
Q=2d^r-X^s G sum_(j=0)^(r-1) v_j X^j                 (3)
```

is integral, has degree at most2r, and satisfies M_r Q=0. Its value
at1 is 2d^r, nonzero modulo p. Therefore the all-ones row does not
vanish on ker_Fp M_r, and appending it raises the rank to r+1.
There is no modular vector awaiting an integer lift.

## Every coefficient has the required height

Let D_0=|d| and W=||G||_1. The signs give |d_j|<=W/2. Set

```text
u_i=d^i h_i-sum_(j=1)^i d_j d^(j-1) u_(i-j),
v_i=d^(r-i-1)u_i,                      0<=i<r.        (4)
```

These are integers. Substitution shows Dv=d^r h, so they give exactly
the adjugate vector in (3). This recurrence keeps all denominators out
of the height argument.

For (A), put B_0=W/2 and C_0=D_0+B_0<=W. As |h_i|=1, induction gives

```text
|u_i| <= D_0^i+B_0 sum_(j=1)^i D_0^(j-1) C_0^(i-j)
      = C_0^i,
|v_i| <= D_0^(r-i-1) C_0^i <= W^(r-1).
```

The equality uses C_0-D_0=B_0. Therefore

```text
||Q||_infinity <= 2(W/2)^r+W^r
               <= 2W^r <= 2^(4r+1) <= 2^((9/2)r).
```

The last inequality uses r>=2. Over23 the nonzero first discrepancy
has absolute value at most16 and is automatically a unit. Over5 the
stated unit hypothesis must still be checked; W<=16 alone does not
supply it.

For (B), expanding the recurrence defining T_i gives

```text
T_i=sum_(j=1)^i |d_j| D_0^(j-1) 16^(i-j).
```

Induction in (4) and the complete inequalities T_i<=16^i-D_0^i
therefore give |u_i|<=16^i and |v_i|<=16^(r-1). Consequently

```text
||Q||_infinity <= 2D_0^r+W16^(r-1)
               <= 2^(4r+1)+2^((9/2)r-4)
               <= (1/2+1/16) 2^((9/2)r),  r>=4.
```

The constant c=9/2 is independent of the source, the recurrence,
the supplied order allowance and the selected level. No height product,
determinant estimate or observed local multiplier substitutes for the
ordered inequalities in (B).

## Unbounded selected levels

Suppose an infinite source is not eventually periodic and G supplies
the exact equations through m+1, with m>=2L. The nonzero constant
coefficient G(0) determines the next sign from finitely many previous
signs whenever the recurrence holds. If it held forever, a finite sign
state would repeat and the subsequent deterministic trajectory would
be periodic. Therefore there is a first later integer failure N>=m+2.

When its discrepancy is a unit modulo the chosen prime and the budget
holds there, all previous arguments apply. If such input lengths m
are unbounded, the chosen N and hence r are unbounded. If the source
has E_r<r/10 eventually, every sufficiently large selected level retains
that condition. This proves the conditional unbounded-level consequence;
it does not force the input recurrences or their first-failure budgets.

**Verification record.** This is an elementary author argument at tier0.
The evidence checks nonminimal recurrences, numerator-dominated orders,
both parities, both primes, weighted endpoints, the sharp length control,
and a full literal large construction. Finite evidence tests the stated
mechanism and gives no asymptotic occurrence theorem.
