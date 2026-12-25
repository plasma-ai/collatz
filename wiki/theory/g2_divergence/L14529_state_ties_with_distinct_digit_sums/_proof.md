---
name: theory/g2_divergence/L14529_state_ties_with_distinct_digit_sums/_proof
desc: |
  A short integer relation would contradict the growth of the
  states. Count independent subsets in thirteen blocks of windows
  and compare their digit sums with the possible state records.
tags: []
sources: []
created: 2026-12-24T03:27:44Z
updated: 2026-12-24T03:27:44Z
---

# theory/g2_divergence/L14529_state_ties_with_distinct_digit_sums/_proof

***

Use the notation of [[theory/g2_divergence/L14529_state_ties_with_distinct_digit_sums/_index|L14529]].
The proof needs the integer recurrence only through $L=2n-1$.
Write $\lambda=9/8$ and $E=1$ in the binary case, $E=7$ otherwise.
For $0\le i\le t\le L$, summing backwards gives
$$
 M_i=\lambda^{i-t}M_t+
 \frac19\sum_{h=0}^{t-i-1}(8/9)^h e_{i+h}.
$$
The correction lies in $[0,E]$. Thus for $C=\lambda^{-L}M_L$
we have $M_i=C\lambda^i+\theta_i$ with $0\le\theta_i\le E$
and $1\le M_0-E\le C\le M_0$. Also $M_i\le M_0\lambda^i$.

## 1. Rank on a block of shifts

Let $v_j=(e_{j+i})_{0\le i<n}$. Take thirteen successive
blocks $[a_j,a_j+r_j)$ of indices with
$$
 a_1=0,\quad r_1=\lfloor n/32\rfloor,\quad
 a_{j+1}=a_j+r_j,\quad
 r_j=\lfloor3(n+a_j)/53\rfloor\quad(2\le j\le13).
$$
Then $n+a_{14}=xn+O(1)$ with
$x=(33/32)(56/53)^{12}<2$. In particular $a_{14}<n$ for
large $n$. The largest digit index is at most $2n-2$ and
the largest state index at most $2n-1$.

Fix a block of start $a$ and length $r$. Suppose the rational
rank $\ell$ of the matrix with rows $v_a,\ldots,v_{a+r-1}$
is less than $r-\lceil\sqrt n\rceil$. Choose $\ell$ independent
columns. Put $H=(16r)^{\lceil r/(r-\ell)\rceil+1}$. The
dot products of an integer vector in $[0,H]^r$ with these
columns take at most $(7rH+1)^\ell<(H+1)^r$ different records,
since $H^{r-\ell}>(8r)^\ell$. Two vectors with the same
record agree on every column. Their difference gives a nonzero
integer polynomial $R$ of degree below $r$ such that
$$
 R(S)e_{a+i}=0\quad(0\le i<n),\qquad
 \log\|R\|_1\le\log(rH)=O(\sqrt n\log n),
$$
where $S$ shifts a sequence forward and the norm sums the
absolute coefficients.

If $R(\lambda)=0$, write $R=(8z-9)Q$ with integral $Q$ by
primitivity. The reverse triangle inequality gives
$\|R\|_1\ge(9-8)\|Q\|_1$. For $w_i=Q(S)e_{a+i}$ the relation
becomes $8w_{i+1}=9w_i$ for $0\le i<n$. The degree has dropped
by one, so $w_n$ uses only available digits. Thus $8^n\mid w_0$,
whereas $|w_0|\le7\|Q\|_1<8^n$. All $w_i$ vanish.
Repeating gives a relation with the same bounds and
$R(\lambda)\ne0$.

Now $y_i=R(S)M_{a+i}$ satisfies $8y_{i+1}=9y_i$ for $0\le i<n$.
Again $8^n\mid y_0$, and
$$
 |y_0|\le M_0\lambda^{a+r}\|R\|_1<8^n
$$
since $a+r<n$ and $1/10000+\log\lambda<\log8$.
But $8^{r-1}R(\lambda)$ is a nonzero integer, so
$$
 |y_n|\ge C\lambda^{a+n}8^{-(r-1)}-7\|R\|_1>0.
$$
Indeed $r\le3(n+a)/53$ and
$\log\lambda-(3/53)\log8>0.000078$. This contradicts $y_0=0$.

## 2. Distinct digit sums

Keep $s_j=r_j-\lceil\sqrt n\rceil$ independent rows in each
block. For large $n$ these sizes are positive and increasing.

For any finite list of real vectors the number of different
subset sums is at least the number of linearly independent
subsets of indices, including the empty set. Induct on the
length, discarding zero vectors. On adding $v\ne0$, each
occupied line parallel to $v$ contributes at least one new
sum, by translating its last point by $v$. The number of
occupied lines is the number of old sums in the quotient
by the span of $v$. Apply induction there to count independent
subsets that extend by $v$, and in the original space for the
subsets omitting $v$.

After choosing $k$ independent rows in earlier blocks, block $j$
has rank at least $s_j-k$ modulo their span. A basis there gives
at least $\binom{s_j-k}{l}$ extensions by $l$ rows when
$0\le l\le s_j-k$. These are exactly the counts in a model where
each block contains the first $s_j$ coordinate vectors. Follow
each possible sequence of block counts in that model. It gives
at least as many independent subsets here, since each step
allows at least as many choices. In the model each coordinate is
omitted or chosen from exactly one block containing it.

Thus the number $D$ of distinct digit sums satisfies
$$
 D\ge\prod_{i=1}^{s_{13}}\left(1+\#\{j:s_j\ge i\}\right).
$$
Put $u_1=1/32$ and $u_j=3(1+\sum_{l<j}u_l)/53$ for $j\ge2$.
Grouping the factors for $s_{j-1}<i\le s_j$ with $s_0=0$ and
using $s_j=nu_j+O(\sqrt n)$ gives
$$
 \log D\ge nA-o(n),\qquad
 A=\sum_{j=1}^{13}u_j\log\frac{15-j}{14-j}.
$$

## 3. Equal state records

Choose one subset $I$ per distinct digit sum. Record its size
and the sums $S_t=\sum_{j\in I}M_{j+t}$ for $t\in T$.
There are at most $n+1$ sizes and
$0\le S_n\le nM_0\lambda^{n+a_{14}}$. Given $S_n$, the backward
formula places each other integer sum in
$$
 [\lambda^{t-n}S_n,\ \lambda^{t-n}S_n+7n].
$$
Hence the log of the number of records is at most
$$
 nx\log\lambda+n/10000+
 (1+n/(10000\log n))\log(7n+1)+O(\log n).
$$
The [rational bounds](evidence/_index.md) give
$A-x\log\lambda-2/10000>0.000434$.
One record thus has at least $\exp(0.000434n-o(n))$ distinct
digit sums. Subtract a fixed member's indicator from the other
indicators in that class. The differences have the required
zeros and give distinct nonzero digit vectors. Removing one
member still leaves at least $\exp(0.0004n)$ for large $n$.
Each resulting $P$ has leading coefficient $\pm1$, so the
rational root theorem excludes $9/8$.
