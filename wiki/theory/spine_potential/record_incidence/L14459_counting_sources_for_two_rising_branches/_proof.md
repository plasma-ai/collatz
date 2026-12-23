---
name: theory/spine_potential/record_incidence/L14459_counting_sources_for_two_rising_branches/_proof
desc: |
  Group pieces by position modulo four. Bound each fourth
  moment through projections, using a ternary recurrence
  and seven integer vectors to control the local costs.
tags: []
sources: []
created: 2026-12-23T04:47:41Z
updated: 2026-12-23T04:47:41Z
---

# theory/spine_potential/record_incidence/L14459_counting_sources_for_two_rising_branches/_proof

***

This proves [L14459](_index.md) using
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533(a)]]
and the [finite checks](evidence/_index.md).
Use binary logarithms. Put
$$
 \alpha=\log 3,\quad c=3961/5000,\quad q=\lfloor cn\rfloor,\quad
 h=\lceil(\alpha-1)n\rceil,\quad M=2^{q-h}.
$$
We work at large $n$. Under $x=9k-1$ the two branches give
shortcut words $1$ and $011$, respectively. Direct substitution
gives $9F(k)-1$ after either word. Hence $n$ branches supply at
least $q$ bits with zeros at distance at least three. It suffices
to count such words from any $2^h$ consecutive integers, since
$O_K(1)$ such intervals cover either starting range, including
the factor nine.

## 1. One piece

For a word $w$ of length $u$ with ones at
$i_1<\cdots<i_a$ indexed from zero put
$$
 C(w)=\sum_{j=1}^a 2^{i_j}3^{a-j}.
$$
The endpoint from $x$ is $(3^a x+C(w))/2^u$. Each prefix of
length $l$ has at least $2l/3-1$ ones. Consequently
$C(w)\le H3^a$ for an absolute $H\ge1$, by summing a geometric
series with ratio $2/3^{2/3}<1$.

On the set of such words with given $u,a$, let $D(x)$ count
ordered quadruples with $C_1+C_2-C_3-C_4=x$. Use counting
measure for norms. We need
$$
 \log\|D\|_\kappa^{1/4}\le u S(p)+o(u),\qquad
 p=\max(2/3,a/u).
 \tag{1}
$$
For $\kappa=1$ take $S(p)=(2p-1)H_2((1-p)/(2p-1))$ with
binary entropy $H_2$. Indeed the $b=u-a$ zero positions can
be chosen in $\binom{u-2b+2}{b}$ ways for $b\ge1$ by
subtracting two per earlier zero. The entropy bound and
uniform continuity give (1), including $a/u<2/3$ within
$1/u$ of the endpoint. For $b=0$ there is just one word.

For the next seven choices take
$S(p)=p(\log\Lambda)/4-\log y$, where $y=U/V$ and
$\Lambda=P/(10^8 V^8)$.

| Row | $\kappa$ | $y$ | $P$ |
| --- | --- | --- | --- |
| 0 | 6 | 1 | 288132372 |
| 1 | 6 | 4/5 | 36575350726939 |
| 2 | 11/2 | 4/5 | 36747177510065 |
| 3 | 11/2 | 3/4 | 4477120183304 |
| 4 | 5 | 3/4 | 4515099298188 |
| 5 | 5 | 2/3 | 253375925208 |
| 6 | 5 | 1/2 | 2503307554 |

Read gaps from right to left, beginning with $u-i_a$, then
$i_a-i_{a-1}$ and so on. They lie in $\{1,2\}$ without two
successive twos, since each two requires a zero. They recover
the word and sum to $u-i_1\le u$. Modulo $3^a$,
$$
 2^{-u}C(w)=X(g)=\sum_{j=1}^a3^{j-1}2^{-(g_1+\cdots+g_j)}.
$$
Give each unrestricted length $a$ gap string with this same
alphabet and adjacency rule weight $y^{\sum g_j}$. A string
from a word has weight at least $y^u$.

## 2. Four copies modulo powers of three

Write $\Gamma_a(r,s,x)$ for the product weight summed over
quadruples of strings satisfying
$$
 X_1+2^{r_2}X_2-2^{r_3}X_3-2^{r_4}X_4=x\pmod{3^a}
$$
with first gaps $g_j=1+s_j$ for strings $j=1,\ldots,4$.
Here $r=(r_2,r_3,r_4)$ is integral, $s$ is a four-bit mask
and $x$ a residue. Put $r'_j=r_j+g_1-g_j$ and
$$
 N(x)=2^{g_1}x-1-2^{r'_2}+2^{r'_3}+2^{r'_4}.
$$
Negative powers use modular inverses. Since
$2^{g_j}X_j=1+3X_j^{\rm tail}$, the weight is zero unless
$3\mid N(x)$. Otherwise for $a\ge2$ it equals
$$
 y^{\sum_j g_j}\sum_{t\perp s}
       \Gamma_{a-1}(r',t,N(x)/3),
$$
where $t\perp s$ means no common set bit.

For $a\ge3$, at $(r\bmod18,s,w\bmod27)$ let $W_a$ be the
maximum over lifts of the triple $r$ of the $\ell^\kappa$
norm in $x\equiv w\bmod27$. Such maxima exist by periodicity.
For $a\ge4$ we have $W_a\le T W_{a-1}$ with $T$ zero on rows
failing $3\mid N(w)$ and otherwise
$$
 (T L)(r,s,w)=y^{\sum_j g_j}
 \left(\sum_{\substack{z\bmod27\\ z\equiv N(w)/3\bmod9}}
    \left(\sum_{t\perp s}L(r'\bmod18,t,z)\right)^\kappa
 \right)^{1/\kappa}.
 \tag{2}
$$
Indeed $2^{18}\equiv1\bmod27$, so $N(w)/3$ modulo nine is
well defined. For fixed lifted exponents the map
$x\mapsto N(x)/3$ bijects the given cylinder onto all
residues modulo $3^{a-1}$ with this class modulo nine.
Split into the three classes modulo $27$ and use the triangle
inequality separately within each. This explains why no lift
of the exponents to a period modulo $81$ is required.

Retain a row if its first divisibility test passes and some
child in (2) passes its own first test. Then $W_a$ vanishes
off the retained rows for $a\ge4$. For each table row the
[vector check](evidence/_index.md) gives $L>0$ on the retained
rows, zero elsewhere, and $TL\le\Lambda L$. For discarded rows
this follows directly from the two tests. By monotonicity and
homogeneity, $W_a\ll\Lambda^a L$ from the finite initial
vector $W_4$. Grouping the integer differences in $D$ by
$2^{-u}x\bmod3^a$ can only increase the norm. The grouped
counts are bounded by $y^{-4u}\sum_s\Gamma_a(0,s,\cdot)$,
so the finitely many masks and residue classes give (1).

## 3. The cost at each density

Let
$$
 B=\frac4\alpha\left(1-\frac{\alpha-1}c\right),\qquad
 A=0.41189683\,\frac{\alpha-1}c.
$$
For each $2/3\le p\le1$ we can mix the rows of (1) with
mean $p(1-1/\kappa)<B$ and mean cost $S(p)<A$, with a fixed
positive margin in both bounds uniform over $p$.

Here are the finite details. Use an upper bound $\alpha_+$
and lower bound $\alpha_-$ from the [logarithm check](evidence/_index.md).
Replace $\alpha$ by $\alpha_+$ in $B$ to get $B'$, and
by $\alpha_-$ in $A$ to get $A'$. Append rows $7,8,9$ of
order one using, respectively, $p_0=0.836,0.880,0.955$ and
$s=(1-p_0)/(2p_0-1)$. An upper bound on their cost is
$$
 (1-p)\log(1/s)+(3p-2)\log(1/(1-s))
$$
by concavity of entropy. The consecutive endpoints are
$$
 2/3,\quad0.785,\quad6B'/5,\quad11B'/9,\quad
 0.816,\quad5B'/4,\quad0.848,\quad0.920,\quad1.
$$
On these eight intervals use respectively the row pairs
$(0,0),(1,1),(1,2),(3,4),(3,5),(5,7),(6,8),(6,9)$.
A repeated row is used alone. For distinct rows with
$r=1-1/\kappa$ on the left and $t=1-1/\kappa$ on the right,
use left fraction $(B'/p-t)/(r-t)$. The check verifies
feasibility at the endpoints and strict cost below $A'$
throughout by maximizing the quadratic obtained by multiplying
the cost difference by $p$. The bounds use finitely many
closed intervals and $B'<B$, giving the stated margins.

## 4. Pieces and projections

Take a large fixed multiple $P_0$ of four. Divide the first
$q$ bits into $P_0$ cells of length $u=\lfloor q/P_0\rfloor$
and a remainder. Leave the first and last four cells and
the remainder exterior. Group the remaining cells by index
modulo four. Fix the exterior letters and the one count
$a_j$ in every remaining cell. Ignore cross-boundary
restrictions for the upper count. Let $s_j$ be its start
and $e_j$ the cumulative one count through its end. The
residue of the initial integer divided by $2^q$, modulo one,
is a fixed exterior term plus the four group sums of
$$
 \phi_j(C_j)=-3^{-e_j}C_j/2^{q-s_j},
$$
where the inverse is modulo $2^{q-s_j}$. This follows by
expanding the whole affine word. Each word determines at most
one initial integer in the interval since $q>h$.

For each group retain a random subset of coordinates, as
specified below, with retention probabilities $1/\kappa_j$.
For every possible choice we require the omitted cells to have
$$
 \sum_{\rm omitted}\log(4H3^{a_j})\le q-h-\eta q
 \tag{3}
$$
for fixed $\eta>0$. Consider the vectors satisfying
$|x_j|\le2H3^{a_j}$ and $\|\sum_j\phi_j(x_j)\|<2/M$ in
this group, where the latter norm is distance to an integer.
Projection to the retained cells is injective on these vectors.
Indeed differences on omitted cells satisfy L13533(a) with
$X=2^q$, exponent bound $3$, widths $4H3^{a_j}$ and modulus
parameter $M/2$. For the local separation, successive starts
are at least $4u$ apart, also to the final boundary. Cumulative
counts differ by at least $8u/3-1$ including from the initial
boundary, since every such span contains a length $4u$
substring of the original admissible word. We only consider
count classes with at least one such word. Each width has
logarithm at most $\alpha u+O(1)$. Thus both local margins and
(3) save a fixed positive multiple of $q$ in the logarithms.
The dimension is bounded in terms of $P_0$, fixed before $n$
grows. If nothing is omitted injectivity is immediate.

Bin each group sum modulo one in $M$ equal half-open bins.
The four bin indices must sum modulo $M$ to one of at most
six residues, since the whole residue lies in an arc of
length $1/M$. For group $i$ let $N_i$ count its fillings by
bin. Fourier inversion and Hölder bound the count at any one
sum by $\prod_i(M^{-1}\sum_\xi|\widehat N_i(\xi)|^4)^{1/4}$
with unnormalized transforms. Each fourth moment counts
ordered quadruples of equal pair sums of bins. Their integer
differences of offsets give vectors in the preceding region,
because four bin errors with signs $+,+,-,-$ have sum of
absolute value less than $2/M$. Hence the moment is at most
$\sum_x\prod_j D_j(x_j)$ on that region.

For each retained subset $R$ use the function
$\prod_{j\in R}D_j(x_j)^{\kappa_j}$. The weighted geometric
mean of these functions with the subset probabilities is
$\prod_j D_j(x_j)$. Summing and applying Hölder, injectivity
bounds each function's sum by
$\prod_{j\in R}\sum_z D_j(z)^{\kappa_j}$. Thus the moment
is at most $\prod_j\|D_j\|_{\kappa_j}$. The total count for
this class is bounded by six times the product in (1)
over all nonexterior cells.

## 5. Realizing the mixtures

Partition $[2/3,1]$ into finitely many intervals so short that
the mixture for one representative works throughout each
interval with at least half the two margins of Section 3.
This uses continuity of each individual cost and width.
Within each group sort cells into these intervals by their
$p_j=\max(2/3,a_j/u)$. In a bin of $l$ cells with weight
$\lambda$ on a row of order $P/Q>1$, assign
$\lfloor l\lambda/P\rfloor$ batches of $P$ cells to that row.
Choose $Q$ cells uniformly in each batch to retain. All cells
left over have order one and are retained.

For each bin the omitted width divided by $\alpha u$ is at
most the sum over rows of $l\lambda(1-Q/P)$ times the upper
endpoint density, plus $O(l/u)$ from the constant in (3).
Thus each group spends at most
$\alpha(q/4)(B-\epsilon)+O(P_0)$ bits for a fixed
$\epsilon>0$. This gives (3) for large $n$. For the cost,
shrink the bins if necessary so that each individual cost
oscillates by less than a quarter of the original cost
margin. Replacing the mixture by batches changes only a
bounded number of assignments per bin by rounding. Therefore
the sum of the costs times $u$ is at most
$q(A-\epsilon')+O(u)$ for some fixed $\epsilon'>0$, where
the error constant depends only on the menu and bins.

Exterior choices cost at most $8u+P_0$ bits, and recording
one counts costs $O(P_0\log q)$ bits. Take $P_0$ large enough
to absorb the terms proportional to $u$, then $n$ sufficiently
large for the remaining errors, including (1). The resulting
logarithm is at most $qA\le0.41189683(\alpha-1)n$.
This proves both assertions.
