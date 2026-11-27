---
name: theory/g0_cycles/L2962_sparse_green_cofactors/_proof
desc: >-
  Sparse ordered-row coordinates linearize cyclic minors with paid denominators and give a uniformly nonzero cubic at a positive cycle minimum.
tags: []
sources: []
created: 2026-10-27T22:10:49Z
updated: 2026-10-27T22:10:49Z
---

# theory/g0_cycles/L2962_sparse_green_cofactors/_proof

***

Let the positive exponent word have period $K$, weight $A$, and
extend both the exponents and the actual affine labels to integer indices.
Write $m=x_0$, $B_0=0$, $B_{i+1}-B_i=e_i$, and
$S=\sum_{i=0}^{K-1}3^{K-1-i}2^{B_i}$. Free-root calculations use the
affine continuation of the rows; they do not silently impose closure.

## Sparse coordinates and the closing defect

Put $w_i=2^{B_i}/3^{i+1}$ and let $\sigma_{-1}=0$, with jump $w_i$ at
the integer location $B_i$ and no other jumps. Forward or backward
substitution in the actual rows gives

$$
U_t=m+c\sigma_t
 =\frac{2^{B_{i+1}}}{3^{i+1}}x_{i+1}
 \quad(B_i\le t<B_{i+1}).
$$

For example $U_{-1}=m$; crossing $B_i$ changes the right side by
$c2^{B_i}/3^{i+1}$, exactly its prescribed jump. This proves the identity
in both directions, including predecessors across the minimum.

Let $\lambda=2^A/3^K$. The jumps satisfy $w_{i+K}=\lambda w_i$,
and their mass from $0$ through $A-1$ is $S/3^K$. Therefore

$$
\sigma_{t+A}=S/3^K+\lambda\sigma_t,\qquad
U_{t+A}=\lambda U_t-(\lambda-1)m+cS/3^K.
$$

The last two terms cancel precisely at a closed source
$(2^A-3^K)m=cS$. A local identity with a free root retains this defect.
This distinguishes the actual two-sided source from separately selected
local paths.

## Cofactors and charged height

For increasing integer masks $r_0<\cdots<r_{n-1}$ and
$s_0<\cdots<s_{n-1}$ put $\Sigma_{ij}=\sigma_{r_i-s_j}$. Let

$$
R_{ij}=\Sigma_{ij}-\Sigma_{i0}-\Sigma_{0j}+\Sigma_{00}
\quad(1\le i,j<n).
$$

The root coefficient matrix is the all-ones matrix $J$, of rank one.
Multilinearity makes $\det(mJ+c\Sigma)$ at most linear in $m$.
At $m=0$ it is $c^n\det\Sigma$. Subtract the first column from each
later column, then the first row from each later row. Only the top-left
entry retains $m$, and its cofactor is $c^{n-1}\det R$. Thus, without
any invertibility assumption,

$$
\det(mJ+c\Sigma)=c^{n-1}(am+bc),\qquad
a=\det R,\quad b=\det\Sigma.
$$

Choose an interval containing $-1$ and every mask difference and let $W$
be its total positive jump mass. Then $|\Sigma_{ij}|\le W$.
Each $R_{ij}$ is a difference of two interval masses, each in $[0,W]$,
so $|R_{ij}|\le W$. The determinant expansion gives

$$
|a|\le(n-1)!W^{n-1},\qquad |b|\le n!W^n.
$$

If the first coefficient contraction is the closing seam, then
$2^{B_i}/3^i\le1$ for $0\le i<K$. The corresponding negative-index
ratios in one previous period are these ratios divided by $\lambda>1$.
Consequently every jump in $[-A,A-1]$ is at most $1/3$; for $J_0$
included jumps, $W\le J_0/3$. This is a real bound, not a denominator
bound.

Specifically choose an integer $T$ containing only primes two and three
that clears $\Sigma$. With $R_T$ its rectangle matrix,

$$
a=\frac{T\det R_T}{T^n},\qquad
b=\frac{\det(T\Sigma)}{T^n}.
$$

These denominators and any removed common content must be recorded.
Each $U_t$ is a stated two-three scaling of one actual odd label;
one may enlarge $T$ to clear those scaling coefficients as well. The
resulting raw determinant has homogeneous degree $n$ in the labels.
Clearing a rational unit source by $q$ changes forcing to $q$ and
multiplies that raw determinant by $q^n$.

For comparison, if $C_t=3^K2^{-t-1}U_t$, the matrix with entries
$C_{r_i-s_j}$ has determinant factor

$$
3^{Kn}2^{\sum s_j-\sum r_i-n}
$$

relative to the $U$ determinant. On a closed source, replacing a negative
difference $t$ by $t+A$ uses $C_t=3^K C_{t+A}$; more generally each
signed period shift retains its corresponding three-power. For native multiplier
$\mu$, replace these three-powers by $\mu$-powers; five-powers cannot be
discarded in $|z|_\infty|z|_2|z|_3$.

## Uniform nonvanishing at a positive minimum

Suppose $c>0$, the labels close positively, and $m$ is their minimum with
$m>c$. From $2^{e_0}m\le3m+c<4m$ one obtains $e_0=1$.
If $e_{-1}=1$, then $x_{-1}=(2m-c)/3<m$, impossible; hence
$e_{-1}\ge2$. Also $x_2=(9m+5c)/2^{e_1+1}\ge m$ forces
$e_1\in\{1,2\}$. If $e_1=1$, then
$2^{e_2+2}m\le27m+19c<46m$, so $e_2\le3$.

For $r_i=s_i=i$, $i=0,1,2$, the only required staircase values are
$\sigma_{-2}=\sigma_{-1}=0$, $\sigma_0=1/3$, $\sigma_1=5/9$,
and $\sigma_2=19/27$ if $e_1=1$, or $5/9$ if $e_1=2$.
Expanding the $3$ by $3$ determinant gives respectively

$$
\frac{c^2(m+c)}{27},\qquad \frac{c^2(7m+3c)}{81}.
$$

Both are positive. Explicit raw integer-coefficient actual-label matrices
are, respectively,

$$
\det\begin{pmatrix}
18x_1&27m&27m\\
12x_2&18x_1&27m\\
2^{e_2+2}x_3&12x_2&18x_1
\end{pmatrix}=729c^2(m+c),
$$

$$
\det\begin{pmatrix}
18x_1&27m&27m\\
24x_2&18x_1&27m\\
24x_2&24x_2&18x_1
\end{pmatrix}=243c^2(7m+3c).
$$

The six-term coefficient absolute-sum bounds are
$21384+1215\,2^{e_2+2}\le60264$ and $73872$. Each column is homogeneous
of degree one; these are interleaved actual-label matrices, not an assertion
about the narrower fixed phase-lag template.

## Limits and controls

The nonvanishing conclusion alone does not exclude a cycle. On the original
and modified $306$-state controls the normalized norm is greater than $22$.
For $(1,1,3)$ it is $1/5$, becoming $25$ after literal degree-three
clearing; for $(1,3)$ it is $1$, becoming $343$ after clearing.
For native $3x-1$ through $5$ and $17$, the values are $32/81$ and
$16/27$, both of norm one.

The same local determinant with multiplier $\mu$ gives
$c^2((\mu-2)m+c)/\mu^3$ in the first case and
$c^2((\mu^2-2\mu+4)m+\mu c)/\mu^4$ in the second. At the native
$5x+1$ cycle through $13$, the normalized value $8/25$ has norm $1/25$,
but the raw Green determinant is $78125$: its factor $5^9/8$ is paid.
Through $17$, the corresponding values are $328/625$ and $128125$.

Nor is every ordered free-root cofactor nonzero at closure: for the word
$(1,1,3)$, row mask $(0,1,3)$ and column mask $(0,1,4)$ give
$c^2(5m-19c)/972$, which vanishes at the closed source $19/5$.
All of these controls are recomputed by the shared evidence. They limit
specific implications, not selection among all masks.
