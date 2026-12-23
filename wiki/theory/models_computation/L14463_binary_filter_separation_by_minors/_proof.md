---
name: theory/models_computation/L14463_binary_filter_separation_by_minors/_proof
desc: |
  A large root maps each binary column to a geometric progression.
  Replacing one column bounds every early minor. In high degrees,
  division by monic polynomials gives a conflicting volume bound.
tags: []
sources: []
created: 2026-12-23T04:44:50Z
updated: 2026-12-23T04:44:50Z
---

# theory/models_computation/L14463_binary_filter_separation_by_minors/_proof

***

Use the [statement's notation](_index.md). All logarithms are
to base two. Write $M$ for Mahler measure, $H=\|F\|_1$ and
$N=B-h$, $m=B-2h+1$. We use both the height estimate and the
complementary minors argument of
[[theory/models_computation/L10895_finite_binary_recurrence_height/_proof|L10895]].

## 1. A geometric sequence on binary columns

Write $v_j=(b_j,\ldots,b_{j+h-1})^t$ for $0\le j\le N$.
The first $h$ columns are independent. Otherwise a nonzero
rational row of length $h$ kills them all. Extend the word
forward by $F$. Applying the row to successive columns gives
a sequence satisfying $F$ with $h$ initial zeros. Thus the row
gives a shorter recurrence even on the original word.

Take any $0\le K\le m$. Write $V$ for the first $h+K$ columns
and $T$ for the $K$ coefficient rows of $X^jF$ for $0\le j<K$,
padded to length $h+K$. We have $VT^t=0$. As in L10895 the
complementary maximal minors agree up to sign and a common
nonzero integer factor on the $V$ side. Indeed their signed
lists are proportional by orthogonality and full rank, and
the minors of $T$ have gcd one by pivoting at the first
coefficient nonzero modulo each prime. In particular
$$
 \det(TT^t)\le \det(VV^t).                                      \tag{1}
$$
The empty determinant is one.

For any root $\alpha$ of $F$ the coefficient row of
$F/(X-\alpha)$ maps the columns to $u_j=u_0\alpha^j$ by
the recurrence, with $u_0\ne0$ by independence. For any
$h$ columns of $V$ with nonzero determinant $\Delta$,
express $v_N$ in their basis and apply this row. Cramer's
rule gives
$$
 |\Delta|\,r^N \le D_h\sum_{i=K}^{h+K-1}r^i,\qquad
 D_h=2^{-h}(h+1)^{(h+1)/2},\quad r=|\alpha|>1.                 \tag{2}
$$
Indeed each numerator is a binary determinant, bounded by
$D_h$ by bordering with ones, replacing the old block $A$
by $\mathbf1-2A$ and applying Hadamard's inequality. The
right side uses the largest $h$ available powers.

Taking $K=0$ and using integrality, then taking general $K$
and summing squares, gives
$$
 (r-1)r^{B-2h}<D_h,\qquad
 \det(VV^t)\le {h+K\choose K}D_h^2
 \frac{r^{-2(m-K)}}{(1-1/r)^2}.                               \tag{3}
$$
No root simplicity, reality or nonzero constant term is needed.

## 2. Which root a failure requires

L10895 gives $M\le(3h+1)^{1/4}$ since
$\log(h+m)/m$ decreases with $m\ge2h+1$. Also $H\le2^h M$.
If the desired strict separation fails then
$$
 \prod_{F(\alpha)=0}
 \frac{\lambda^3|\lambda-\alpha|}{1+|\alpha|}
 \le \lambda^{B-h}|F(\lambda)|/H\le1,
$$
with multiplicities. For $r\le1$ each factor exceeds three.
For $1\le r\le a<\lambda$, use the lower bound
$g(r)=\lambda^3(\lambda-r)/(1+r)$. The logarithm of
$g(e^u)$ is concave in $u$ by differentiation.

Use the following choices of $a$ and $p$.

| Degrees | $a$ | $p$ |
| --- | --- | --- |
| $1$ through $14$ | $3/2$ | $0$ |
| $15$ through $31$ | $9/5$ | $5$ |
| $32$ and above | $a_*=\lambda-10^{-7}$ | $30$ |

For the first row $g(a)>1$. In the other rows $g(a)a^p>3$,
so $g(r)>3r^{-p}$ by concavity. At the left endpoint of each
such row $3^{4h}>(3h+1)^p$, and this persists since
$\log(3h+1)/h$ decreases. Thus if all roots had modulus
at most $a$, the product in these rows would exceed
$3^h/M^p>1$. A failure therefore requires some $r>a$.

By (3) it suffices at slope $c=B/h$ or any smaller slope to have
$$
 (a-1)^2 a^{2(c-2)h}4^h>(h+1)^{h+1}.                         \tag{4}
$$
The log of the ratio is concave in $h$. The
[integer checks](evidence/_index.md) verify (4) at both ends
of the first two rows for $c=4$, then at $32$ for $c=4$ and at
the right endpoint in each row of the statement's finite table.
This proves that table.

For the coefficient assertion, use $K=m$. The first and
last square blocks of $V$ have determinants of absolute
values $I f_h^m$ and $I|f_0|^m$ with the same integer
$I\ge1$, by the complementary triangular minors of $T$.
For $1\le h\le60$, $2^{6h+2}>(h+1)^{h+1}$ by the endpoint
checks and concavity. Hence $D_h<2^{2h+1}\le2^m$, giving
$f_h=1$ and $|f_0|\le1$.

## 3. Nonvanishing and a lower bound for short volumes

If $F(\lambda)=0$, write $F=(128X-243)G$ over the integers
by primitivity of the linear factor. The nonzero first
filtered value for $G$ is divisible by $128^N$ since the
sequence advances by $\lambda$ for $N$ steps. But its
absolute value is at most
$\|G\|_1\le2^{h-1}M/243<128^N$ by multiplicativity of
Mahler measure and $3h+1\le4^h$. Therefore
$|F(\lambda)|\ge128^{-h}$.

Orthogonalizing $T$ produces rows $FG_j$ with $G_j$ monic
of degree $j$ minimizing $\|FG_j\|_2$. Every root of $G_j$
lies in the closed unit disk. Replacing a root outside by
its reciprocal conjugate strictly decreases the norm, since
the modulus on the unit circle drops by the constant factor
$1/|\alpha|$ for that root. Here we can minimize over complex
coefficients by orthogonal projection.

Reverse the coefficients of $FG_j$ and divide the reversed
product by $X^jG_j(1/X)$ as a power series through index $h$.
The inverse series is a product of $j$ geometric series with
ratios of modulus at most one times $X$. Its coefficient
norm through that index is at most $\binom{h+j}j$ by counting
nonnegative $j$-tuples of sum at most $h$. The triangle
inequality on shifted vectors then gives
$$
 \log\det(TT^t)\ge
 2K\log H-K\log(h+1)-2\sum_{j=0}^{K-1}\log{h+j\choose j}.       \tag{5}
$$
Indeed $\|F\|_2\le\binom{h+j}j\|FG_j\|_2$ and
$H\le\sqrt{h+1}\|F\|_2$.

## 4. All degrees at slope $1074/125$

It remains to treat $h\ge18000$ since the finite table
at slope $17/2$ stops at $16631$. To cover the intervening
degrees as well, apply (4) from $32$ through $18000$ at
slope $859/100$, using the same endpoint test.

Assume a failure with $B\ge(1074/125)h$. Nonvanishing gives
$$
 \log H\ge (B-h)\log\lambda-7h>0.021h,
$$
since $\lambda^{7592}>2^{7021}$. Take $K=\lceil h/550\rceil$,
so $K/h\le1/500$. For $t>0$ the increasing concave function
$q(t)=t\log(e(1+h/t))$, extended by $q(0)=0$, bounds
$\log\binom{h+t}t$ for integral $t$ by the binomial theorem.
The average of $q(j)$ over $0\le j<K$ is at most
$q(h/1100)<12h/1100$ by concavity and $3\cdot1101<2^{12}$.
As $\log(h+1)<0.001h$, (5) gives
$$
 h^{-1}\log\det(TT^t)>
 K(0.042-0.001-24/1100)>h/30000.
$$

In (3), $\log\binom{h+K}K\le q(h/500)<0.022h$,
$\log r>\log a_*>0.924$ and $m-K\ge6.59h$. Also
$(h+1)\log(h+1)\le h\log h+\log(h+1)+\log e$
and $-2\log(1-1/r)<4$. Thus
$$
 h^{-1}\log\det(VV^t)
 <\log h-2+0.022+0.002-2\cdot6.59\cdot0.924
 <\log h-14.1.
$$
But $\log h-h/30000$ has maximum at $h=30000\log e$,
where its value is less than $\log(45000)-1.4<14.1$.
Here $1.4<\log e<1.5$ follows from $8/3<e<11/4$
by summing the exponential series and bounding its tail.
This contradicts (1) and proves the all-degree bound.
