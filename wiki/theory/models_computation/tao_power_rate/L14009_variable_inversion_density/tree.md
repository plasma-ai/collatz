---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/tree
title: "Controlling the mass and length of inverse paths"
desc: |
  A power mean at depth 20 controls a reference process. Summation
  over actual starting integers transfers the segment bounds to the tree.
tags: []
sources: []
created: 2026-12-20T04:11:06Z
updated: 2026-12-20T04:11:06Z
---

# Controlling the mass and length of inverse paths

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

Use the [tree rooted at five](band.md#the-two-inequalities).
All logarithms are binary. Stop at the first $u\ge 2^H$ in the inverse
direction, hence $u<2^{H+2}$. For real $7200\le H\le10400$ there is
a distribution of unit mass on these crossings with a subset of mass
greater than $1/10$ satisfying **both**
$$
 m_u\le 2^{72} u^{-.94125},\qquad J(u)\le10H,                 \tag{1}
$$
where $J(u)$ is the number of secondary edges from five. For
$10400<H\le12000$ the same result holds with 75 in place of 72 and
$1/20$ in place of $1/10$.

The tree inequality uses a power mean of order
$-16$ across the three possible next trits. A block of $j$ secondary
edges exposes $j$ such trits. Under a uniform reference law the
sixteenth power of the mass ratio is a supermartingale. To compare
with the actual law, we charge $1/16$ of the excess of the log mass
over $-\log x$ at the start $x$ of the block. A separate time estimate
lets us control the sum of these charges. No randomness of the actual
unseen trits is assumed.

## Local inequalities at depth 20

Write $x=2+3i$, with $i$ read modulo $n=3^{19}$, and $r=n/3$.
The principal child $4x$ has index $P_i=4i+2\bmod n$.
For $i=3a$ the secondary child $(4x-2)/3$ has index $4a\bmod r$.
For $i=3a+2$ the secondary child $(2x-1)/3$ has index $2a+1\bmod r$.
For $i=3a+1$ it is absent. Write $D_i$ for the leading multiplier
$4/3$ or $2/3$ on a secondary edge. Both are upper bounds on the
actual child-to-parent ratio. For a vector $f$, let $M_i f$ be the
power mean of order $-16$ over the three lifts of that secondary
index modulo $n$, and let $R_i f$ be their maximum. Omit terms
involving these operators if the edge is absent.

The parameters are
$$
 \alpha=.94125,\quad e=1-\alpha,\quad b=1/160,\quad
 \lambda=1/16,\quad w=7/2,\quad \beta=3/8,\quad \kappa=1/32.
$$
The [integer check](evidence/util/treeplus.cpp) supplies positive vectors $c,v$
and probabilities $q_i$ of choosing the principal edge, with
$q_i=1$ if necessary, satisfying
$$
 q_i c_i\le4^{-\alpha}c_{P_i},\qquad
 (1-q_i)c_i\le D_i^{-\alpha}2^{-b}M_i c,                        \tag{2}
$$
$$
 q_i^{1+w\kappa}4^{(w-1)\kappa}v_{P_i}
 +(1-q_i)^{1+w\kappa}D_i^{(w-1)\kappa}2^{\beta\kappa}R_i v
 \le v_i.                                                       \tag{3}
$$
We have $\max c/\min c<2^{8.2}$ and $\max v/\min v\le35671/20017$.

## The path and its time

Use the depth-20 split of [the direct tree count](band.md)
to first cross $2^L$ at $x_0$, where $L=330$. Let $m_x$ be the
probability of visiting $x$ and write
$$
 h_x=\log x,\qquad d_x=h_x+\log m_x.
$$
The first crossing bound gives
$$
 d_{x_0}\le D_0=.0852(L+2)+8.2
$$
since $m_{x_0}\le64(5/x_0)^{.9148}$. By (3) of the direct count,
$.484$ times the expected number of secondary edges before this crossing
is at most
$3.5(L+2)-2.5(L-\log5)+25.423<369$. Discard paths with more than
48000 such edges, at cost at most $369/(.484\cdot48000)$.
Throughout, probabilities retain their original normalization.

Use (2)–(3) from $x_0$ to the final crossing. Every vertex has a
unique path from five. The first-crossing tree is finite since there
are finitely many smaller integers and five is nonperiodic.
Write $J_{xy}$ for the number of secondary edges in an inverse
segment from $x$ to $y$, and $c(x),v(x)$ for the corresponding
vector entries. From (3), the process
$$
 \left[(m_y/m_{x_0})^w (y/x_0)^{w-1} 2^{\beta J_{x_0y}}\right]^\kappa
           v(y)/v(x_0)
$$
is a nonnegative supermartingale starting at one. Indeed conditioning
on the next edge supplies exactly one extra power of its probability.
By the maximal inequality we can discard mass at most
$(35671/20017)2^{-\kappa T}$, $T=53$, and have on every remaining prefix
$$
 h_y\ge a+w d_y+\beta J_{x_0y},\qquad a=L-wD_0-T.               \tag{4}
$$

## A simultaneous bound on every segment

From any vertex $x$ after or at $x_0$, consider every segment starting
there with $j=J_{xy}\le\lfloor\log_3 x\rfloor-20$. Write
$$
 W_{xy}=(m_y/m_x)\,2^{bj}\frac{c(x)}{c(y)}
                \prod_{\text{edges}} D^\alpha ,
$$
using $D=4$ for principal edges and $D=D_i$ for secondary edges.
As a function of a hypothetical starting integer $x$ and a path of
choices, this expression only needs $x\bmod 3^{20+j}$. The probability
ratio means the product of the local split probabilities.

Fix a starting class modulo $3^{20}$ and temporarily give the next
$k$ trits independent uniform values. Up to $k$ secondary edges,
$W_{xy}^{16}$ is a supermartingale. A principal edge uses no fresh trit
and its multiplier is at most one by (2). On a secondary edge, the
choice probability uses only the known trits. The newly exposed trit
of the child is uniform conditional on the past and this choice,
since the accumulated affine multiplier has a power of two in the
numerator and exactly one power of three in the denominator per
secondary edge. The conditional mean of $c(y_{\rm next})^{-16}$ is
therefore $(M_i c)^{-16}$, and (2) gives the claim. Stop before any
secondary edge that would require a $(k+1)$st trit, allowing any
number of intervening principal edges. This reference experiment can
be run independently of all height cutoffs.

For $j\ge0$ let $M=3^{20+j}$. For fixed $x$, write $U_j(x)$ for
the expectation of $W^{16}$ just after the $j$th secondary edge in
the unrestricted process, with $U_0=1$. If the edge is never reached,
use zero. Nonnegativity and optional stopping, first at bounded times
and then by Fatou's lemma, give
$$
 \sum_{\substack{0\le x<M\\x\equiv2\bmod3}} U_j(x)\ \le\ M/3.
$$
The same bound holds with $U_j$ replaced by $B$ times the probability
that $W^{16}$ ever exceeds a **fixed** $B>0$ within the trit budget,
by the maximal inequality.

For the initial vertex $x_0$, retain
$$
 W_{x_0y}^{16}\le 2^{D_0+9}
$$
simultaneously up to the available budget. Indeed group $x_0$ according
to $s=\lfloor\log_3 x_0\rfloor$ and use the maximal inequality with
$M=3^s$. There are at most three such groups in $[2^L,2^{L+2})$.
Each has two representatives per residue at most, each of probability
at most $2^{D_0}/M$. This costs at most $3/2^9$ in total.

For other starts we need the potentially variable threshold
$$
 W_{xy}^{16}\le 2^{d_x+C},\qquad C=14,                         \tag{5}
$$
only for segments with
$$
                 M\le x<4M,\qquad M=3^{20+J_{xy}}.
$$
Fix the count $j=J_{xy}$. After the $j$th secondary step, principal steps
can only decrease $W$. For a fixed starting integer $x$ the probability
of visiting $x$ and violating (5) on such a segment is at most
$m_x U_j(x)2^{-d_x-C}=2^{-C}U_j(x)/x$. This uses Markov's inequality
at the fixed count for each individual $x$. Each integer occurs at
most once in the tree. Summing over starts in $[M,4M)$ costs at most
$$
 2^{-C}\frac{1+1/2+1/3}{M}\frac M3=\frac{11}{18}\,2^{-C}
$$
for this count.

Finally require $d_x\ge-16$ throughout the path from $x_0$ to the
crossing. Every integer violating this has visiting probability at most
$2^{-16}/x$. Grouping by $s=\lfloor\log_3 x\rfloor$, the sum of
$1/x$ over possible integers in $[3^s,3^{s+1})$ is at most
$(1+1/2)/3=1/2$ since $s\ge1$ and only digit two occurs.
In particular (4) now gives $h_y\ge a-16w>90$ on all these paths.

For the two cases let $U=10400$ or $12000$, and
$B_*=\lceil(U+2)/1.584\rceil$. Each path stays below $2^{U+2}$.
The total discarded mass is at most
$$
 \frac{369}{.484\cdot48000}
 +\frac{35671}{20017}\, 2^{-53/32}
 +\frac{3}{2^9}
 +B_*\left(\frac{11}{18\cdot2^{14}}+\frac{1}{2^{17}}\right).
$$
This leaves more than $.1165$ or $.0711$ respectively. The secondary
count including the initial segment is at most
$48000+(H+2-a+16w)/\beta<10H$ by (4).

## The backward partition

Along any retained path start from the terminal $u$. Choose as the
start $x$ of the last block the earliest vertex between $x_0$ and $u$
such that $x\ge3^{20+J_{xu}}$. Such a vertex strictly before $u$
exists since every height is above 90. If $x\ne x_0$, its predecessor
was too small. With $M=3^{20+J_{xu}}$, this predecessor was below $M$
for a principal edge leading to $x$, or below $3M$ for a secondary edge.
In both cases $x<4M$. This proves precisely the condition needed in (5).
Repeat with $x$ as the endpoint until the start is $x_0$.

Write the resulting sequence in forward order along the inverse path
as $x_0,\ldots,x_n=u$, and abbreviate $h_i=h_{x_i}$,
$d_i=d_{x_i}$, $J_i=J_{x_i x_{i+1}}$. For $1\le i<n$ we have
$J_i>h_i/A-22$ with $A=1.585$ by $x_i<4\cdot3^{20+J_i}$.
Using $y/x\le\prod D$, (5) gives
$$
 d_{i+1}\le d_i+e(h_{i+1}-h_i)-bJ_i
    +\log\frac{c(x_{i+1})}{c(x_i)}+\lambda(d_i+C)
$$
with final term $\lambda(D_0+9)$ for $i=0$. Summing from zero
telescopes the weight ratios. Define
$$
 K=D_0-eL+8.2+\lambda(D_0+9),\qquad
 F_1=K,\qquad z_1=0,
$$
and, for $1\le i<n$,
$$
 F_{i+1}=F_i+\lambda(d_i+C)-b(h_i/A-22),\qquad
 z_{i+1}=z_i+\beta(h_i/A-22).
$$
Since $b,\beta>0$ we may ignore the initial $J_0$ for both bounds.
The summed inequality and (4) give for $1\le i\le n$
$$
                 -16\le d_i\le F_i+e h_i,\qquad
                 h_i\ge a+z_i+w d_i.                           \tag{6}
$$

## Eliminating the intermediate heights

First $z_{i+1}\ge z_i+\beta((a+z_i-16w)/A-22)$. Iterating this
bound while $a+z_i-16w\le U+2$ leaves at most 25 or 26 blocks.

Put $E=1-we$. For any $0\le\delta<1/w$,
$$
 (1-w\delta)(d_n-e h_n)
 \le F_n-\delta z_n + \delta(E(U+2)-a).
$$
Bound $F_n-\delta z_n$ by eliminating one index at a time. Suppose
the expression to bound is $m F_{i+1}-p z_{i+1}+t$ with
$m,p\ge0$. Write
$$
 X=(mb+p\beta)/A,\qquad Y=m\lambda-wX .
$$
Substitution gives $m F_i-pz_i+t+m\lambda C+22AX$ plus
$m\lambda d_i-Xh_i$. By (6) the latter term is at most
$$
 \begin{cases}
  -16Y-X(a+z_i) &\text{if }Y\le0,\\[2mm]
  Y F_i/E +(Ye/E-X)(a+z_i)&\text{if }Y>0 .
 \end{cases}
$$
For the second case use the nonnegative combination of the bounds
$d_i-e h_i\le F_i$ and $wd_i-h_i\le-a-z_i$ with coefficients
$Y/E$ and $X-Ye/E$. Nonnegativity follows from $X\ge m\lambda e$.
Continue down to $F_1=K,z_1=0$.

[The rational replay](evidence/util/treeplus.py) tries ten rational choices of
$\delta$ separately for each possible $n$. The largest resulting
bound on $d_n-e h_n$ is below $71.737$ in the first range and
$74.073$ in the second. This proves (1).

## Finite checks

Peak array storage is about 10.1 GiB. The C++ calculation uses ten
threads. It retains no large input or output vectors on disk.

Put $B=2^{24},F=2^{16},S=2^{17}$. The Python check proves by
integer powers that $P,L',T'=(4550204,12742066,24467204)$ divided
by $B$ are lower bounds on $4^{-\alpha},(3/4)^\alpha2^{-b}$ and
$(3/2)^\alpha2^{-b}$ respectively. Let $b_i$ equal $L',0,T'$ at
indices $0,1,2\bmod 3$. Start $c$ constant $B$. For 94 passes update
simultaneously by
$$
 c'_i=\min\left(64c_1,
    \left\lfloor(Pc_{P_i}+b_i\,m_i)/B\right\rfloor\right)
$$
with $m_i$ the following lower bound on $M_i c$.

For three entries $x\le y,z$ one has
$$
 M_i c=x\left(\frac{3}{1+(x/y)^{16}+(x/z)^{16}}\right)^{1/16}.
$$
Round both ratios up on the $1/S$ grid, then square four times
with upward rounding at each squaring. Let $q/S$ be the sum of
these two upper bounds. Choose the largest multiplier $m/S$ whose
sixteenth power, again by four upper squarings, is at most
$3S/(S+q)$. Set $m_i=\lfloor xm/S\rfloor$. The tables are
computed once. The multipliers never exceed $9/8$, keeping the
integer products in the squarings below $2^{40}$.

On the next pass set $q_i=a_i/F$ with
$a_i=\min(F,\lfloor P c_{P_i}/(256c_i)\rfloor)$. The checker
requires $a_i>0$ and $256(F-a_i)c_i\le b_i\,m_i$ on every row,
which implies (2). The extrema of $c$ are 1282709 and 351636992.

For (3) the Python check forms upper bounds on
$q^{71/64}4^{5/64}$ and $(1-q)^{71/64}D^{5/64}2^{3/256}$ at
denominator $B$ for every $q=i/F$ with $1\le i\le F$ and each
$D=4/3,2/3$. Floating point proposes the integers. Exact powers
certify both bounds. The C++ calculation starts $v$ constant 30000
and uses 148 simultaneous updates by the right side of (3) with
these upper bounds, rounding up after each row. The final pass
checks that the next update would be bounded above by $v$ at
every index. The extrema are 20017 and 35671.

All vector entries are checked before narrowing. Products for (2)
use unsigned 64-bit arithmetic, with a sum below $2^{58}$ since each
coefficient is below $2^{25}$ and entries are below $2^{32}$. The
rounded sum in (3) has numerator below $2^{43}$. The initial
principal index of each thread is computed in 64 bits and successive
indices advance by four before reduction.
