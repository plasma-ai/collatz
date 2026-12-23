---
name: theory/g2_divergence/L14393_dense_visits_with_capped_corrections/_proof
desc: |
  Pack eighteen visits in one height range. Seven residues
  control differences by the Subspace Theorem. Matching six
  of the visits reduces the count to a four-point moment.
tags: []
sources: []
created: 2026-12-23T02:42:04Z
updated: 2026-12-23T02:43:34Z
---

# theory/g2_divergence/L14393_dense_visits_with_capped_corrections/_proof

***

Use the notation of
[[theory/g2_divergence/L14393_dense_visits_with_capped_corrections/_index|L14393]].
The proof of (1) uses the fixed-dimensional Subspace Theorem,
the translation from L13886 and the four-point estimate of L14098.
We first select the windows where a single matching suffices.
The argument for (2) uses the full image bound separately.

## 1. Eighteen visits in one range

Fix $\xi,\epsilon>0$. Take
$$
 0<\zeta<\eta<1/1000,\qquad b=(1+50\eta)/7,\qquad
 \ell=\lfloor bm\rfloor,\qquad n=\lceil Am\rceil .
$$
We choose $\eta$ first, then $A\ge1$, then $\zeta$, all before
taking $m$ large. Partition the list into blocks of $n$ dates.
The last incomplete block and all blocks containing a state
below $2^{m/2}$ cost $O_A(m2^{m/2})$ dates by distinctness.
Discard blocks whose internal capped cost exceeds $\zeta m$.
Together they contain at most $(A+1)E_m/\zeta$ dates. In each
remaining block every internal term is below the cap, so even
the uncapped total there is at most $\zeta m$.

Consider a remaining block with more than $\xi n$ visits to
$[1,V]$. Divide $[1/2,1]$ into $s=\lceil1/(2\eta)\rceil$
disjoint consecutive bins of width at most $\eta$, including
the right endpoint in the last. Classify the visits by
$(\log x_i)/m$. Process bins from below, initially with the
whole block as the only interval. Each current interval is
free of all lower bins. Within it, choose the first visit in
the current bin with at least $\ell$ further dates in the
interval. Resume the search $\ell$ dates later and repeat.

If the search gives fewer than eighteen starts, remove the
$\ell$ dates beginning at each choice and the final $\ell$
dates of the interval, or the entire interval if shorter.
Every visit to this bin has been removed by the greedy choice.
There are at most $18\ell$ removed dates and at most nineteen
child intervals for the next bin. Visits above $V$ never
obstruct this procedure. Failure in every interval at every
stage would account for at most
$$
                      18\ell\sum_{j=0}^{s-1}19^j
$$
visits to $[1,V]$. Take $A$ large enough that this is below
$\xi n$. We obtain eighteen starts in one bin, spaced by at
least $\ell$ dates, and no state below the bin floor from the
first start through $\ell$ steps after the last, inclusive.

## 2. Grouping blocks and translating residues

Keep one selection per such block. Reset time at its first
chosen date and write $r_1=0<\cdots<r_{18}$ for the selected
dates, $y_t$ for the states and $c_t$ for the corrections in
this numbering. We work through date $r_{18}+\ell$. Put
$e_t=y_t\bmod2$ and $J_t=\sum_{j<t}e_j$. Call the $\ell$
departures starting at $r_i$ slot $i$.

Group the blocks by bin, dates $r_i$, counts $J_{r_i}$ and
$J_{r_i+\ell}$, all corrections on the retained part and
**the count $J_{t+1}$ at each nonzero correction**. With $j$
nonzero corrections we have $j\le\zeta m$. Their positions
and the weakly increasing list of extra counts have at most
$\binom nj\binom{n+j}j$ choices. Following the schedule count
at the end of
[[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_proof|L13886]],
encode each nonzero correction by its sign, its binary length
in unary with terminator, and the digits after the leading one.
This uses at most $6\log(1+|c_t|)$ bits per correction. Indeed
for binary length $l$ it uses $2l+1$ bits and
$l\le1+\log|c_t|$. The other data
cost $O_{A,\eta}(\log m)$ bits. Thus there are at most
$$
                  2^{(\omega_A(\zeta)+o(1))m}                 \tag{3}
$$
groups, with $\omega_A(\zeta)\to0$ at fixed $A$ as
$\zeta\downarrow0$. This follows from
$\binom Nj\le 2^{N H_2(j/N)}$ applied to both factors.

Fix one nonempty group. Use the residue $y_{r_i}\bmod 2^\ell$
as symbol at slot $i$ and let $\mathcal A_i$ be the set of
symbols there. Put $k_i=J_{r_i+\ell}-J_{r_i}$. Apply
[[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_proof|L13886, Applying the lemmas to a common schedule]]
to this slot. For $r_i\le t\le d=r_i+\ell$ the translation is
$$
 Y_t=y_t+\sum_{t\le j<d}2^{j+1-t}3^{J_t-J_{j+1}}c_j .
$$
The added terms have odd denominators and are even at two.
Use the same parity branches of $T$ on rationals with odd
denominator, taking parity modulo two. For $t<d$, multiplying
the sum by $3^{e_t}/2$ gives $c_t$ plus the sum at $t+1$,
so $T(Y_t)=Y_{t+1}$ with the original parities.
At $r_i$ the translation is common by the extra counts frozen
above. Hence a translate of $\mathcal A_i$ lies in the ordinary
class with $k_i$ odd departures in $\ell$ steps. Those parities
encode the residue bijectively, since $T(2v+e)=3^e v+2e$
for $e=0,1$ is bijective in $v$ modulo the next lower power
of two. Thus $|\mathcal A_i|\le\binom{\ell}{k_i}$.

## 3. Heights and odd counts

Write $L_t=3^{J_t}2^{-t}$ and $W_t=y_t/L_t$. The correction
relative to the linear step is $(e_t+2c_t)/(3^{e_t}y_t)$.
All $y_t\ge2^{m/2}$ and $|c_t|\le2^{\zeta m}$, so the sum of
absolute relative errors is $O_A(m2^{(\zeta-1/2)m})=o(1)$.
Taking logs of the product gives $\log L_t=\log(y_t/y_0)+o(1)$
uniformly. By the bin floor and the common bin at the starts,
$$
 \log L_t\ge-\eta m-o(1),\qquad
 |\log L_{r_i}|\le\eta m+o(1),\qquad
 k_i\ge p(\ell-\eta m)-o(1).                                  \tag{4}
$$
For the last bound compare the endpoint of each slot directly
with its own start, using
$\log(L_{r_i+\ell}/L_{r_i})=k_i\log3-\ell$.
Summing the increments
$$
       W_{t+1}-W_t=(e_t/2+c_t)/L_{t+1}
$$
now gives $|W_t-y_0|\le2^{(\eta+\zeta+o(1))m}$. These estimates
allow arbitrarily high intervening states.

## 4. Seven observed residues

Take a difference of two members of the group, or the difference
of two such differences, with repetitions allowed. Write $U_i$
for the resulting signed sum of states at $r_i$ and
$X_i=U_i/L_{r_i}$ for the same sum of normalized states. The
counts at the starts make $L_{r_i}$ common. Section 3 gives
$$
 |X_j-X_i|\le2^{(\eta+\zeta+o(1))m},\qquad |X_i|\le2^{m+O(1)}
                                                                    \tag{5}
$$
for any slots, since each reset state is at most $2^m$.

Suppose $2^\ell\mid U_i$ on seven observed slots. We prove that
all seven $U_i$ vanish for sufficiently large $m$, uniformly
in the groups. Suppose first that all seven are nonzero for
an unbounded sequence of $m$. Pass to a subsequence with the
observed indices fixed. We use the deletion argument of
[[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_proof|L13886, Separation and completion, (M6)]],
bounding the product afresh in each dimension.

Partition the seven observations in order into $d$ consecutive
groups, initially singletons. In a group of size $k$ beginning
at index $i$ and ending at $j$, keep the last coordinate $X_j$.
Maintain the bounds
$$
                 |X_j|_2\le 2^{-r_j-\ell},\qquad
                 |X_j|_3\ll 3^{J_{r_i}} .                   \tag{6}
$$
They hold initially because $X_j=2^{r_j}3^{-J_{r_j}}U_j$.
The implicit factor may depend on fixed rational relations
obtained on a subsequence. Since $r_j-r_i\ge(k-1)\ell$,
the product of the two finite bounds has logarithm at most
$$
 J_{r_i}\log3-r_j-\ell+O(1)\le \eta m-k\ell+o(m)              \tag{7}
$$
by (4).

Use the coordinate forms at two and three. At infinity use
successive differences of the surviving coordinates followed
by the last coordinate. Each system is fixed and independent.
By (5) and (7) the product of all absolute values is at most
$$
 2^{(1-7b+d\eta+(d-1)(\eta+\zeta)+o(1))m}.                   \tag{8}
$$
The exponent divided by $m$ is at most
$1-7b+13\eta+6\zeta+o(1)<-30\eta$ eventually, for every
$d\le7$. This upper bound includes zero real differences.
Clear the denominators by a common power of three. The product
is unchanged because the scale factors at three and infinity
cancel, and the factor at two is one. Since $J_{r_j}\le n$,
the resulting integer vector has maximum norm at most
$2^{O_A(m)}$. Thus (8) is at most a fixed negative power of
that norm.

For $d\ge2$ the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
puts these vectors in finitely many proper rational subspaces.
On a further subsequence there is a fixed nonzero rational
linear relation among the surviving $X_j$. It has at least two
participants by nonvanishing. Solve for its last participant.
The immediately preceding surviving coordinate exists. Its
group starts at least as late as the start of every group of
an earlier participant. Hence monotonicity of $J$ and the
ultrametric inequality give the last participant the same
ternary bound as this predecessor, up to a fixed factor.

Delete the predecessor, even if its coefficient was zero, and
merge its group into that of the last participant. The retained
coordinate keeps its own binary bound, so (6) holds for the
merged group. All other groups keep their bounds. Reapply (5)
to the new adjacent pairs. This proves (8) in dimension $d-1$
without dividing by any real difference. In dimension one a
nonzero integer has product of absolute values at infinity,
two and three at least one, contradicting (8).

This rules out any unbounded sequence with all seven nonzero.
At least one observed coordinate is therefore zero. By (4)
and (5), at **every** slot,
$$
                 |U_j|\le 2^{(2\eta+\zeta+o(1))m}<2^\ell.    \tag{9}
$$
Divisibility forces zero at all seven observed slots, as claimed.

Two consequences will be used. The first twelve symbols identify
a member exactly. Indeed agreement on seven of them including
$r_1=0$ gives equal reset states, impossible for distinct blocks.
Also, in a realized difference of two symbol vectors, fixing any
seven entries leaves at most
$$
                       B=2^{(18(2\eta+\zeta)+o(1))m}           \tag{10}
$$
possible full differences. Compare each completion with one
fixed completion. Their discrepancy is a difference of differences,
and (9) bounds the number of possible integer discrepancies at
each slot, hence also the number of residues.

## 5. Matching on the last six slots

Write $I=\{1,\ldots,6\}$, $J=\{7,\ldots,12\}$ and
$F=\{13,\ldots,18\}$. We specialize
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_proof|L14098 §4, Projection and counting rules]]
to single slots, using (10) for the two projections. Let $N$
be the size of the fixed group and $P$ the number of ordered
pairs of members matching on $F$, including diagonal pairs.
Cauchy-Schwarz on the sizes of the classes with fixed $F$
symbols gives
$$
                 P\ge \frac{N^2}{\prod_{i\in F}|\mathcal A_i|}. \tag{11}
$$

All shifts are taken modulo $2^\ell$. Fix a realized difference
$a$ on $I\cup J$ from the first member to its partner in such
a pair. For this $a$ each first member has a unique partner by
the first consequence of (9). Draw one edge per pair between
the first member's vectors on $I$ and on $J$. This bipartite
graph is simple, again by that consequence.

Write $E(a)$ for its edge count and $P_I(a),P_J(a)$ for the
counts of ordered vertex pairs sharing a neighbor on each
side. Include diagonals and count each pair only once. Then
$$
                         E(a)^2\le P_I(a)P_J(a).
$$
Indeed for a left vertex $u$ of positive degree the number of
vertices sharing a neighbor with it is at least the average
degree of its neighbors. Thus $P_I(a)\ge\sum_{uv}\deg(v)/\deg(u)$
over edges $uv$ with $u$ on the left. Reverse the ratio for
$P_J(a)$ and use Cauchy-Schwarz.

For a slot $i$ let $Q_i(u,v)$ count bases $s$ with
$s,s+u,s+v,s+u+v\in\mathcal A_i$. If two left vertices share
a neighbor, choose two witnessing edges. The first members
differ by a shift $w$ on $I$ and by zero on $J$. At each slot
$i\in I$ these members and their two partners give the four
corners with shifts $a_i,w_i$. At fixed $w$ the first vertex
determines the second, so the product of the six local counts
bounds the number of ordered vertex pairs. We need no factor
for the number of witnessing neighbors.

Sum over distinct such $w$. Fixing $w_i$ for just one $i\in I$
fixes seven entries of a realized full difference, including
the six zeros on $J$. Hence there are at most $B$ choices of
$w$ for each $w_i$. Hölder with six factors gives
$$
 \begin{aligned}
 P_I(a)&\le\sum_w\prod_{i\in I}Q_i(a_i,w_i)
       \le\prod_{i\in I}\left(\sum_w Q_i(a_i,w_i)^6\right)^{1/6}\\
       &\le B\prod_{i\in I}\left(\sum_v Q_i(a_i,v)^6\right)^{1/6}.
 \end{aligned}                                                   \tag{12}
$$
The same argument for $J$ uses the six zeros on $I$.
Take the geometric mean in (12) to bound $E(a)$. Now each
$a_i$ leaves at most $B$ choices of $a$, by (10) with the
six zeros on $F$. Applying Hölder with twelve factors over
distinct $a$ gives
$$
 \begin{aligned}
 P=\sum_a E(a)
 &\le B\prod_{i\in I\cup J}
        \left(\sum_a\sum_v Q_i(a_i,v)^6\right)^{1/12}\\
 &\le B^2\prod_{i\in I\cup J}
        \left(\sum_{u,v} Q_i(u,v)^6\right)^{1/12}
  = B^2\prod_{i\in I\cup J}\|Q_i\|_6^{1/2}.
 \end{aligned}                                                   \tag{13}
$$
The norms use counting measure, including zero shifts.

## 6. The exponent and the cost of the discarded blocks

Set $z=38/25$, $U=6.37675795$. By the translation in §2,
the four-point row of
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_proof|L14098 §1 (1)]]
applies at every early slot and gives
$\|Q_i\|_6\ll U^\ell z^{-4k_i}$. This uses the order-six
integer vector check. By (4),
$$
 \begin{aligned}
 \log\|Q_i\|_6&\le C\ell+a_C\eta m+O(1),
   &a_C&=4p\log z,\\
 \log|\mathcal A_i|&\le h\ell+a_h\eta m+o(1),
   &a_h&=p\log(p/(1-p)).
 \end{aligned}                                                   \tag{14}
$$
For the second line bound $\log\binom{\ell}{k_i}$ by
$\ell H_2(k_i/\ell)$ and take the entropy tangent at $p$.
Its slope is negative, so the lower bound on $k_i$ suffices.

Combining (10), (11), (13) and (14) yields
$$
 \begin{aligned}
 \frac{\log N}{m}
 &\le 3b(h+C)+3(a_h+a_C)\eta+18(2\eta+\zeta)+o(1)\\
 &\le \sigma+\big(50\sigma+3(a_h+a_C)+54\big)\eta+o(1).
 \end{aligned}                                                   \tag{15}
$$
In particular the coefficient of $\eta$ is independent of $A$.

Here is a rational check of $1/2<\sigma<0.899259584$.
We have $1/2<p<2/3$ since $3<4$ and $3^2>2^3$.
Thus $h>H_2(2/3)=\log3-2/3>5/6$. Also $U^2>32$ and $z^3<4$,
so $C>5/2-16/9$. This gives the lower bound.

For the upper bound set $p_0=6309297535/10^{10}$. In the
following table each integer $a(x)$ satisfies
$a(x)<10^{12}\ln x<a(x)+2$.

| $x$ | $a(x)$ |
| --- | ---: |
| $2$ | $693147180559$ |
| $3$ | $1098612288668$ |
| $1/p_0$ | $460560748311$ |
| $1/(1-p_0)$ | $996768283140$ |
| $U$ | $1852659809893$ |
| $z$ | $418710334858$ |

To check by rational substitution write $x=2^j t$, $1\le t<2$,
and put
$$
 R(t)=2\sum_{i=0}^{11}\frac{((t-1)/(t+1))^{2i+1}}{2i+1}.
$$
Use $jR(2)+R(t)$ as the lower bound and add
$(j+1)9/(100\cdot3^{25})$ for the upper bound. This bounds
the two remainders by geometric series starting in degree 25,
since the series argument is at most $1/3$.

The first two rows give $a(2)-p_0(a(3)+2)>70$, so $p_0<p$.
Both $H_2(p)$ and $\log U-4p\log z$ decrease on this range.
The table gives
$$
 \begin{aligned}
 7a(2)\sigma
 &<3\big(p_0(a(1/p_0)+2)+(1-p_0)(a(1/(1-p_0))+2)\\
 &\qquad{}+a(U)+2-4p_0 a(z)\big)\\
 &<7a(2)\cdot0.899259584 .
 \end{aligned}
$$

Choose $\eta$ so that the loss in (15) apart from $o(1)$
is less than $\epsilon/4$. Then choose $A$ as in §1 and
$\zeta<\eta$ so small that $\omega_A(\zeta)<\epsilon/4$ in
(3). Each member accounts for at most $n$ dates. Summing
over groups and adding the $O_A(m2^{m/2})$ dates set aside
in §1 costs at most $V^{\sigma+\epsilon}$ for large $V$, since
$m<1+\log V$ and $\sigma>1/2$. The remaining blocks contribute
at most $\xi M+(A+1)E_m/\zeta$ visits. This proves (1).

At $V=M^r$ take $\epsilon$ so that $r(\sigma+\epsilon)<1$.
Divide (1) by $M$ and let $\xi$ be arbitrarily small for
$E_m=o(M)$. Conversely if $A(M^r)\ge\theta M$ with fixed
$\theta>0$, take $\xi=\theta/2$ to get $E_m\gg_{r,\theta}M$
for large $M$. For an uncorrected segment contained in $[1,V]$
take $\xi=1/2$ to obtain $M\le2V^{\sigma+\epsilon}$.
For example $\epsilon=10^{-7}$ gives $M=o(V^{0.89926})$.

## 7. Sparse visits with separately capped costs

Use the image bound of
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_proof|L14098 §6]]
with all three integer vector inputs. It gives a fixed positive
integer $K$, $\delta>0$ and $0<\rho_0<0.906311$ with the
following property for all large $m$. Fix any one schedule of
$Km$ integer corrections with uncapped cost at most $\delta m$.
Positive paths with this schedule and $1\le y_0\le2^m$ give
at most $2^{\rho_0 m}$ distinct endpoints.

Choose $\rho_0<\rho<0.906311$. With $K$ fixed, shrink $\delta$
to be less than $1/2$ and satisfy
$K H_2(\delta/K)+6\delta<\rho-\rho_0$. There are at most
$\delta m$ nonzero positions. Counting their supports and coding
the values as in §2 gives at most
$2^{(K H_2(\delta/K)+6\delta+o(1))m}$ schedules. Thus their
union gives $O(V^\rho)$ possible endpoints.

Omit the last $Km$ dates or the whole list if shorter.
For each remaining visit to $[1,V]$, examine the following
$Km$ steps beginning at that visit. If their capped cost is at
most $\delta m$, it equals the uncapped cost. The endpoints of
these windows are distinct by the list hypothesis and belong
to the union just counted. Every other window costs more than
$\delta m$ even after capping, and each correction occurs in
at most $Km$ windows. There are at most $KE_m/\delta$ such
visits. The omitted dates cost $O(\log V)$. For bounded $V$
use $A(V)\le V$ and enlarge the constant. This proves (2).
