---
name: theory/g1_tower/L752_three_run_relative_rows/_proof
desc: A sparse rational identity, its relative margin, and two exact selector failures.
tags: []
sources: []
created: 2026-10-20T22:22:04Z
updated: 2026-10-20T22:22:04Z
---

# theory/g1_tower/L752_three_run_relative_rows/_proof

***

This is the author-recorded proof of
[[theory/g1_tower/L752_three_run_relative_rows/_index|L752]] by Plasma AI.

## 1. Parameters and the sparse identity

For M>=64,

```text
(M-1)/3 <= h=ceil((M-1)/3) <= (M+1)/3,
L=floor(5M/8),
h+2<=L,    h+2+L<M,    L<=2h-2.                    (1)
```

For the middle inequality, h+2+L<=23M/24+7/3<M
when M>56. For the last one,
2h-L>=(M-16)/24>=2. The first follows from
L>=5M/8-1 and h+2<=(M+7)/3. In particular h>=21.

First continue the word as 0^h 1^h 0 forever. Its
coefficient sequence is

```text
c_n^*=1             (0<=n<=h),
c_n^*=2^(n-h)       (h<n<=2h),
c_n^*=2^h           (n>=2h).
```

Its generating function is

```text
F_*(z)=[1-2z+z^(h+1)-2^h z^(2h+1)]/[(1-z)(1-2z)].
```

Put G=1+2^h z^h and use P,Q from the statement.
A direct multiplication gives

```text
Q F_* = P-2^(2h) z^(3h+1).                         (2)
```

Since M<=3h+1, this proves the required order-M contact.
The last run in the finite word has length M-1-2h
between 0 and h, so its coefficients are exactly the
required prefix of c_n^*.

Let K=3h+1. Equation (2) also gives

```text
P/Q = F_* + 2^(2h)z^K/Q.
```

Because Q(0)=1, the first K Taylor coefficients agree
with c_n^*. The next coefficient is 2^h+2^(2h),
whereas its predecessor is 2^h. Their ratio is
1+2^h, the first forbidden transition. Thus the rational
model is not being identified with an infinite binary word.

## 2. Primitivity, price and relative width

The roots of Q consist of 1, 1/2 and the roots of G.
At 1 the numerator is -2^h. At 1/2 it is
2^(-h-1). At a root of G it is z^(h+1), which is
nonzero. Hence P and Q are coprime. Their constant
coefficients are 1, so there is no joint integer content.

Their degrees are h+1 and h+2. For h>=3 the two
coefficient blocks of

```text
Q=(1-3z+2z^2)(1+2^h z^h)
```

do not overlap. It follows that the joint height is at
most 3*2^h and

```text
N(Q)=(1+3/2+2/4)(1+2^h/2^h)=6.                    (3)
```

For 0<q<=1/4,

```text
Q(q)=(1-q)(1-2q)[1+(2q)^h]>=3/8.
```

Thus Q(q)/N(Q)>=1/16. The relative remainder factor
is at most 2^(1-M)<1/16 for M>=64, proving strict
relative escape throughout the full interval. In particular
Q(q) is nonzero. The displayed pair has no common factor
requiring a contact or height price.

## 3. Every contact row shares the function

Let U,V be any competing pair, V nonzero. Its initial
valuation v is common to both entries: H_M(0)=1 and
contact M exceed their degrees. After cancelling z^v,
write the pair U_0,V_0. It has contact M-v and degrees
at most L-v.

Equation (2) shows that

```text
V_0 P-U_0 Q=0 mod z^(M-v).
```

The determinant has degree at most L-v+h+2<M-v
by (1), so it is identically zero. Coprimality yields

```text
U_0=P S,    V_0=Q S,    S(0)!=0,
deg S<=L-v-h-2.                                    (4)
```

This is formal equality of rational functions, not equality
of values at a single point. Further common-factor removal
only removes factors of S, so all subsequent rows retain
the same property with no larger degree.

## 4. Exact failure of constant dominance

Write

```text
W=(1-z)(1-2z)S,
V_0=(1+2^h z^h)W.
```

By (1) and (4), deg W<=L-v-h<=h-2. Its two
coefficient blocks are therefore disjoint, and

```text
N(V_0)=2N(W),     V_0(0)=W(0).
```

Since W(1/2)=0,

```text
sum_(j>=1) W_j 2^(-j)=-W(0),
N(W)>=2|W(0)|.
```

Consequently N(V_0)>=4|V_0(0)|, and its nonconstant
weighted mass is at least 3|V_0(0)|. Constant dominance
at radius 1/2 is impossible for every competing row,
regardless of coefficient height, including after any
common-factor cancellations. The successful relative row
in Section 2 is not subject to that stronger restriction.

The optimum can also be computed exactly. Fix v with
t=L-v-h>=2 and orient V_0(0)=1. Write W(z)=U(2z).
Then U has degree at most t, constant coefficient 1,
and U(1)=U(2)=0. Let p be the positive nonconstant
coefficient mass of U and n its negative mass. These
two evaluations imply

```text
n=p+1,       n<=(2^t-1)p.
```

For the second inequality, use
sum_(j>=1) U_j(2^j-1)=0, with weights between 1
and 2^t-1. Hence p>=1/(2^t-2) and

```text
sum_(j>=1)|(V_0)_j|2^(-j)
 >=3+4/(2^t-2).                                    (5)
```

Equality is attained by

```text
U(w)=1-[(2^t-1)/(2^t-2)]w+w^t/(2^t-2).
```

Its two roots 1 and 2 ensure that W is divisible
by (1-z)(1-2z), so this really is an allowed
multiple in (4). At M=64,L=40,h=21,v=0,
the minimum in (5) is 786431/262143. Clearing
the denominator gives an explicit integral attaining row.

## 5. Exact failure of bounded-degree binomial products

Let zeta be a primitive 2h-th root of unity and put
rho=zeta/2. Then rho is a root of G and hence of every
V_0 in (4). If V_0 were a scalar times a product of
the allowed binomials, at least one factor would satisfy

```text
2^s rho^p=2^(s-p) zeta^p=1.
```

Absolute values force s=p, and the order of zeta forces
2h to divide p. That factor has degree at least 2h.
The root 1 of V_0 needs another factor with s=0,
of degree at least 1. Thus any such product has degree
at least 2h+1>L, a contradiction. A leading monomial
does not change either of these nonzero roots.

There is an explicit replacement outside the product class
with that degree budget:

```text
Q(z)=(1-z)[1-(2z)^(2h)] /
      [1+2z+...+(2z)^(h-1)].                       (6)
```

The numerator of (6) is a binomial product of degree
2h+1, too large for the original restriction. Its
geometric factor cancels exactly and leaves degree h+2.
Equations (2)-(3) price and verify the resulting row
directly; no unpriced polynomial division is needed.

## 6. The actual scales and the weaker cone

At every n>=11, M=ceil(16*2^n/(n+6)) is at least
64 and the prescribed word fits the shifted plateau.
Its displayed row has exp(O(M)) height with a uniform
constant and passes relative escape at every actual q_n.
To express it in the normalized integer kernel, multiply
P,Q by c_(L+1) and set W_j=c_(L+1-j)Q_j for
0<=j<=L, padding with zeros. With
beta_j=c_(L+1)/c_(L+1-j) this gives
beta_j W_j=c_(L+1)Q_j. The normalized tail equations
follow from contact. This additional scale is at most
2^(L+1), so the joint price is at most
3*2^(h+L+1), still exp(O(M)) with a uniform constant.
Scaling changes neither the relative ratio nor the
primitive pair obtained by removing joint content.
The shifted windows are disjoint, so the words can be
placed in all of them simultaneously, or in any chosen
cofinal subset, with arbitrary choices elsewhere. This
is a prescribed subfamily, not uniform coverage of all
choice words.

The failure in Section 4 does not defeat the coefficient
cone at a smaller radius. At R=1/7, submultiplicativity
gives

```text
sum_j |Q_j|R^j
 <=(1+R)(1+2R)[1+(2R)^h]
 <=(8/7)(9/7)(9/7)=648/343<2.
```

As Q(0)=1, its nonconstant weighted mass is below 1.
This explains the scope of the repair: a radius-1/7
coefficient test remains viable on this counterfamily,
whereas constant dominance at radius 1/2 is disproved.
Its universal affordable feasibility for arbitrary words
is still an unproved obligation.
