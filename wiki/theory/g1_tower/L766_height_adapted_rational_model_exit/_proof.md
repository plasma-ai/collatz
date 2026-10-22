---
name: theory/g1_tower/L766_height_adapted_rational_model_exit/_proof
title: Height-adapted rational-model exclusion
desc: |
  Real growth under rationality, a short integer contact row,
  and a dimension count price the single-model branch. Factor
  extraction preserves a strict model-size gap and a strict
  cleared-form precision gap.
tags: []
sources: []
created: 2026-10-20T19:50:33Z
updated: 2026-10-20T19:50:33Z
---

# Height-adapted rational-model exclusion

This is the author proof of
[[theory/g1_tower/L766_height_adapted_rational_model_exit/_index|L766]],
by Plasma AI. The argument is elementary and includes its
normalization and height estimates.

## 1. Rationality gives real growth as well as an upper height bound

Put `A_j=sum_(i<j)d_i` and `P_j=3^A_j/2^r_j=2^E_j`.
All gaps are positive, since d_j>=6 and alpha>3/2.
The gap definition gives

```text
E_(j+1)-E_j
  = {(alpha-1)d_j}+2-b_j in (1,3),
j<E_j<3j                         (j>=1).
```

Here alpha is irrational: a rational relation between log_2(3)
and 1 would equate a positive power of 3 with a positive power
of 2. The contribution of run j to the real sum S is exactly

```text
S_(r_(j+1))-S_(r_j)
  =2^(-E_j)[1-(2/3)^d_j].
```

Consequently S has a real limit S_infinity, and

```text
0<S_infinity-S_(r_j)<2*2^(-E_j).                    (1)
```

For completeness the literal 2-adic tail gives

```text
y_j=2^E_j(nu+S_(r_j)),
v_2(y_j+1)=d_j.                                    (2)
```

Indeed the current one-run contributes `1-(2/3)^d_j`
to the normalized negative tail. Its following tail starts
at valuation `d_j+g_j`, so `y_j+1` has valuation exactly
d_j, since g_j>=1. In particular y_j is a 2-adic odd
integer and is never -1.

Suppose nu=A/B is rational, reduced with B>0. Since nu is
2-integral, B is odd. Define the integer carry

```text
C_t=3^O_t S_t.
```

Constants with subscript nu below may depend on this
fixed word as well as on the hypothetical rational seed.
They do not depend on the run index.

At a run start,

```text
y_j=(A 3^A_j+B C_(r_j))/(B 2^r_j).                  (3)
```

The numerator is an integer divisible by `2^r_j`, because
y_j is 2-integral and B is odd. Thus its reduced denominator
divides the fixed B. Equations (1) and (3) also give

```text
H(y_j)<=C_nu 2^E_j.                                (4)
```

If `nu+S_infinity=0`, (1) would put every y_j strictly
between -2 and 0. Then `B(y_j+1)` would be an integer
strictly between -B and B. By (2) it is nonzero and has
2-adic valuation d_j. This is impossible when `2^d_j>B`.
Therefore `nu+S_infinity` is nonzero. Since
`nu+S_(r_j)` tends to this nonzero real number, there are
positive constants c_nu,C_nu such that

```text
c_nu 2^E_j<=|y_j|<=C_nu 2^E_j                     (5)
```

eventually. This proves the first conclusion, for either
sign of nu and either sign of the limiting offset.

The real limit S_infinity has not been identified with the
2-adic sum. Only the hypothetical equality
`nu=-S_infinity` was excluded using (2) and the fixed
denominator.

## 2. The local contact and integer form

At a permitted anchor `k=k_n` the depth is `d=n+6`.
The plateau runs from index `2^n-1` through `2^(n+1)-2`.
Its remaining length, including run k, is
`2^(n+1)-1-k>=2^(n-1)`. Also k is comparable to 2^n,
uniformly over the permitted anchors. Put

```text
h=d alpha,     E=E_k,       M=ceil(2E/h),
L=floor(M/2+M/sqrt(h)),
G=floor((alpha-1)d)-2,       a=d+G=floor(h)-2,
D=3^d,         x=2^a,       q=x/D,       u=2^d/D.
```

Then

```text
1/8<q<1/4,     2<h-a<3,
M h=2E+O(h),   M=O(k/d),    M->infinity.
```

Thus the windows fit eventually. At the middle anchor
`k=3*2^(n-1)-1`, the preceding same-depth block also
has exactly `2^(n-1)` runs. No preceding block is
used in this proof. Also `h=o(E)` and
`M=o(E)`. Every constant implicit here is independent
of the choice sequence.

Write `c_i=2^(sum_(j<i)b_(k+j))`, including c_M.
Iterating the exact one-block identity gives

```text
y_k=-(1-u)H_M(q)+q^M c_M y_(k+M).                  (6)
```

Let integer polynomials P,Q have degree at most delta,
coefficient height C, and contact
`QH_M-P=0 modulo z^K`, where 1<=K<=M.
Homogenize to the same degree:

```text
P^h=D^delta P(q),          Q^h=D^delta Q(q).
```

For `y_k=N_k/B_k` reduced, B_k odd, define

```text
I=B_k(D-2^d)P^h+N_k DQ^h.                          (7)
```

Equation (6), `v_2(q)=a`, and 2-integrality of the
tail give

```text
v_2(I)>=aK,                                       (8)
```

including I=0. The real estimates `q<1/4` and
`sum_(j=0)^delta q^j<4/3` give

```text
|I|<=4 H(y_k) C D^(delta+1).                       (9)
```

These two bounds are a contradiction only after I is
proved nonzero.

## 3. A short integer row exists without a spanning assertion

For sufficiently large n, put `u_0=L+1`, `r=M-L-1` and
`t=u_0-r=2L+2-M`. The coefficients Q_0,...,Q_L obey
r integer homogeneous equations: the coefficients of
`QH_M` at indices L+1 through M-1 must vanish. Their
matrix entries are nonnegative integers at most
`2^(M-1)`.

Take the integer cube `[0,H]^(u_0)` with

```text
J=ceil(r[M+log_2(u_0)]/t)+1,        H=2^J.
```

Its images under this matrix number at most

```text
(u_0 2^(M-1)H+1)^r <= (u_0 2^M H)^r.
```

The choice `Jt>r[M+log_2(u_0)]` ensures that there
are more cube points than images. Subtract two
distinct points with the same image to obtain a nonzero
integer Q with coefficient height at most H.
Let P be the truncation of `QH_M` through degree L.
Then `(P,Q)` is in V_n and

```text
log_2 height(P,Q)<=J+L+log_2(u_0).                 (10)
```

This constructs one short row. It makes no assertion
that short rows span V_n.

The uniform bound needed below follows from

```text
t>=2M/sqrt(h),       r<=M/2,
J<=M sqrt(h)/4+sqrt(h) log_2(u_0)/4+2.
```

Since `M` is comparable to `2^n/n`, `h` is comparable
to n, and `log_2(u_0)=O(n)`, all terms of order M
or a fixed power of n are `o(M sqrt(h))`.

## 4. One rational-function direction prices the reduced model

Assume all rows in V_n have pairwise zero polynomial
determinant. Choose a coprime integer representative
`(P_*,Q_*)` of their common Q(z)-line, with joint
coefficient content one. Put

```text
delta=max(deg P_*,deg Q_*),
K=min(M,ord_z(Q_*H_M-P_*)),
v=M-K.
```

Use `ord_z(0)=infinity`. Every polynomial pair on this
line is `A(z)(P_*,Q_*)` with A in Q[z], because P_*
and Q_* are coprime. Such a pair has contact M exactly
when A is divisible by z^v. Therefore

```text
dim_Q V_n=L-delta-v+1.
```

The r equations on L+1 coefficients used in Section 3
give `dim_Q V_n>=2L+2-M`. Hence

```text
delta+v<=M-L-1,
delta<=M/2-M/sqrt(h),      K-delta>=L+1.             (11)
```

In particular K>=1, and `Q_*(0)` is nonzero: otherwise
contact at zero would make `P_*(0)=0`, contrary to
coprimality.

Apply this reduction to the short row in (10).
Gauss's lemma for the primitive pair shows that
`(P,Q)=g(P_*,Q_*)` for an integer polynomial g.
One way to see the scalar issue is to write a rational
multiplier as `(a/b)g_0` with coprime a,b and primitive
integer g_0. Integrality of both products, and joint
content one of the pair, force b=1.

We use the following elementary factor-height bound.
If `F=GH` are nonzero integer polynomials and deg F<=L,
then

```text
height(G)<=2^L sqrt(L+1) height(F).                 (12)
```

To prove it, for
`F(z)=a product_i(z-rho_i)` put
`M(F)=|a| product_i max(1,|rho_i|)`.
The coefficient formula gives
`height(G)<=2^(deg G) M(G)`.
Mahler measure is multiplicative and M(H)>=1 for a
nonzero integer H, so M(G)<=M(F). Finally the circle
integral of log|F| equals log M(F): for each linear
factor its mean is log max(1,|rho_i|), as follows
by the power series for log(1-z) inside the unit
circle and by a radial limit at its boundary.
Concavity of log and the coefficient orthogonality
identity on that circle give

```text
M(F)<=[integral_0^1 |F(exp(2 pi i t))|^2 dt]^(1/2)
     =[sum_i |F_i|^2]^(1/2)
     <=sqrt(L+1) height(F).
```

This proves (12). Applying it to each entry of (10)
yields

```text
log_2 C_*
  <=J+2L+(3/2)log_2(u_0)
  <=(1/4+o(1))M sqrt(h).                           (13)
```

The o(1) is uniform in the choice word.

The contact K in (11) is intrinsic to the coprime
model. It is not replaced by the possibly smaller
bound obtained by stripping the common monomial
from just one short row.

## 5. Model size gives literal non-equality

First suppose `Q_*(q)=0`. Then `P_*(q)` is nonzero
by coprimality. The integer I in (7), for this reduced
pair, is nonzero.

Otherwise `D^delta Q_*(q)` is a nonzero integer.
Consequently the model

```text
xi=-(1-u)P_*(q)/Q_*(q)
```

satisfies

```text
|xi|<=(4/3) C_* D^delta.
```

Equations (11)--(13) give

```text
log_2 max(1,|xi|)
  <=(M/2)h-M sqrt(h)+(1/4+o(1))M sqrt(h)
  <=E-(3/4-o(1))M sqrt(h).
```

This is strictly less than `log_2|y_k|=E+O_nu(1)`
for all sufficiently large n, by (5). Thus xi is
not y_k. Again I is nonzero. No sign condition on
xi, P_*/Q_* or y_k has entered the argument.

## 6. The precision margin contradicts a nonzero integer

Using (4), (9), and (13),

```text
log_2|I|<=(delta+1)h+E+log_2 C_*+O_nu(1).
```

Since K<=M, `h-a<3`, and `K-delta>=L+1`,

```text
aK-log_2|I|
  >=(K-delta-1)h-E-3M-log_2 C_*-O_nu(1)
  >=Lh-E-3M-log_2 C_*-O_nu(1)
  >=(3/4-o(1))M sqrt(h)-O_nu(1)
  ->infinity.
```

For large n this contradicts (8): a nonzero integer
divisible by `2^(aK)` has absolute value at least
`2^(aK)`. Therefore rationality permits only finitely
many n with the stated one-direction property.

This proves the conditional irrationality assertion.
The remaining degree-L space may have two directions
over Q(z); that branch has not been excluded.

## 7. The necessary minimum-degree band

Suppose a nonzero order-M row R has degree less than
M-L. It belongs to V_n. Its determinant with any row
of V_n has degree less than M and vanishes to order
at least M, so is identically zero. Thus every row
of V_n lies on the same Q(z)-line as R. Rationality
excludes this situation for all sufficiently large n,
by Section 6.

The lower bound on the minimum degree is therefore
M-L. At degree `floor(M/2)`, the same homogeneous
equation count as in Section 3 has positive nullity,
so a nonzero row of at most that degree exists.
This proves the stated upper bound as well. No
height claim for a minimum-degree row is needed.

## Verification record

Author-recorded proof, tier 0. The complete argument is
contained in this file and uses no external arithmetic
approximation theorem. The finite controls accompanying
the research construction concern different screening
claims and are not evidence for the unbounded implication
proved here.
