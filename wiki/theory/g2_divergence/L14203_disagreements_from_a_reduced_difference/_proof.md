---
name: theory/g2_divergence/L14203_disagreements_from_a_reduced_difference/_proof
desc: |
  Delete zero cuts from an integer recurrence. Use the
  quantitative Subspace Theorem on its nonzero partial
  sums. Splitting marked errors removes the coefficient
  cost of later terms for integer starts.
tags: []
sources: []
created: 2026-12-22T23:05:28Z
updated: 2026-12-22T23:09:49Z
---

***

For [[theory/g2_divergence/L14203_disagreements_from_a_reduced_difference/_index|the disagreement bounds]]
write $\log=\log_2$ and $\theta=\log 3$. The only imported
estimate is the interval assertion of Evertse and Ferretti,
Theorem 2.3. We first derive the common recurrence. Its zero
cuts have an elementary description independent of that input.

## Clearing the difference

Write $x_i=T^i x$, $y_i=T^i y$, with bits $u_i,v_i$. Allow
an initial lead $d$ on the second odd count as in (3), taking
$d=0$ for (1) and (2). Thus $a_0=0$, $b_0=d$ and
$$
 a_{i+1}=a_i+u_i,\qquad b_{i+1}=b_i+v_i,\qquad
 D_i=\max(a_i,b_i).
$$
Use $q$ from (1), or $q=1$ with the integer hypotheses of (3).
Put $z_i=q(3^{D_i-a_i}x_i-3^{D_i-b_i}y_i)$. Substituting
$2x_{i+1}=3^{u_i}x_i+u_i$ and the corresponding formula for $y$
gives
$$
 \begin{aligned}
 2z_{i+1}&=3^{D_{i+1}-D_i}z_i+c_i,\\
 c_i&=q\big(3^{D_{i+1}-a_{i+1}}u_i
          -3^{D_{i+1}-b_{i+1}}v_i\big).
 \end{aligned}                                                   \tag{5}
$$
The exponent on $z_i$ is zero or one. At two odd departures
the new counts differ exactly when the old counts do. Thus
$c_i\ne0$ exactly at the marks. Since only unequal bits change
the count difference, $|c_i|\le q3^{d+m}$.

In the rational case $z_0=p$ and (5) gives
$2^i z_i=3^{D_i}p+qI_i$ for an integer $I_i$. The denominators
of the iterates are odd because each shortcut cancels the factor
two. Thus $z_i$ is integral at every cut, even if neither
starting denominator divides $q$.

Keep $z_0$ and every subsequent nonzero $z_i$. For consecutive
retained indices $j<k$ with $k>j+1$, entry into zero gives
$3^{D_{j+1}-D_j}z_j+c_j=0$ and exit gives $2z_k=c_{k-1}$.
Adding these two equations gives a single step
$$
 2z_k=3^{D_{j+1}-D_j}z_j+c_j+c_{k-1}.                            \tag{6}
$$
Keep (5) for adjacent indices and discard a terminal run of
zeros. The resulting $n_*$ steps use disjoint sets of errors
from (5). At most $m$ new errors are nonzero, each of size at
most $2q3^m$ when $d=0$.

## The exact exceptions

Take $d=0$ and $x_n\ne y_n$. If $z_i=0$, equal counts would
give a meeting and hence equal final states. List the odd dates
strictly before $i$ on each path as $P_1,\ldots,P_A$ and
$Q_1,\ldots,Q_B$. We have $A\ne B$. Iterating the shortcut gives
$$
 2^i 3^{-A}x_i=x+\sum_{j=1}^A2^{P_j}3^{-j}
$$
and likewise for $y$. The left sides agree. On clearing
$3^e$ with $e=\max(A,B)$, exactly one term on the two lists
is prime to three, the last one on the longer list. Thus the
reduced denominator is $3^e$ and the numerator is exactly (2).

For the date bound order the distinct dates in the union as
$t_1<\cdots<t_s$. Group the signed terms of (2) by date.
Every nonempty suffix of the groups has nonzero sum. Either it
contains the unique term prime to three or only one list still
contributes. The suffix starting at $t_j$ is divisible by
$2^{t_j}$. All coefficients in both lists together have absolute
sum at most $2\sum_{k=1}^e3^{e-k}<3^e$. Hence
$$
 2^{t_1}\le |p|,\qquad
 2^{t_j}\le |p|+3^e 2^{t_{j-1}}\quad(j>1).
$$
It follows by induction that
$2^{t_s}\le |p|(1+3^e)^{s-1}$ and $s\le A+B\le 2e-1$.

Conversely take lists satisfying (2), any $n>t_s$ and an
integer $M$ large enough for positivity. Set
$$
 x=2^n M-\sum_{j=1}^A2^{P_j}3^{-j},\qquad
 y=2^n M-\sum_{j=1}^B2^{Q_j}3^{-j}.
$$
These are the inverse images of $3^A M,3^B M$ through the
prescribed words with all unlisted bits zero. Indeed the
inverse steps $w\mapsto 2w$ and $w\mapsto(2w-1)/3$ give
the required even and odd residues, respectively, and their
composition gives the displayed formulas. The endpoints
differ, $z_n=0$, and all marks lie on the two lists, so
$m\le2e-1$. This proves the test for a possible zero using
only the difference. For example, take $M=1$,
$P_j=j-1$ for $1\le j\le e$ and the other list empty.
Then $x=2^n-1+(2/3)^e$ and $y=2^n$ work for every $n\ge e$.

## A bound on the number of scales

Here is the estimate used twice below. For integers $\ell,N\ge1$
let $V_{-1}=0$ and let $V_0,\ldots,V_{\ell-1}$ be nonzero
integers satisfying
$$
 V_j-V_{j-1}=2^{s_j}3^{e_j}f_j,\qquad
 2^N\mid V_{\ell-1},\qquad
 \sum_{j=0}^{\ell-1} F_j\le N/2,\qquad F_j=\log|f_j|.             \tag{7}
$$
Here $f_j$ are nonzero integers,
$0=s_0\le s_1\le\cdots\le s_\ell=N$ are integers and
$0\le e_j\le2N$ are integers interleaving at most three
nonincreasing lists. For each $r\ge1$ and all such data with
$\ell\le r$, the possible $N$ occupy at most $2^{O(r)}$
dyadic intervals $[2^k,2^{k+1})$ in total. All constants are
absolute. The case $\ell=1$ is impossible because $2^N\mid f_0$.

### Interval theorem used in (7)

We give the rational specialization of
[[../library/evertse_ferretti_2013_quantitative_subspace/theorem_2_3|Evertse and Ferretti, Theorem 2.3]]
with its
[[../library/evertse_ferretti_2013_quantitative_subspace/definitions|height and weight conventions]].
In dimension $\ell\ge2$, choose at each place $v$ of $\mathbb Q$
a basis of linear forms $L_{jv}$ with rational coefficients,
using at most $R$ distinct forms in total. Use the ordinary real
absolute value and $|p|_p=1/p$ for primes. Let the real weights
$c_{jv}$ vanish away from finitely many places, sum to zero at
each place and satisfy $\sum_v\max_j c_{jv}\le1$. Let
$\Delta_{\mathcal L}$ be the product of the local absolute
values of the determinants of the chosen bases. Let
$H_{\mathcal L}$ be the product of the local maxima of the
absolute determinants of any $\ell$ forms in the union.

For a subspace $U$ over $\overline{\mathbb Q}$ take the
minimum local sum of weights of forms restricting to a basis
of $U^*$, with zero for $U=0$. Add over places to get $w(U)$.
Let $T_*$ maximize $w(U)/(\ell-\dim U)$ among proper subspaces,
taking minimal dimension in a tie. For $0<\delta\le1$, the
$Q\ge1$ for which some rational $V\notin T_*$ satisfies
$$
 H_{\mathcal L,c,Q}(V)
 =\prod_v\max_j\big(|L_{jv}(V)|_v Q^{-c_{jv}}\big)
 \le\Delta_{\mathcal L}^{1/\ell}Q^{-\delta}
$$
lie in the union of $[1,C_0)$ and at most $m_0$ intervals
$[Q_i,Q_i^{\omega_0})$ with $Q_i\ge C_0$, where
$$
 \begin{aligned}
 C_0&=\max(H_{\mathcal L}^{1/R},\ell^{1/\delta}),\\
 m_0&=\left\lfloor10^5\,2^{2\ell}\ell^{10}\delta^{-2}
                          \ln(3\delta^{-1}R)\right\rfloor,\\
 \omega_0&=\delta^{-1}\ln(3R).
 \end{aligned}                                                   \tag{8}
$$
The union depends on the system, including its weights and
parameters, and covers all its qualifying points.

### Forms and the distinguished space

Use coordinates at two and every place other than three and
infinity. At three and infinity take $X_j-X_{j-1}$ with
$X_{-1}=0$. Put $R=2\ell$. Every local determinant is one.
All minors of size $\ell$ are integral and the coordinate
minor equals one. The row norms are at most $\sqrt 2$, so
$H_{\mathcal L}\le 2^{\ell/2}$.

For the vector $V$ in (7), bounds for $\log|L_{jv}(V)|_v$
at $2,3,\infty$ respectively are
$$
 -s_{j+1},\qquad -\theta e_j,\qquad
 s_j+\theta e_j+F_j .                                             \tag{9}
$$
At two, subtract all later terms from the terminal sum. At
other finite places outside (9) use zero by integrality.
The bounds sum to $-N+\sum F_j\le-N/2$. Divide by $N$ and
round each bound upwards to the next multiple of $1/(16\ell)$,
leaving grid points fixed. Denote the results by $w_{jv}$
and their total by $B$. Then $B\le-1/2+3/16=-5/16$.
Using local means $\bar w_v$, set
$$
 c_{jv}=(w_{jv}-\bar w_v)/64,\qquad Q=2^{64N},\qquad
 \delta=1/(256\ell).
$$
The local sums vanish. Since $e_j\le2N$, $\theta<2$ and
$F_j\le N/2$, all rounded magnitudes are below six. Hence
$\sum_v\max_j c_{jv}\le36/64$. The twisted height is at
most $2^{N\sum_v\bar w_v}=2^{NB/\ell}\le Q^{-\delta}$.

Every proper $u$-dimensional subspace $U$ containing $V$
has negative weight. To see this, list the left pivots
$i_1<\cdots<i_{\ell-u}$ and right pivots
$t_1<\cdots<t_{\ell-u}$ of the space of linear relations
vanishing on $U$. These are the possible first and last
nonzero indices, respectively, in a nonzero relation. The
relations supported through $t_j$ have dimension $j$.
Projection onto the indices strictly before $t_j$ is injective
there, since a relation supported only at $t_j$ would force
$V_{t_j}=0$. Thus at least $j$ left pivots precede $t_j$,
so $i_j<t_j$.

Delete the left pivots from the coordinate basis at two.
Delete the right pivots from the difference bases at three
and infinity. In each case the remaining $u$ restrictions
are independent. Indeed a relation among them would avoid
all the corresponding pivots, and writing a coordinate
relation in the difference basis preserves its last nonzero
index by lower triangularity. The dropped triple for each
pair sums in (9) to
$$
 s_{t_j}-s_{i_j+1}+F_{t_j}\ge0.
$$
Equality is allowed, in particular when two terms use the
same power of two. Rounding up preserves nonnegativity. The
retained weights after centering therefore give
$w(U)\le(1-u/\ell)B/64<0$. Comparison with the zero space
gives $w(T_*)\ge0$, so $V\notin T_*$.

### Counting the systems

Assign each term to one of the three lists in at most
$3^\ell$ ways. Within each list the normalized bounds
in (9) have bounded initial magnitude and bounded total
variation. Indeed $s_j/N,s_{j+1}/N,e_j/N$ are monotone
there and the nonnegative $F_j/N$ sum to at most $1/2$.
Rounding adds at most $1/(16\ell)$ per adjacent change.
In grid units the initial magnitude plus the sum of absolute
increments is $O(\ell)$. There are $2^{O(\ell)}$ signed
integer lists of this type, by weak compositions of a total
$O(\ell)$ into at most $\ell$ parts and at most $\ell$
signs. This gives $2^{O(\ell)}$ systems including the
interleavings. No bound on the variation *between* different
lists is used.

For each system (8) gives $C_0=\ell^{256\ell}$,
$m_0=2^{O(\ell)}$ and $\omega_0=256\ell\ln(6\ell)$.
The initial range has $N<4\ell\log\ell$. Each other
interval puts $N$ between $(\log Q_i)/64$ and
$\omega_0(\log Q_i)/64$, with upper endpoint excluded.
Each range thus costs $O(1+\log\ell)$ dyadic intervals of
$N$. Summing through $\ell=r$ proves the bound in (7).
We never need the location of the last interval.

## Sparse errors force disagreements

Let $Z_0,\ldots,Z_l$ be nonzero integers with $l\ge1$ and
$$
 2Z_{i+1}=3^{h_i}Z_i+C_i,\qquad h_i\in\{0,1\},\quad C_i\in\mathbb Z.
$$
Put $H=\log(2+|Z_0|+\max_i|C_i|)$ and $U=l/H$.
We claim that for sufficiently large $U$,
$$
 \#\{i<l\mid C_i\ne0\}\gg\log U\log\log U.                         \tag{10}
$$
By summing the geometric series, $|Z_s|\le2^H(3/2)^s$.
Let $A_i=\sum_{j<i}h_j$. On an interval $[s,t)$ of length
$N=t-s$ start with $3^{A_t-A_s}Z_s$ and add, in increasing
order of $i$, the nonzero terms
$$
 2^{i-s}3^{A_t-A_{i+1}}C_i,\qquad s\le i<t .
$$
After processing dates before $j$ the sum is
$2^{j-s}3^{A_t-A_j}Z_j$. Hence it never vanishes, and the
last sum is divisible by $2^N$. The powers of three have
nonincreasing exponents at most $N$.

Take $r=\lfloor c\log\log U\rfloor$ for a sufficiently small
absolute $c>0$. Use the disjoint intervals $[s,8s)$ with
$s=8^j\lceil 2(r+1)H\rceil$ for $j\ge0$ and $8s\le l$.
On any such interval with at most $r$ nonzero errors there
are at most $r+1$ terms and the coefficient cost in (7) is
at most
$$
 (r+1)H+(\theta-1)s\le s/2+(\theta-1)s<7s/2=N/2 .
$$
The lengths $7s$ occupy distinct dyadic scales. The number
of intervals is $(\log U-\log(r+1))/3+O(1)$. By (7) at
most $2^{O(r+1)}=o(\log U)$ of them can have so few errors
when $c$ is small enough.
Summing the remaining error counts gives (10).

Apply (10) to the retained sequence in (6), using $l=n_*$.
Here $H\ll h+m$. If $m\ge(\log L)^2$ then (1) holds
directly. Otherwise $h\ge1$ gives
$\log U\ge\log L-O(1+\log\log L)$, and (10) proves (1).

## Integer starts with a count lead

Under the hypotheses of (3) the $z_i$ in (5) never vanish.
At equal counts a zero would give identical states and counts
thereafter. At unequal counts the higher-count state is prime
to three. Either it has made an odd departure, after which
it stays prime to three, or it has the positive initial lead
and starts prime to three. Only its coefficient in $z_i$ is
a unit at three. In particular $z_0=3^d x-y\ne0$.
Now $|c_i|\le3^{d+m}$, so $H\ll H_0+m$ in (10). The same
comparison as for (1), with $L_0=n/H_0$, proves the first
bound in (3).

For a sharper bound write $D$ for the cost in (3). Each
interval multiplier in (5) satisfies
$$
 2^{s-t}3^{D_t-D_s}
 \le 2^{s-t}3^{a_t-a_s+\lambda}
 \le 2^G3^\lambda\qquad (0\le s\le t\le n).
$$
Since $|c_i|\le3^\lambda$, expansion gives
$$
 |z_t|\le2^G3^\lambda(|z_0|+m3^\lambda),\qquad
 \log|z_t|\le G+H_0+2\theta\lambda+\log(m+1)\le4D.                \tag{11}
$$

On any interval $[s,t)$ with $N=t-s\ge8D$, start again
with $3^{D_t-D_s}z_s$. At each marked $i$ add the following
terms for the bits present,
$$
 \begin{aligned}
 &\phantom{-}2^{i-s}3^{D_t-a_{i+1}} &&\text{if }u_i=1,\\
 &-2^{i-s}3^{D_t-b_{i+1}} &&\text{if }v_i=1 .
 \end{aligned}
$$
At an unmarked date add nothing. If both terms occur, add
the one with the current sum's sign first. The intermediate
sum is then nonzero, and the sum after both is nonzero by
(5), just as in (10). Each path gives one nonincreasing list
of ternary exponents between zero and $N+\lambda\le2N$.
Use a third list for the initial term. Only $z_s$ costs
coefficient height, at most $N/2$ by (11). Thus (7) applies
with at most one plus twice the number of marks as dimension.
For rational starts the separate terms would carry a factor
$q$, so (11) alone would not pay this cost.

As $L_0\to\infty$, both $m$ and $D$ tend to infinity.
If $mD/n$ stayed bounded along a subsequence, then $n/D$
would tend to infinity there. Taking successive full intervals
of length $N=\lceil8D\rceil$ would give some interval with
boundedly many marks by averaging over $\lfloor n/N\rfloor$
intervals. For bounded dimension (7) permits only finitely
many dyadic scales, contradicting $N\to\infty$. This proves
the limit in (3). Also $\lambda\le d+m$, so when
$G+H_0=O(\sqrt n)$ a subsequence with $m=O(\sqrt n)$
would have $D=O(\sqrt n)$ and contradict that limit.

## The exceptional indices in (4)

Fix $C>0$ and let $2^b\le n<2^{b+1}$, $b\ge2$.
Put $W=\sqrt{n\log\log n}$. Assume $G+H_0\le CW$ and
$m\le W$, since larger $m$ already suffice. Then
$\lambda\le H_0+m$ and $\log(m+1)\le m$ give
$D\le 2(C+1)W$. Since $W\le 2\sqrt{2^b\log b}$, the
single length
$$
 N_b=\left\lceil32(C+1)\sqrt{2^b\log b}\right\rceil
$$
works for every such comparison in this range. It is at
least $8D$ and is $o(n)$.

Call $b$ exceptional if some such comparison has a length
$N_b$ interval with at most $c'\log b$ marks. Up to index
$B$ these lengths satisfy (7) with dimension at most
$1+2c'\log B$. Each dyadic scale occurs for boundedly many
indices because the unrounded lengths increase by at least
a factor $\sqrt 2$ each time. Thus the number of exceptional
indices is $O(2^{O(1+c'\log B)})=o(B)$ for sufficiently
small absolute $c'>0$. Include also the finitely many $b$
with $2^b<2N_b$ in $E_C$. Outside $E_C$ each full interval
has more than $c'\log b$ marks. Summing over
$\lfloor n/N_b\rfloor$ disjoint intervals gives
$m\gg_C (n/N_b)\log b\gg_C W$. The density here is taken
among the indices $b$.

## Two boundary examples

For the unit condition take lead $d=2$, even $n\ge2$,
$x=(2^n-1)/3$ and $y=9x+3$. The first images are
$2^{n-1}$ and $3\cdot2^{n-1}$. Hence $z_1=0$ and every
remaining departure through date $n-1$ is even on both
paths. Their final states differ and $H_0$ is bounded,
but $3\mid y$ and there is just one mark.

For the type of disagreement take no lead, $x=2^n+1$
and $y=x+3$ for $n\ge1$. The first images differ by $2^n$.
At equal bits a difference is multiplied by $1/2$ or $3/2$.
Thus the next $n-1$ bits agree and the final states still
differ. Counting unequal bits alone would give just one
disagreement at fixed difference height.
