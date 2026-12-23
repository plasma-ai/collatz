---
name: theory/models_computation/burst_compression/L14469_one_bit_interior_minima/_proof
desc: |
  Compute both image indices by Vandermonde minors. The
  unchanged Gaussian rows form a primitive basis on the
  shortened rectangle. A complementary minor bounds their
  weighted volume from below.
tags: []
sources: []
created: 2026-12-23T04:45:43Z
updated: 2026-12-23T04:45:43Z
---

# theory/models_computation/burst_compression/L14469_one_bit_interior_minima/_proof

***

We prove the [claim](_index.md) by integer linear algebra.
Write $q=8/9$, $h=9$ and use the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/conventions|profile conventions]].
The cumulative count at $j$ includes positions strictly below $j$.
Thus for $1\le i\le n$, $1\le k\le 2n-1$ the exponent is
$$
 \Phi(i-k)=\binom{i-k}{2}-[i-k\le 2-2n].
$$
Only $(1,2n-1)$ changes. Put
$$
 o_k=n^2-\lfloor k^2/4\rfloor,\quad
 s_k=n^2+nk-\lceil3k^2/4\rceil,\quad w_k=s_k-o_k.
$$
The equations are
$$
 \sum_k 8^{o_k}h^{-s_k}q^{\Phi(i-k)} Z_k=0.
$$
Normalize row $i$ by multiplying by $8^{-m_i}h^{g_i}$ with
$m_i=\min_k(o_k+\Phi(i-k))$, $g_i=\max_k(s_k+\Phi(i-k))$.
Use this integral matrix $A$ for both index calculations.
The norm of $Z$ is $\max_k h^{-w_k}|Z_k|$.

## 1. The changed column

In $\mathbb Z[1/6]$ the row and column scalings above
are units. Without the change, factoring
$\binom{i-k}{2}=\binom i2+\binom{k+1}2-ik$ leaves entries
$q^{-ik}$. Every maximal minor is divisible in this ring by
$$
 G_n=\prod_{j=1}^{n-1}(9^j-8^j)^{n-j}.
$$
Indeed the minor on columns $k_1<\cdots<k_n$ evaluates
the powers $k_1,\ldots,k_n$ at the consecutive nodes
$q^{-1},\ldots,q^{-n}$. As an alternating polynomial it is
divisible over the integers by the Vandermonde product on
those nodes. Consecutive columns give equality up to units.
In particular deleting column $2n-1$ leaves index $G_n$
away from two and three.

A minor containing the last column changes by its cofactor
times a unit since $q^{-1}-1=1/8$. The cofactor uses consecutive
rows $2,\ldots,n$, so it is divisible by $G_{n-1}$, with equality
up to units for the other columns $1,\ldots,n-1$. Since
$G_{n-1}\mid G_n$, the ideal of changed maximal minors together
with the unchanged ones is exactly $(G_{n-1})$. All factors
of $G_{n-1}$ are prime to six, so $g=G_{n-1}$.

By the integer elementary divisor theorem the index of a full
rank column image is the gcd of its maximal minors. Modulo the
image without the last column, the full image is cyclic generated
by that column. Its order has part prime to six equal to
$G_n/G_{n-1}=D_{n-1}$. A relation kills this generator by its
last coefficient. Consequently any vector using this coordinate
has norm at least $h^{-(n-1)}D_{n-1}$.

## 2. The integral basis without the last column

Use the Gaussian rows of
[[theory/models_computation/burst_compression/L12749_interior_edge_replacements/_proof|L12749]],
with an overall sign choice. For $1\le a\le r$ let
$$
 V_{a,a+l}=(-1)^l(8h)^{\lfloor(l-a)^2/4\rfloor}
       h^{l(n-l)}{n\brack l}_q\quad(0\le l\le n)
$$
and set the other entries to zero. Here $\,{n\brack l}_q$ is
$\prod_{j=1}^l(1-q^{n-l+j})/(1-q^j)$. Its recurrence
$\,{n\brack l}_q={n-1\brack l}_q+q^{n-l}{n-1\brack l-1}_q$
with boundary values one shows it is a monic polynomial of
degree $l(n-l)$ with nonnegative integer coefficients and
constant term one. Thus $V$ is integral. Its weighted rows are
$$
 h^{-w_{a+l}}V_{a,a+l}
 = h^{-a(n-a)} B_{a,a+l},\qquad
 B_{a,a+l}=(-1)^l q^{\lfloor(l-a)^2/4\rfloor}{n\brack l}_q.
 \tag{1}
$$
Here $B$ vanishes elsewhere and
$w_{a+l}=a(n-a)+l(n-l)+2\lfloor(l-a)^2/4\rfloor$.

On the shortened rectangle the weighted equations reduce to
$\sum_k q^{o_k+\binom{k+1}2} B_{a,k} X^k=0$ at $X=q^{-i}$.
Indeed
$$
 o_{a+l}+\binom{a+l+1}2+\lfloor(l-a)^2/4\rfloor
       =n^2+\binom{a+1}2+\binom{l+1}2.
$$
After removing the common monomial the polynomial is
$\prod_{j=1}^n(1-q^j X)$ by the same recurrence. This proves
the equations also as identities in an indeterminate $q$.

The first $r$ columns of $V$ give a triangular minor supported
on primes two and three. On columns $2,4,\ldots,2r$, the square
matrix is diagonal modulo both primes, since $l-a$ there is even
and the power of $8h$ is positive off the diagonal. The diagonal
is a unit at both primes by the constant and leading coefficients
of the Gaussian polynomial. Thus the gcd of the maximal minors of
$V$ is one. The integer elementary divisor theorem gives a
saturated span. Its rank $r$ equals the kernel dimension after
deleting the last column, so these rows give the full basis there.

The Gaussian polynomial is at most $\binom nl\le2^n$ and at most
$C$ at our $q$. The infinite product defining $C$ converges
by geometric summability. All rows have norm at most
$2^n h^{-(n-1)}$. Since $D_3=17\cdot217>2^4$ and each further
factor exceeds two, the last-coordinate lower bound is larger.
Hence the first $r$ minima agree with those in the shortened
lattice.

## 3. A minor with no small real factor

Let $I=\{2,4,\ldots,2r\}$, $J=\{1,\ldots,2n-2\}\setminus I$.
Then
$$
 |\det B_I|=
 \frac{\prod_{i<j,\ i,j\in J}(1-q^{j-i})}
      {\prod_{1\le i<j\le n}(1-q^{j-i})}\ge1.
$$
To see this, work first over $\mathbb Q(q)$. Compare the minor
on $I$ with that on $1,\ldots,r$. Maximal minors of a kernel
basis are proportional up to signs to complementary minors of
the equation matrix. This follows by making a nonsingular
column block of the equations the identity and solving for
those coordinates. The comparison minor of $B$ is triangular
with diagonal entries powers of $q$. Its complement consists
of $n$ consecutive columns. The equations of Section 2 have
column weights that are powers of $q$, so the Vandermonde
formula on the nodes $q^{-k}$ gives the displayed ratio up to
a sign and a power of $q$. As $q$ tends to zero the even-column
matrix tends to a diagonal matrix with entries $\pm1$. The power
must be zero. The ordered differences in $J$ dominate the
corresponding differences for consecutive columns.

Put $U=\sum_{a=1}^r a(n-a)$. The determinant of any $r$
independent weighted vectors in the shortened lattice on $I$
has magnitude at least $h^{-U}$ by the integral basis and (1).
Expanding the determinant for vectors attaining the successive
minima bounds it above by $r!\prod_{i=1}^r\lambda_i$. Conversely
the basis rows ordered by norm give
$\prod_{i=1}^r\lambda_i\le C^r h^{-U}$.

Finally $U-\sum_{j=1}^r j(n-1-j)=H$ and
$$
 g=h^{U-H}\prod_{j=1}^r(1-q^j)^{n-1-j}.
$$
The product lies between $C^{-r}$ and one, proving the
two-sided estimate. It is also at least $9^{-H}$ by bounding
each factor $1-q^j$ below by $1/9$. Thus the lower bound
$9^{-2H}/r!$ suffices at every order. Indeed $9^2<2^7$ and
$r!\le2^{r(r-1)/2}$ give $7H+r(r-1)/2<4n^2$.
