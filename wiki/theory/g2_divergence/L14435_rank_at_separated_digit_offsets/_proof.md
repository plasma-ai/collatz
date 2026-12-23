---
name: theory/g2_divergence/L14435_rank_at_separated_digit_offsets/_proof
desc: |
  Divide out any factor 8X-9 while keeping each block relation.
  The resulting integer observations have a common growth factor.
  Separate their leading coefficients by powers of two, count
  sums across both offsets and bound the rank by counting images.
tags: []
sources: []
created: 2026-12-23T03:06:49Z
updated: 2026-12-23T03:06:49Z
---

# theory/g2_divergence/L14435_rank_at_separated_digit_offsets/_proof

***

We prove [[theory/g2_divergence/L14435_rank_at_separated_digit_offsets/_index|L14435]]
from the integer recurrence $8M_{i+1}=9M_i-e_i$ and elementary
counting. Use the parameters $t,k,d,m,a,n,L$ of the statement.
Write $\log=\log_2$, $\lambda=9/8$, $\beta=\lambda^m$ and
$F=2^{2k}$. We use
$$
 9^6>2^{19},\qquad \lambda^{18}>8,\qquad
 \log\lambda<17/100 .
$$
The first inequality is $531441>524288$. Cubing gives the second.
For the third, $72\cdot9^{20}<95\cdot2^{63}$ and
$95^5<4\cdot72^5$ give $9^{100}<2^{317}$.

## 1. Removing a root at $9/8$

Suppose the matrices at two offsets $p_1,p_2$ with
$0\le p_1<p_2\le34k$ and $p_2-p_1\ge24k$ have short relations.
Fix $p\in\{p_1,p_2\}$ and write its vector as a nonzero polynomial
$f(X)=\sum_{j=0}^h f_jX^j$ of degree $h<n$, with
$\|f\|_1=\sum_j|f_j|\le F$. For every $0\le i<19d$, put
$u=t+im+p$. The rows for block $i$ say exactly that
$$
 \sum_{j=0}^h f_j e_{u+s+j}=c_i\qquad(0\le s<a)                   \tag{1}
$$
for some integer $c_i$. All indices through $u+h+a$ lie inside
this block since $p+h+a\le34k+(20k-1)+6k=m-1$.

If $f(\lambda)=0$, write $f=(8X-9)g$ with integral $g$.
Indeed, multiplying $f(9/8)=0$ by $8^h$ and reducing modulo eight
gives $8\mid f_h$. Subtract $(f_h/8)X^{h-1}(8X-9)$ and repeat
at lower degree. A constant vanishing at $\lambda$ is zero.
The reverse triangle inequality gives
$$
 \|f\|_1=\|8Xg-9g\|_1\ge9\|g\|_1-8\|g\|_1=\|g\|_1 .
$$
For $D_s=\sum_j g_j e_{u+s+j}$, (1) yields
$$
 8D_{s+1}-9D_s=c_i,\qquad
 8(D_{s+1}+c_i)=9(D_s+c_i)\qquad(0\le s<a).
$$
Thus $8^a\mid D_0+c_i$. Both $|D_0|$ and $|c_i|$ are at
most $7F$, and $14F<8^a$. Hence $D_s=-c_i$ for $0\le s\le a$.
This holds in every block, so $g$ padded with zeros is again a
short relation at $p$.

Each division lowers the degree. After all divisions, choose
the sign so that
$$
 A=8^h f(\lambda)\in\mathbb Z,\qquad 1\le A\le9^h F .           \tag{2}
$$
The upper bound follows by expanding $8^h f(\lambda)$.
We use $f,h,c_i,A$ for these final data. They may depend on $p$.

## 2. Integer observations with one common multiplier

Set $z_L=0$ and solve $9z_j=e_j+8z_{j+1}$ backwards for
$t\le j<L$. Induction gives $0\le z_j\le7$, with $z_j\le1$
in the binary case. Subtracting the two recurrences gives
$$
 M_{t+r}=\theta\lambda^r+z_{t+r}\quad(0\le r\le L-t),
 \qquad \theta=M_t-z_t\ge1.                                     \tag{3}
$$
Here $M_t\ge M_0$, and the stated lower bound on $M_0$ exceeds
the corresponding upper bound on $z_t$ by at least one. The
same $\theta$ works at both offsets.

For $u=t+im+p$ put
$$
 V_s=\sum_j f_j M_{u+j+s},\qquad Z_s=\sum_j f_j z_{u+j+s}.
$$
For either $W=V$ or $W=Z$, equation (1) gives
$8(W_{s+1}-c_i)=9(W_s-c_i)$ for $0\le s<a$. Thus
$$
 Y_{p,i}=\frac{V_0-c_i}{8^a}=\frac{V_a-c_i}{9^a}\in\mathbb Z
$$
by coprimality. Inserting (3) yields
$$
 Y_{p,i}-\theta\lambda^{im+p}\frac{f(\lambda)}{8^a}
 =\frac{Z_a-c_i}{9^a},\qquad
 |Z_a-c_i|\le7F .                                               \tag{4}
$$
Indeed, $Z_a-c_i=\sum_j f_j(z_{u+j+a}-e_{u+j})$ and both
entries of each difference lie in $[0,7]$. The main term in (4)
is positive and $7F/9^a<1$, so every $Y_{p,i}$ is nonnegative.
For $0\le i<d$, all states in $V_0$ occur before $t+dm$ and
$M_{t+r}\le M_t\lambda^r$. Using $|c_i|\le7F$ gives
$$
 Y_{p,i}\le (FM_t\beta^d+7F)/8^a\le2FM_t\beta^d .              \tag{5}
$$

## 3. Separating the two offsets

Make $2d$ columns indexed by $(p,j)$ with $0\le j<d$. At shift
$r$, $0\le r\le18d$, the entry is $Y_{p,j+r}$. The largest
block index is $d-1+18d=19d-1$. With $N=3dm$, the main term
in (4) for this entry is $\theta 2^{-N}\beta^r C_{p,j}$, where
$$
 C_{p,j}=2^{N-3(jm+p+h+a)}9^{jm+p}A .
$$
These are positive integers since $p+h+a<m$. Write $v_2$ for
the exponent of two in a nonzero integer. Relative to the center
$N-3(jm+p+a)$ the valuation of $C_{p,j}$ has displacement
$$
 -60k\le -3h+v_2(A)
 \le h\log\lambda+2k\le \frac{27}{5}k                           \tag{6}
$$
by (2). Within each block the positions $jm+p$ are separated
by $p_2-p_1\ge24k$. Across a block boundary the gap is
$m-(p_2-p_1)\ge26k$. Thus the centers differ by at least $72k$,
so the valuations differ by at least
$$
 (72-60-27/5)k=\frac{33}{5}k>6k .
$$
This allows different polynomials at the two offsets.

## 4. Counting sums at shift zero

Set $w=6k$. Choose independently an integer coefficient in
$[0,2^w)$ for each of the $2d$ columns. Suppose two choices have
the same sum at shift zero. Write $b_{p,j}$ for their differences
and form
$$
 H_r=\sum_{p,j} b_{p,j}Y_{p,j+r},\qquad
 D=\sum_{p,j} b_{p,j}C_{p,j}.
$$
Both are integers and $H_0=0$. By (4),
$$
 |H_r-\theta 2^{-N}\beta^r D|\le\delta,\qquad
 \delta=2d\,2^w\,7F/9^a .
$$
Since $d\le t$, the choice of $k$ gives $4d\le2^{k/2}$.
Also $\beta<2^{51k/5}$ and $9^a>2^{19k}$. It follows that
$$
 (1+\beta)\delta
 \le 4d\,\beta\,2^w\,7F/9^a
 < 7\cdot 2^{(1/2+51/5+6+2-19)k}
 =7\cdot 2^{-3k/10}<1
$$
for $k\ge16$. Hence $|H_{r+1}-\beta H_r|<1$ for $r<18d$.
Integrality propagates $H_r=0$ to the last shift. There
$$
 \theta 2^{-N}\beta^{18d}
 =\theta(\lambda^{18}/8)^{dm}\ge1 ,
$$
so $|D|\le\delta<1$ and $D=0$.

If any $b_{p,j}$ is nonzero, take the least valuation $v$ of a
$C_{p,j}$ with nonzero coefficient. Its term in $D$ has valuation
less than $v+w$ since $|b_{p,j}|<2^w$. By (6) every other term
is divisible by $2^{v+w}$. This contradicts $D=0$. Thus all
$2^{2dw}$ choices yield distinct initial sums.

Put $S=\sum_{p,j}Y_{p,j}$. Nonnegativity and injectivity give
$S\ge1$. All sums lie in $[0,(2^w-1)S]\cap\mathbb Z$, so by (5)
$$
 2^{12kd}\le (2^w-1)S+1\le2^w S
 \le4d\,2^{8k}M_t\beta^d .
$$
Taking logarithms gives
$$
 \log M_t\ge(12-51/5)kd-(8+1/2)k
 =\frac95kd-\frac{17}{2}k .
$$
Finally $kd\ge t/5$ and $M_t\le M_0\lambda^t$ give
$\log M_0\ge(9/25-17/100)t-17k/2$, proving (1) of the card.

## 5. Rank at a fixed start

Below the height bound in (1) of the card, no two offsets
supporting short relations can be $24k$ or more apart. If the
set of such offsets is nonempty, its largest and smallest
members differ by at most $24k-1$. Thus they all lie in an interval
of $24k$ consecutive integers. At least $34k+1-24k=10k+1$ offsets
remain even in this case.

Take any $R_p$ without a short relation. Put $B=\lfloor F/n\rfloor$.
The matrix is injective on $\{0,\ldots,B\}^n$, since the difference
of any two vectors in this box has norm at most $nB\le F$.

Let $\rho$ be its rational rank. The outputs on $\rho$ independent
rows determine the whole image. For each such row $v$ the range
of $v\cdot x$ on the box has diameter $B\sum_j |v_j|\le7nB$,
also when the entries have both signs. Therefore
$$
 (F/n)^n\le (B+1)^n\le(7nB+1)^\rho\le (8F)^\rho .
$$
Consequently
$$
 \rho\ge n\,\frac{2k-\log n}{2k+3}
 = n-\frac{n}{2k+3}\log(8n)>n-10\log(8n).
$$
For fixed $M_0$ the height condition holds eventually since
$k=O(\log(t+1))$. This proves (2) of the card.

## 6. Binary words and integer starts

Use $T(2b)=b$, $T(2b+1)=3b+2$. Consider a sequence of parity
blocks from $\{110,101\}$, with one denoting an odd departure.
For a block from $x$ to an odd $T^3x$, set $M=(x+7)/2$ and
$M'=(T^3x+7)/2$.
For $110$ the shortcut gives $T^3x=(9x+5)/8$, hence
$8M'=9M-1$. For $101$ it gives $T^3x=(9x+7)/8$, hence
$8M'=9M$. Reduction modulo eight gives the digits $1$ and $0$
respectively. Conversely, $M\ge2$ with digit $1$ or $0$ must
be at least eight. The corresponding $x=2M-7$ is $11$ or $9$
modulo sixteen, respectively. Applying the shortcut three times
gives the indicated parities and an odd endpoint in both cases.
Thus on an infinite path of these blocks the matrix dates count
blocks of three shortcut steps.

Every word of $\ell$ octal digits occurs at a positive integer
start. Indeed, two starts with the same word have final difference
$(9/8)^\ell$ times their initial difference, so $8^\ell$ divides
that initial difference. Any $8^\ell$ consecutive positive starts
therefore give all $8^\ell$ words.

Finally, form the matrices directly from independent fair bits.
At fixed $p$ the $s=1$ row in each block is uniform modulo two
on $n$ bits. Its entries are consecutive differences of $n+1$
bits, so either initial bit gives exactly one preimage for each
row. These rows use disjoint blocks and are independent. Each
fixed nonzero vector over $\mathbb F_2$ is killed by all these
rows with probability $2^{-19d}$. A union bound over vectors
and all $34k+1$ offsets gives probability at most
$(34k+1)2^{n-19d}$ that some matrix lacks full rank modulo
two. This uses no independence across offsets. The bounds are
summable in $t$ since $n=O(\log(t+1))$ and $d\ge t/(5k)$.
The probability of any failure after date $T$ thus tends to zero
with $T$, without requiring independence between dates. Full rank modulo two implies
full rational rank by a nonzero minor. This example concerns one
infinite bit sequence with no integer realization assumed.
