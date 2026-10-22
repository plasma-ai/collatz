---
name: theory/g1_tower/L858_short_binary_contact_small_poles/_proof
desc: |
  A reciprocal-polynomial construction gives exact degree cancellation,
  coprimality, maximal binary contact, and an exponentially small
  negative pole without meeting logarithmic contact asymptotically.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# theory/g1_tower/L858_short_binary_contact_small_poles/_proof

This is an author-recorded proof by Plasma AI of
[[theory/g1_tower/L858_short_binary_contact_small_poles/_index|L858]].
All definitions are those of the statement. Write $u=u_h$, $A=A_h$,
$Q=Q_h$ and $T=T_h$.

## The polynomial identity and normalization

Put $a_j=b_j/2^j$. Thus $a_0=a_1=a_2=1$ and
$a_j=a_{j-1}+a_{j-2}/2$ for $j\ge3$. Formal series division gives

$$
\frac{1-x^2/2}{1+x-x^2/2}
=\sum_{j\ge0}(-1)^j a_jx^j. \tag{1}
$$

The reversed polynomial $A$ satisfies

$$
-2^{-m}x^{h-1}A(1/x)
=1+\sum_{i=0}^{m-1}\frac{x^{2i+1}}{2^i}
  -\frac{x^{2m+1}}{2^m}.
$$

Modulo $x^{h-1}=x^{2m+1}$ this equals
$1+x/(1-x^2/2)$. Its reciprocal modulo $x^{h-1}$ is the
truncation of (1). Since $h$ is even, the coefficients of $Q$
from degree $h$ down through degree $2$ are exactly
$-2^{h-1}(-1)^j a_j$, for $0\le j\le h-2$.
It follows that

$$
[z^{2h-1}]AQ=T,
\qquad [z^k]AQ=0\quad(h+1\le k\le2h-2). \tag{2}
$$

Indeed the leading product is
$(-2^m)(-2^{h-1})=2^{3m+1}=T$; the subsequent coefficients
vanish by the reciprocal identity. Terms involving $Q$'s constant
or linear coefficient have degree at most $h$ and do not affect (2).

The choice of $u$ also gives

$$
Q(1/2)=1+\frac u2-
 \frac12\sum_{j=0}^{h-2}(-1)^j b_j=\frac12.
$$

Direct summation gives $A(1/2)=2^{-m-1}$, and
$T(1/2)^{2h-1}=2^{-m-2}$. Thus $AQ-Tz^{2h-1}$ vanishes
at $1/2$. By (2) it has degree at most $h$. Dividing it by
$1-2z$ therefore gives a polynomial $P$ of degree at most $h-1$.
Its coefficients are integers: the coefficient recursion for division
by $1-2z$ is integral, and the zero at $1/2$ makes the recursion
terminate. Also $P(0)=Q(0)=1$ and $\deg Q=h$.

The defining identity

$$
AQ-(1-2z)P=Tz^{2h-1} \tag{3}
$$

proves coprimality. Any common complex zero of $P$ and $Q$ would be
zero by (3), contrary to $Q(0)=1$. Their contents are one because
their constant terms are one. Hence they are coprime in
$\mathbb Z[z]$ as claimed.

## Exact binary contact and its first failure

The series $F_0=A/(1-2z)$ is the binary staircase whose bit word
begins $(10)^m0$ and then consists entirely of ones. One can verify
this directly from

$$
[z^n]\bigl((1-2z)F_0\bigr)=c_n-2c_{n-1}:
$$

a one bit contributes zero, while a zero bit at position $j-1$
contributes $-c_{j-1}$ at degree $j$. The zero positions are
$j=2,4,\ldots,2m,2m+1$, with respective preceding coefficients
$2,4,\ldots,2^m,2^m$, precisely the terms of $A$.

At index $h-1=2m+1$ the coefficient of $F_0$ is $2^m$.
It then doubles at every step. In particular its coefficients at
$2h-2$, $2h-1$ and $2h$ are $T$, $2T$ and $4T$.
Identity (3) gives

$$
\frac P Q=F_0-\frac{Tz^{2h-1}}{(1-2z)Q}. \tag{4}
$$

The coefficients before $2h-1$ are unchanged. The coefficient at
$2h-1$ becomes $T$, changing that last bit to zero. Since

$$
\frac1{(1-2z)Q}=1+(2-u)z+O(z^2),
$$

the next coefficient is $(2+u)T$.

All $b_j$ are positive. Pairing the terms of the alternating sum,

$$
u=\sum_{i=1}^m(b_{2i}-b_{2i-1})>0,
$$

because $b_2=2b_1$ and $b_j\ge2b_{j-1}$ for $j\ge3$.
The next ratio $2+u$ is strictly greater than two. Thus the binary
contact is exactly $K=2h$, with the stated literal word.

## The pole and the product

For every $x>0$, the coefficient signs give

$$
Q(-x)=1-ux-\sum_{j=2}^h2^{j-1}b_{h-j}x^j.
$$

This expression is strictly decreasing from one to negative infinity.
It has exactly one positive zero $r_h$, and $r_h<1/u$.
The last paired term of $u$ gives

$$
u\ge b_{h-2}-b_{h-3}\ge\frac12b_{h-2}
\ge2^{h-3}.
$$

Hence $r_h<2^{3-h}$. For $h\ge6$ this already gives
$r_h<1/4$. For $h=4$,

$$
Q(z)=1+2z-8z^2+8z^3-8z^4,
\qquad Q(-1/4)=-5/32<0,
$$

which supplies the remaining case. The pole is genuine by coprimality.
Finally, $Q(0)=1$ and its leading coefficient is $-2^{h-1}$, so

$$
\prod_{Q(\zeta)=0}|\zeta|=2^{-(h-1)}.
$$

This proves the stated geometric mean and all conclusions.

## Contact threshold limitation

Here $\delta=h$ and $K=2h$. The logarithmic threshold is met if and
only if $\log_2h\le16$. The infinitely many large-degree members
therefore do not satisfy the hypothesis of the whole-plateau statement.
Making the pole smaller does not change this contact deficit.
