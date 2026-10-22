---
name: theory/g2_divergence/L804_first_failure_modular_selector/_proof
desc: |
  An elementary uniqueness argument certifies the actual jump.
  The first nonzero convolution makes a triangular pivot. An integer
  recurrence bounds the adjugate coefficients and the escaping polynomial.
tags: []
sources: []
created: 2026-10-20T23:49:06Z
updated: 2026-10-20T23:49:06Z
---

# theory/g2_divergence/L804_first_failure_modular_selector/_proof

***

All coefficient and index conventions are those of the statement.
Set L=e-1. Since G(1)=0, write

```text
G=(1-X)C,  C in Z[X],  deg C=L,  C(0)=G(0).
```

C(0)=G(0) is a unit modulo23 by hypothesis. On indices n>=L+2=e+1, the identity
[Cg]_n=[GF]_n uses only g_j with j>=2. Thus C/C(0) is a normalized
order-L recurrence for the first m differences and, by the definition
of N, for all differences through g_(N-1).

## Why this is an actual jump

We first prove the finite uniqueness fact needed here. Let a sequence
over a field have length m>=2L and complexity exactly L>=1. Write its
generating polynomial as B. For any normalized order-L recurrence C_i,
there is a polynomial P_i of degree at most L-1 with

```text
C_i B-P_i=0 modulo X^m,  deg C_i<=L,  C_i(0)=1.
```

Two such pairs satisfy C_1 P_2-C_2 P_1=0: this polynomial has degree
at most 2L-1<m and is divisible by X^m. Reduce their common rational
function to A/B_0, with B_0(0)=1 and coprime A,B_0. Then
C_i=B_0 U_i and P_i=A U_i. Put
h=max(deg B_0,deg A+1). The order identity also holds for B_0 and A,
because U_i(0) is nonzero. Consequently h<L would give a recurrence
of smaller order, contrary to minimality. Thus h=L, and the degree
bounds force each U_i to be constant. Normalization makes both
constants one. This proves uniqueness. The zero rational function
would make the whole input sequence zero and is excluded by L>=1.

Complexity cannot decrease when a prefix is extended. The supplied
recurrence therefore makes L_g(N-2)=L. Its discrepancy at g_N is
delta=[GF]_N. Since all signs are odd and G(1)=0, delta is even.
In case (A), it is nonzero with |delta|<=W<=16. In case (B),
0<|delta/2|<=16. Either condition makes delta nonzero modulo23.
Any order-L recurrence on the longer prefix would restrict to the
unique normalized recurrence already identified, and would fail at
g_N. Hence

```text
L_g(N-1)>L_g(N-2)=L.
```

This is precisely the actual jump index N_1=N-2 and level
r=ceil((N_1+1)/2)=floor(N/2).

A useful stronger lower bound follows from the same polynomial
calculation. Let n=N-2, and let a normalized recurrence C' of order
L' work through the new difference. The cross polynomial with the old
pair has a nonzero coefficient in degree n, since its first discrepancy
is delta/C(0). Its degree is at most L+L'-1. Thus

```text
L_g(N-1)>=N-1-L.                                      (1)
```

No asserted equality or outside recurrence-update theorem is needed.

## A triangular integer pivot at the selected level

Since N>=m+2>=2e, one has r>=e>=2. Put s=2r+1-N, which is zero
when N is odd and one when N is even. Let V have the r polynomial
columns X^(s+j)G, 0<=j<r, in coordinates 0,...,2r. Their degrees
are at most e+s+r-1<=2r. Direct convolution gives

```text
M_r V=2D,       D[i,j]=[GF]_(N+i-j)/2.
```

Every entry of D is integral, again because G(1)=0 and the letters
are odd. For i<j the index lies between N-r+1 and N-1; the former
is at least e+1. All these coefficients vanish. Thus D is lower
triangular Toeplitz with diagonal d=delta/2, and

```text
det D=d^r,  0<|d|<=16,  |D[i,j]|<=W/2.
```

In particular d is a unit modulo23. This independently proves that
M_r has row rank r over23. For h=M_r e_0 put v=adj(D)h and define

```text
Q=2d^r-X^s G sum_(j=0)^(r-1) v_j X^j.                 (2)
```

All coefficients are integers. The identities Dv=d^r h and
M_r V=2D show M_r Q=0. Since G(1)=0,
Q(1)=2d^r is nonzero modulo23. The all-ones row therefore does not
annihilate ker_F23 M_r, so appending it raises the rank to r+1.
The jump, the two ranks and the integral selector all concern this
same unshifted level r.

## The entire height bound

Write d_j=D[j,0] and D_0=|d|. Define integers

```text
u_i=d^i h_i-sum_(j=1)^i d_j d^(j-1) u_(i-j),
v_i=d^(r-i-1)u_i,                    0<=i<r.
```

This is the triangular solution Dv=d^r h, without any denominator
being suppressed. For case (A), put B=W/2 and C_0=D_0+B<=W.
Since |h_i|=1, induction and a geometric sum give

```text
|u_i| <= D_0^i+B sum_(j=1)^i D_0^(j-1) C_0^(i-j)
      = C_0^i,
|v_i| <= D_0^(r-i-1) C_0^i <= W^(r-1).
```

Apply the coefficient convolution bound to (2). It yields

```text
||Q||_infinity <= 2(W/2)^r+W*W^(r-1)
               <= 2W^r <= 2^(4r+1) <= 2^((9/2)r), r>=2.
```

For W<=8 the stronger bound 2^(3r+1)<=2^(4r) also holds. Since
G(1)=0, |G(0)|<=W/2<=4; thus the initial normalization is valid
over5. Also 0<|d|<=4 makes every preceding argument valid over5,
provided the initial minimal-complexity hypothesis is over5.

For case (B), use the actual ordered coefficients d_j rather than
their common upper bound. Induction gives |u_i|<=16^i: the step is

```text
|u_i| <= D_0^i+sum_(j=1)^i |d_j|D_0^(j-1)16^(i-j)
      <=16^i.
```

As D_0<=16, this gives |v_i|<=16^(r-1). Therefore

```text
||Q||_infinity <=2D_0^r+W16^(r-1)
               <=2^(4r+1)+2^((9/2)r-4)
               <=(1/2+1/16)2^((9/2)r),  r>=4.
```

The displayed integer partial-sum condition is an exact sufficient
certificate. Its finite thresholds and every ordered discrepancy are
part of the hypothesis. Neither a good real inverse, a product of
heights nor the size of det D can replace that condition. Its bound
W<=2^(r/2) permits unbounded recurrence weights.

## The unbounded-level consequence

If an infinite sign source is not eventually periodic, G cannot remain
a recurrence forever. Its nonzero constant coefficient determines each
next letter from the preceding e letters. Only finitely many sign states
exist, so an infinite trajectory obeying that recurrence would repeat a
state and become periodic. Therefore the first failure N is finite.

If the input hypotheses, including (A) or (B) at the first failure,
occur for unbounded lengths m in one source,
their first failures satisfy N>=m+2. The constructed levels r are
therefore unbounded, even if several input prefixes choose the same
failure. The single rate c=9/2 is independent of G, its degree, m, N
and the source. If E_r<r/10 eventually for that source, the selected
levels beyond its threshold retain the low-score condition as well.

**Verification record.** This is an elementary author argument, tier 0.
Its hypotheses do not assert that the required recurrence and
first-failure budgets occur for every source. Finite exact controls
and the large first-failure example are provided by
[[theory/g2_divergence/L803_actual_jump_height_separation/evidence/_index|L803's
evidence]]. The controls include weights18 and32 for the weighted
case, both parities and diagonal16. They test the construction and
do not prove the missing structural implication.
