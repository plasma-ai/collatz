---
name: theory/g2_divergence/L777_uniform_weighted_order_height/_proof
title: Proof of uniform weighted order, forcing, and escape existence
desc: |
  Integral row normalization and pigeonholing give the short pair.
  Literal macro telescoping gives its forcing consumer. An elementary
  Hankel defect identity gives arbitrary-height escape at unbounded
  levels, keeping the missing joint height condition explicit.
tags: []
sources: []
created: 2026-10-20T22:02:05Z
updated: 2026-10-20T22:02:05Z
---

# Proof of uniform weighted order, forcing, and escape existence

***

Use the notation of the
[[theory/g2_divergence/L777_uniform_weighted_order_height/_index|claim]].
The norm of a polynomial is its real coefficient `l1` norm.
The superscripts `F_2(x)` and `F_infinity(x)` will distinguish
the 2-adic and real sums of the same formal series.

## Short integral pairs for every source

The rational order equations are

```text
sum_(k=0..d) q_k b_(j-k)=0,     d+1<=j<=3r.           (1)
```

Multiplication of row `j` by `3^S_j/2^S_(j-d)` changes its
entries to exactly

```text
M_r[j,k]=2^[S_(j-k)-S_(j-d)] 3^[S_j-S_(j-k)].         (2)
```

Both exponents are nonnegative and sum to `S_j-S_(j-d)`.
Thus each entry is an integer between one and `C=3^w_r`.
This is equality over the rationals, not just a modular reduction.

Set `H=nC` and map the `(H+1)^n` integer vectors in
`{0,...,H}^n` by `M_r`. Each image coordinate lies in
`{0,...,H^2}`, because every row sum is at most `nC=H`.
There are at most `(H^2+1)^r` images, and

```text
(H+1)^(2r+1)>(H^2+1)^r.
```

Two vectors therefore have the same image. Their nonzero difference
is an integer kernel vector with sup norm at most `H`. This proves
existence of one short vector, not a short basis or a prescribed
nonzero coefficient.

Let `P` be the stated truncation. It satisfies (1), and every
coefficient of `P` has denominator dividing `Delta_r=3^S_d`.
Therefore `Qhat=Delta_r Q` and `Phat=Delta_r P` are integral.
Since `0<b_j<=1` in the real absolute value,

```text
||P||_1 <= n||Q||_1,
||Qhat||_1+||Phat||_1 <= n(n+1)H Delta_r=B_r.         (3)
```

Finally `w_r<=2r` and `S_d<=2r` prove the uniform upper bound
on `B_r`. All these statements hold for every binary source and
every `r>=1`, without a recurrence or realizer assumption.

## The literal forcing identity and its budget

Put `t=2/3` and `c=217/128`. In the anchor `z=y+1`, the
depth-`d` shortcut word `1^d 0` acts by
`f_d(z)=(3^d z+2^d)/2^(d+1)`. Ordered composition of `222`
and `322` gives, respectively, `x^(-1)z+c` and
`(xt)^(-1)z+c`. Thus any positive literal realization obeys

```text
Z_0=x^N t^S_N Z_N-c sum_(j=1..N)x^j t^S_j.          (4)
```

All `Z_N` are integers, so the first term has valuation at least
`9N+S_N` and tends to zero. Since `F=1+sum_(j>=1)t^S_j X^j`,
(4) proves the necessary identity

```text
F_2(x)=1-128z/217=A/217.                            (5)
```

The actual orbit must also have each prescribed depth equal to
the current anchor's `v_2`; (5) alone asserts no such realization.

For any integer order pair of the indicated degree, the remainder
coefficient at `j>d` is `sum qhat_k b_(j-k)`. Its valuation is
at least `S_(j-d)`. The order makes these coefficients zero through
`3r`. Substituting `x`, whose valuation is nine, therefore gives

```text
v_2(Qhat(x)F_2(x)-Phat(x))>=27r+9+S_(r+1),          (6)
```

unless it is zero. Both `729^d Qhat(x)` and `729^d Phat(x)`
are integers. Multiplying (6) by `217*729^d`, an odd integer,
and using (5) proves the claimed valuation of `I`. Also `0<x<1`
gives its stated archimedean bound.

For pairs satisfying (3), that bound is at most

```text
(|A|+217)n^2(n+1)3^(16r).                           (7)
```

The exact inequality `3^16<2^26` shows that (7) is smaller than
`2^(27r+9)` for all sufficiently large `r`, for each fixed `z`.
A nonzero integer cannot meet both bounds. Hence every budgeted
pair has `I=0` at all sufficiently large levels under (5).

## Aperiodicity and rationality of the formal series

The formal series `F` is rational over `Q` if and only if `eta`
is eventually periodic. One direction follows from
`b_(j+P)=t^a b_j` on a tail when a period has `a` ones.

For the converse, rationality gives a fixed recurrence
`b_(j+L)=sum_(i=0..L-1)c_i b_(j+i)` on a tail, with `L>=1`.
Every `b_j` is nonzero. Normalize the state
`(b_j,...,b_(j+L-1))` by its last entry. Each coordinate belongs
to the finite set `{1,t^(-1),...,t^(-(L-1))}`. The recurrence
determines the next ratio `b_(j+L)/b_(j+L-1)`, which along the
given sequence is either one or `t`, and therefore determines
the next normalized state. A deterministic evolution on this
finite set is eventually periodic. The successive ratios, and
hence the bits of `eta`, are eventually periodic.

This argument uses a recurrence for the whole tail. A finite
prefix recurrence is not assumed to continue beyond that prefix.

For an eventually periodic source, the finite prefix and geometric
tail representing `F` converge at `x` in both absolute values:
the tail ratio is `t^a x^P`, with `P>=1` and `a>=0`. Its real
absolute value is less than one and its 2-adic valuation is
`a+9P>0`. Both evaluations are the same rational expression.
Since `F_infinity(x)>1`, (5) would give `z<0`. Thus an actual
positive integer realizer necessarily has an aperiodic source;
this hypothesis in the escape construction is not an additional
unproved restriction on that realizer.

## An elementary Hankel defect identity

Let `(g_j)_(j>=0)` be a rational sequence, and write
`H_s=det(g_(i+j))_(0<=i,j<s)`. Suppose `H_m!=0`.
There is a unique vector `(c_0,...,c_(m-1))` such that the
residuals

```text
e_j=g_(j+m)-sum_(k=0..m-1)c_k g_(j+k)
```

vanish for `0<=j<m`. If their first later nonzero entry is
`e_(m+v)`, then

```text
H_(m+v+1)=(-1)^[v(v+1)/2] H_m e_(m+v)^(v+1) !=0.    (8)
```

To prove (8), in the matrix of size `m+v+1`, replace columns
`m+s`, for `s=v,v-1,...,0`, by that column minus
`sum c_k` times column `k+s`. Descending order ensures that
all subtracted columns still have their original entries.
The new column has entries `e_(i+s)`. Its first `m` entries
vanish. The bottom-right square is zero when its row and column
indices `a,s` satisfy `a+s<v`, and has the constant nonzero
anti-diagonal `e_(m+v)`. Its determinant gives (8).

If `g_0!=0` and the sequence has only finitely many nonzero
`H_s`, choose the largest such `m`. Formula (8) shows that its
residual can never be nonzero: it is an exact recurrence for
all later indices. Thus its generating function is rational.
Contrapositively, a nonrational generating function with
`g_0!=0` has nonzero `H_s` at unbounded sizes. This conclusion
has been proved here rather than imported from a recurrence theorem.

## Arbitrary-height escape at unbounded levels

Fix a positive integer `z`, put `A=217-128z`, and form the
formal series

```text
G(X)=(217F(X)-A)/(1-X/x)=sum_(j>=0)g_j X^j.          (9)
```

Its coefficients are rational, `g_0=128z!=0`, and its formal
rationality is equivalent to that of `F`. No 2-adic convergence
of this quotient is needed. If `eta` is not eventually periodic,
the preceding two sections give unbounded `s=r+1` with `H_s!=0`.
Under an actual realization, (4) identifies its coefficients as
`g_j=128 b_j Z_j`; this preserves the literal integer-anchor
information but is not needed for the rank argument.

For any polynomial `Q` of degree at most `d`, with `P_Q` the
degree-`d` truncation of `QF`, direct summation of (9) gives

```text
[QG]_d=x^(-d)[217 P_Q(x)-A Q(x)].                  (10)
```

For `d+1<=j<=3r`, the relation defining `G` gives

```text
[QG]_j-x^(-1)[QG]_(j-1)=217[QF]_j.                (11)
```

Let `K_F` be the rational order kernel (1), and let `K_G`
be the common kernel of the `r+1` rows `[QG]_j`,
`d<=j<=3r`. Equations (10)--(11) prove exactly

```text
K_G={Q in K_F: 217P_Q(x)-A Q(x)=0}.                 (12)
```

The matrix defining `K_G` is `(g_(2r+i-k))`,
`0<=i<=r`, `0<=k<=2r`. Its columns `k=r,...,2r`,
in reverse order, give the Hankel matrix `(g_(i+j))`
of size `r+1`. At the nonzero determinant levels its rank
is therefore `r+1`, and `dim K_G=r`. But `dim K_F>=r+1`.
Thus (12) is a proper subspace of `K_F` and the evaluation
functional is nonzero on `K_F`.

Choose a rational vector outside that subspace and clear its
denominators, followed by `3^S_d` for its truncated numerator.
This supplies an integer escaping order pair. No height estimate
is inferred from the determinant. An explicit cofactor construction
from (2), of rank `rho<=r`, only supplies the general coordinate
bound `rho! 3^(w_r*rho)` before the final clearing. At least one
of those rationally spanning cofactor vectors escapes, but this
bound can be quadratic in `r` in its logarithm and is outside
the forcing budget. It is not the missing short selection.

At a level where the functional is nonzero, budgeted order pairs
spanning `K_F` cannot all lie in its kernel. This proves the
conditional spanning version in the statement, and the direct
short-escape version follows immediately from (6)--(7).

## A sufficient real separation test

The real sum converges and `F_infinity(x)>=1`. A positive literal
anchor has `z>=4`, since its first depth is two or three. Hence

```text
(1-x)[F_infinity(x)-A/217]>=128z/729>=x.              (13)
```

For an integer order pair, the real remainder is at most
`||Qhat||_1 x^(3r+1)/(1-x)`. If its integer form `I` vanishes,
its rational values satisfy `Phat(x)=(A/217)Qhat(x)`; combining
this equality with (13) yields

```text
|Qhat(x)|<=||Qhat||_1 x^(3r).                        (14)
```

A strict reverse inequality at unbounded levels is therefore
incompatible with a positive realizer, by the forcing result.
The proof supplies neither (14)'s reversal nor a nonzero evaluated
remainder for an arbitrary short vector. That is the outstanding
selection obligation.

## Source-only integral pairs with a monomial determinant

The following construction gives the more precise two-pair clause
and a second proof of arbitrary-height escape. The series with
coefficients `b_(j+1)` is nonrational when `eta` is not eventually
periodic, and its constant coefficient is nonzero. The Hankel defect
identity therefore gives unbounded `s` with

```text
det(b_(i+j+1))_(0<=i,j<s) !=0.                        (15)
```

Fix one such `s`. Set `D=3^S_(2s-1)` and form the integer matrix
`K[i,k]=D b_(s+i-k)`, for `0<=i,k<s`. Its columns in reverse
order give `D` times the matrix in (15), so `delta=det K!=0`.
All entries have absolute value at most `D`.

Define two denominator polynomials by their integer coefficient
vectors:

```text
q_A,s=delta,
(q_A,0,...,q_A,s-1)^t=-adj(K)(D b_0,...,D b_(s-1))^t,
(q_B,0,...,q_B,s-1)^t=adj(K)(D,0,...,0)^t.            (16)
```

Let `P_A` be the degree-`s-1` truncation of `Q_A F`, and
`P_B` the degree-`s` truncation of `Q_B F`. The matrix equations
give

```text
[Q_A F]_(s+i)=0,         0<=i<s,
[Q_B F]_(s+i)=delta*1_(i=0),  0<=i<s.                 (17)
```

Thus both pairs have order at least `2s`. Their degrees are at
most `s`, with `Q_A` having leading coefficient `delta` at
degree `s`, and `P_B` the same, while `P_A,Q_B` have degree
at most `s-1`. Since their determinant has order at least `2s`
and degree at most `2s`, (17) and these leading coefficients prove

```text
P_A Q_B-P_B Q_A=-delta^2 X^(2s).                     (18)
```

Multiplication of both rows by `Delta=3^S_s` clears every
numerator coefficient; their denominators were already integral.
Each coefficient in (16) is an `s` by `s` determinant with
entries bounded by `D`, so its absolute value is at most `s!D^s`.
The same truncation estimate used in (3) bounds each cleared row's
norm sum by

```text
(s+1)(s+2)s!D^s Delta
 =(s+1)(s+2)s!3^[s S_(2s-1)+S_s].                    (19)
```

Dividing each row by its integer coefficient content can only
decrease its norm. Its determinant remains a nonzero integer
constant times `X^(2s)`. This supplies actual integral pairs,
not an inferred lift of rational row-space information.

For `s>=5`, put `r=ceil(s/2)`. Then `s<=2r` and
`2s>=3r+1`. Both rows are order pairs in the space of the
claim. They cannot both have `A Q(x)-217P(x)=0`, for any
fixed `A`, since (18) is nonzero at `x`. Unbounded `s` give
unbounded such `r`.

The logarithm of (19) may be quadratic in `s`, while the
consumer permits only linear exponential height. In particular,
the source-only pair construction does not prove short escape.
The nonzero determinant proves exactly nonvanishing; (19) records
the actual proved height loss. ∎
