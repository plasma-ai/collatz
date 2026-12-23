---
name: theory/models_computation/L14464_structured_binary_filter_separation/_proof
desc: |
  Small support bounds coefficients by binary minors.
  A finite Schur calculation excludes a Pisot root in the
  critical disk. Cyclotomic factors put a lower bound on the
  coefficient norm of a possible failure.
tags: []
sources: []
created: 2026-12-23T04:48:53Z
updated: 2026-12-23T04:48:53Z
---

# theory/models_computation/L14464_structured_binary_filter_separation/_proof

***

Use the [statement](_index.md) and the
[[theory/models_computation/L14463_binary_filter_separation_by_minors/_proof|proof of L14463]].
Logarithms are to base two unless marked otherwise. Write
$H=\|F\|_1$, $a=\lambda-10^{-7}$. We may assume $h\ge47$
by L14463, and $F(\lambda)\ne0$.

## 1. A sparse recurrence

The $h$ by $h+1$ Hankel matrix with entries $b_{i+j}$ has
rank $h$ by L14463 Section 1. Its kernel is spanned by
the coefficients of $F$. Restrict to the $t$ columns on
the support of $F$. The kernel still has dimension one,
so the primitive coefficients divide out the common content
of the signed maximal minors of $t-1$ independent rows.
In particular
$$
 H\le t\,2^{1-t}t^{t/2},\qquad
 \log H=O(t\log(t+1)).
$$
For $t\le3$ the determinants of orders zero, one and two
are at most one in modulus. Thus
$|F(\lambda)|\ge\lambda^h-\lambda^{h-1}-\lambda^{h-2}$
and $\lambda^6(\lambda^2-\lambda-1)>3$ suffices.

For larger supports let $s_0=0$ and
$$
 s_{j+1}=s_j+\lceil\log_\lambda(2H)+7s_j/\log\lambda\rceil.
$$
For any integer polynomial with at most $t$ terms, norm at
most $H$ and nonzero evaluation, the absolute value at
$\lambda$ is at least $128^{-s_{t-1}}/2$. To see this,
remove any initial power of $X$ and read exponents downwards.
A single term works. At the first gap $j$ of size at least
$s_j-s_{j-1}$, split off the first $j$ terms. Factoring
out their common monomial $X^e$ leaves degree at most
$s_{j-1}$. If this block evaluates to zero, induct on the
remainder. Otherwise the block contributes at least
$\lambda^e128^{-s_{j-1}}$, at least twice the absolute
contribution of the remainder. If there is no such gap
the total degree is at most $s_{t-1}$ and denominator
clearing suffices.

Since $1+7/\log\lambda<9$, we have
$s_{t-1}=O(9^t\log(2H))=o(h)$ for
$t\le(1-\epsilon)\log_9 h$ and fixed $\epsilon>0$.
This proves separation for all sufficiently large $h$ in
this range.

## 2. The disk and the Pisot exclusion

If every root satisfies $|\lambda-\alpha|\ge10^{-7}$,
Section 2 of L14463 gives
$$
 \lambda^3|\lambda-\alpha|/(1+|\alpha|)
 >3\max(1,|\alpha|)^{-30}.
$$
For $r=|\alpha|\le a$ use its concavity estimate. For
$r>a$ use the distance hypothesis and monotonicity of
$r^{30}/(1+r)$ from $a$ onwards. Multiplication and the
Mahler bound there give the result.

It remains to check that no Pisot number lies in the
closed real interval $[\lambda-10^{-7},\lambda+10^{-7}]$.
Suppose $\theta$ is such a number, with minimal polynomial
$P$ of degree $d$. It is not integral of degree one.
Its nonzero constant coefficient has absolute value less
than two, hence one. A quadratic would have integral trace
$\theta\pm1/\theta$, impossible in this interval. For
$d\ge3$ the polynomial cannot be reciprocal up to sign,
since there is only one root outside the unit disk and all
others lie strictly inside. Thus $P(1/\theta)\ne0$ by
irreducibility.

Use the Dufresnoy and Pisot method. Put $x=1/\theta$ and
$$
 f(z)=\frac{P(0)P(z)}{z^dP(1/z)}=\sum u_nz^n,\qquad
 g(z)=\frac{x-z}{1-xz} f(z)=\sum c_nz^n.
$$
The $u_n$ are integers with $u_0=1$. The simple pole at
$x$ cancels in $g$, which is analytic in the disk and
has modulus one on its boundary. Thus $|g|\le1$ and
$$
 c_0=x,\qquad c_n=x(u_n+c_{n-1})-u_{n-1}.
$$

For any real power series $G$ analytic and bounded by one
in the disk, with $G(0)=v$, every coefficient of positive
index $j$ has modulus at most $1-v^2$. Average $G$ over
the $j$th roots of unity acting on its argument, then view
the average as a function of $z^j$. Its derivative at zero
is the coefficient in question. For $|v|<1$, composing
the average with $w\mapsto(w-v)/(1-vw)$ and using Schwarz's
lemma gives the bound. For $|v|=1$ the function is constant.
The same lemma applied directly to $G$ shows that
$$
 (G-v)/(z(1-vG))
$$
is again bounded by one when $|v|<1$. In particular
$c_1=xu_1-(1-x^2)$ forces $u_1\ge0$. Equality for $u_1$
would make the displayed transform of $g$ constant $-1$,
giving $f=1$ contrary to its pole.

The [exact enumeration](evidence/_index.md) starts with
$x$ in the reciprocal interval and $u_1\ge1$. At each
step take every integer $u_n$ allowed by $|c_n|\le1$.
Test the known coefficients of $g$ and its successive
transforms by the preceding bounds. When the constant
interval meets the boundary, test all known coefficients
and retain the branch if undecided. Otherwise compute
one fewer term by series division and repeat. Rounding
outwards can only retain extra candidates. Through indices
$1$ to $19$ the numbers retained are
$$
 2,5,8,7,10,9,8,8,8,8,5,3,3,2,1,1,1,1,0.
$$
Thus the required Pisot number cannot occur. Every other
root of its minimal polynomial would be in the open unit
disk, so the stated factor condition suffices.

## 3. Cyclotomic values

Let $z=1/\lambda$. For $n\ge2$ we claim
$$
 \Phi_n(\lambda)^2\ge(\lambda^2-\lambda+1)^{\varphi(n)}.
$$
Indeed Möbius inversion of $X^n-1=\prod_{d\mid n}\Phi_d(X)$
gives
$$
 \lambda^{-\varphi(n)}\Phi_n(\lambda)
 \ge\prod_{d\ge1}(1-z^d)
 \ge(1-z)(1-z^2)(1-z^3/(1-z))>(1-z+z^2)^6.
$$
The second bound uses the sum of the discarded powers
starting at $d=3$. This suffices when $\varphi(n)\ge12$.
For $n\ge2$ the only remaining totients are at most ten,
by pairing opposite units for $n>2$. The prime power formula
gives $\varphi(n)\ge\sqrt{n/2}$, since only the factor
at two can cost a factor $\sqrt2$. The exact enumeration
checks the nineteen remaining indices through $200$ by
division over proper divisors.

Write $F=CQ$ as in the statement, $d=\deg Q$. Every root
of $C$ gives distance at least $\lambda-1$. If $C$ has
no factor $X-1$, we can use the stronger per-degree bound
$\sqrt{\lambda^2-\lambda+1}$, also valid for $X$ itself.
Denote the applicable bound by $w$. Then failure implies
$$
 H\ge\lambda^{(c-1)h}w^{h-d}128^{-d}
$$
since $Q(\lambda)\ne0$. At the fractions in the statement
this gives $\log H>\gamma h$ with $\gamma=0.405$ for
$c=4$ and $\gamma=0.07$ for the other rows. The checks
raise these comparisons to the thousandth power.

## 4. The two volume comparisons

Use (1), (3) and (5) of L14463 for the first $h+K$
columns, with $K=\lceil h/D\rceil$. Failure requires a
root of modulus $r>a$ by that proof, so $\log r>0.924$.
Put $l=\log(h+1)/h$. For the matrices there let
$L=h^{-1}\log\det(TT^t)$ and $U=h^{-1}\log\det(VV^t)$.
With $q(t)=t\log(e(1+h/t))$ as there, concavity bounds
the average log binomial in (5) by $q(h/(2D))$. Also
$\log\binom{h+K}K\le K\log(e(1+D))$. Thus
$$
 L>K\left(2\gamma-l-\frac{\log(e(1+2D))}{D}\right),
$$
$$
 U<\log h-2+l+\frac{4.5}{h}
   +\left(\frac1D+\frac1h\right)\log(e(1+D))
   -2(0.924)(c-2-1/D).
$$
Here $m-K\ge(c-2-1/D)h$ and
$-2\log(1-1/r)<3$. We have $1.44<\log e<1.45$ from
$2.718<e<2.72$ by the exponential series.

For $c=4$, $h\ge47$, take $D=22$. Then $l<0.12$,
$\log(45e)<7$ and $\log(23e)<6$. We get
$L>0.0169h$ and $U<\log h-4.99$. The maximum of
$\log h-0.0169h$ is at $h=(\log e)/0.0169<86$ and
is less than $\log86-1.44<4.99$.

For $c\ge7$ the table of L14463 permits us to assume
$h\ge2424$. Take $D=150$. Now $l<0.005$,
$\log(301e)<10$ and $\log(151e)<9$. Thus
$L>0.00045h$ and $U<\log h-11$. The maximum of
$\log h-0.00045h$ is at $h=(\log e)/0.00045<4096$
and is less than $12-1.44<11$. Both cases contradict
$L\le U$.
