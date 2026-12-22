---
name: theory/g2_divergence/L14026_aligning_shortcut_parities/_proof
desc: |
  Keep separate advance counts on the two paths. At every
  edit the ratio of their multipliers changes. This gives
  finitely many forms per pair of consecutive edits.
tags: []
sources: []
created: 2026-12-16T23:50:00Z
updated: 2026-12-16T23:50:00Z
---

# theory/g2_divergence/L14026_aligning_shortcut_parities/_proof

[[theory/g2_divergence/L14026_aligning_shortcut_parities/_index|..]]

***

Use the notation and numbering in the
[[theory/g2_divergence/L14026_aligning_shortcut_parities/_index|statement of the parity alignment bounds]].
First prove (2), then use disjoint intervals to deduce (1).

## Counting exceptional scales

Assume the two inequalities in (2). For $k=0$ equality of
the parity words forces $2^n\mid X_0-Y_0$, impossible. Put
$m=k+1\ge2$. It suffices to take $n\ge(Cm)^2$ for a sufficiently
large effective absolute constant $C$, since the smaller lengths
cost $O(1+\log(r+1))$ scales.

Let $a_t,b_t$ count advances at cut $t$, and $A_t,B_t$ the odd
advances. Index both numerators by cut. Put $\theta=\log 3$,
$\beta=\theta-1<3/5$,
$$
 f_t=\theta A_t-a_t,\quad g_t=\theta B_t-b_t,\qquad
 W_t=2^{-f_t}X_t,\quad Z_t=2^{-g_t}Y_t.
$$
On the $m$ matching stretches $[s_i,e_i)$ indexed from zero,
allowing empty stretches between edits, write
$$
 u_i=2^{-f_t}(Y_t-X_t)=Q_i Z_t-W_t,\quad Q_i=2^{g_t-f_t},
                         \qquad s_i\le t\le e_i .
$$
A matched step multiplies the difference of numerators by the
common step multiplier. Thus $u_i$ is constant and is nonzero
by the cut condition. The ratio $Q_{i+1}/Q_i$ belongs to
$\{3,1/3\}$ at a substitution and to $\{2,1/2,3/2,2/3\}$ when
only one path advances. Adjacent $Q_i$ are always distinct.

At finite places use the coordinate forms. At infinity take
$u_0,u_1$ and, for $i\ge2$,
$$
 u_i-c_i u_{i-1}-d_i u_{i-2},\quad
 c_i+d_i=1,\quad c_i Q_{i-1}+d_i Q_{i-2}=Q_i.
$$
All coefficients belong to a fixed finite rational set because
only two neighboring ratios are needed. The system is triangular
with diagonal one. There are at most $2m$ distinct forms and
their determinant height is at most $C_1^m$ by the row norm
bound at infinity and fixed common denominator at finite places.

On the three indicated places use bounds $n h_{iv}$ on the logs of
the absolute values of these forms. Put
$$
 n h_{i2}=-a_{e_i},\quad n h_{i3}=\theta A_{s_i},\quad
 n h_{i\infty}=-f_{s_i}+F_i+\log(C_2 n q),
$$
$$
 F_0=H,\quad F_1=H+\beta A_{s_1},\quad
 F_i=\beta(A_{s_i}-A_{e_{i-2}})\quad (i\ge2).
$$
Use zero at every other place. At two use the end of a matching
stretch, at three the beginning. Both numerators are integral even
if $3\mid q$. At infinity each increment of $W$ is zero or
$q2^{-f_t}/3$ and similarly for $Z$. At $i\ge2$ evaluate the terms at
$s_i,s_{i-1},e_{i-2}$ and subtract $W$ and $Z$ at $e_{i-2}$ by the
two defining relations. During this span $f_{s_i}-f_t\le F_i$,
and the $Q$ ratios over at most two edits are bounded by 9 in either
direction. Thus $Q_j2^{-g_t}\le9\cdot2^{-f_t}$ for these indices
and dates. The initial two forms follow directly by the same
increment bounds starting at zero. This fixes an absolute $C_2$.

In summing over $i$ the matching advances on the first track are
charged exactly once in $a_{e_i}-a_{s_i}$. Their total is $n-k$.
In the $F$ terms each odd matching step occurs at most once and an
odd edit at most twice. Hence
$$
 n\sum_{iv}h_{iv}
 \le -n+k+2H+\beta(A_n+k)+m\log(C_2 n q)\le -n/4
$$
by (2) for large enough $C$. Round up $h$ at the three places to the
nearest multiple of $1/(64m)$, obtaining bounds $b_{iv}$ of
absolute value at most 3 and sum $B\le-1/8$. Write $\bar b_v$ for
their local means. Apply
[[../library/evertse_ferretti_2013_quantitative_subspace/theorem_2_3|Evertse and Ferretti, Theorem 2.3]]
with the
[[../library/evertse_ferretti_2013_quantitative_subspace/definitions|local height data]]
given by
$$
 c_{iv}=(b_{iv}-\bar b_v)/32,\qquad Q=2^{32n},\qquad
 R=2m,\qquad \delta=1/(256m).
$$
The local sums vanish, the sum of maxima is at most $18/32$,
the local determinants are one, and the twisted height is at
most $2^{nB/m}\le Q^{-\delta}$. The size condition follows
from $n\ge(Cm)^2$, since $Q$ exceeds both $C_1^{m/R}$ and
$m^{1/\delta}$.

To exclude the distinguished space, consider a proper algebraic
subspace of dimension $l$ containing this point. Take the left and
right pivots of its relation space in increasing order, $i_j,p_j$.
Then $i_j<p_j$ because
the $j$-dimensional relations supported through $p_j$ project
injectively onto earlier coordinates since $u_{p_j}\ne0$. Drop
left pivots at two and right pivots at three and infinity. These
give bases on the subspace, since multiplying a row by the
inverse lower triangular matrix at infinity preserves its last
nonzero index. The sum of the bounds dropped in
each pair before rounding, multiplied by $n$, is
$$
 a_{s_{p_j}}-a_{e_{i_j}}+F_{p_j}+\log(C_2 n q)>0
$$
even if the first track does not advance at the edit. The weight
of the subspace is at most $(1-l/m)B/32<0$ after centering.
The distinguished proper subspace has nonnegative weight by
comparison with zero, hence cannot contain the point.

Each adjacent ratio has at most six choices, giving at most
$2^{O(m)}$ form systems. Each list of $h$ has bounded
total variation and bounded initial value, by monotonicity of
the counts and $\sum F_i=O(n)$. Rounding preserves bounded
variation. The lists of $64m b_{iv}$ therefore have initial
absolute value plus total variation $O(m)$. Counting signed
weak compositions gives $2^{O(m)}$ choices. For each system
the theorem gives $2^{O(m)}$ intervals in $Q$ with endpoint
exponent $\delta^{-1}\ln(3R)$. One such interval contains
$Q=2^{32n}$ for at most $O(1+\log m)$ dyadic scales of $n$.
Summing over $m$ proves the claim. No bound on the last
exceptional scale is needed.

## Disjoint intervals and rotations

Take $r=\lfloor c_3\log\log L\rfloor$ with a sufficiently small
effective constant. Starting at $t_0=\lceil(r+1)H\rceil$ take
disjoint column intervals $[t,64t)$ for $t=64^i t_0$ and
$64t\le n$. The height at $t$ is at most $H+\beta t$ since
$q+X'$ is at most $(3/2)(q+X)$ at every column. Hence $63t$
satisfies both requirements of (2) at that start. The lengths
lie on distinct dyadic scales. There are $\gg\log L$ such
intervals, of which at most $2^{O(r)}=o(\log L)$ have at most
$r$ edits. This proves (1).

For (3), take an alignment realizing the distance. If the cycles
are different, all cuts have distinct states. In a comparison of
rotations, it suffices to treat $k<2d$. There are as many
insertions as deletions. Thus the advance counts differ by at most
$k/2<d$ at each cut, so they cannot undo the initial separation
modulo the least period. For substitutions alone the difference in
advance counts is zero, so all cuts work for any distinct rotations.

To control the heights, let $P$ be either least period, $K$ the
number of odd steps during it, and $M$ the least numerator. There
is an odd step since the cycle is positive. By
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328, the two-sided irrationality measure for log base two of three]]
and the sum of log increments,
$$
  \frac{1}{360K^{13.3}}<P-\theta K
  =\sum_{\rm odd}\log(1+q/(3X))
  \le\frac{Kq}{3M\ln2}.
$$
Hence $M/q\ll N^{14.3}$. During the alignment consider
$D=(q+Y)/(q+X)$. A matched odd column preserves $D$. A matched
even column moves it toward one since it takes each shifted
numerator $z$ to $(z+q)/2$. At an edit it can increase by a
factor at most three. At a cut with $Y$ minimal, $D\ll N^{14.3}$.
Continue cyclically to a cut with $X$ minimal. The total cost is
at most $k$, so $D\ll 3^k N^{14.3}$ there. Rotate the columns to
start at that cut. Each track completes one lap, so this preserves
the cut condition and gives
$$
            H\le \log q+O(1+k+\log N).
$$
When $k>\sqrt N$ the desired lower bound already holds for
large $L_*$. Otherwise $n\ge N$ implies
$n/H\gg\min(\sqrt N,L_*)\ge\sqrt{L_*}$ up to an absolute
factor. Apply (1) with the rotated start. Finally moving the
shorter end block by deletion and reinsertion costs $2d$.
