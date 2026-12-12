---
name: theory/g2_divergence/L13799_occupation_at_future_minima/_proof
desc: |
  Observe short parity blocks near future minima. A
  second datum determined by each block controls the
  effect of excursions between observations.
tags: []
sources: []
created: 2026-12-12T14:08:14Z
updated: 2026-12-12T14:08:14Z
---

# theory/g2_divergence/L13799_occupation_at_future_minima/_proof

[[theory/g2_divergence/L13799_occupation_at_future_minima/_index|..]]

***

Use $T(2x)=x$, $T(2x+1)=3x+2$. Write $J_r(x)$ for the
number of odd departures in the first $r$ steps and use
binary logs. Define
$$
 \lambda=\log 3,\quad \beta=\lambda-1,\quad
 z=41/25,\quad a=(\log z)/\lambda,\quad
 f=\tfrac12\log(2307770049/625000000).
$$

## 1. Two counting estimates

The required correlation bound is
$$
 \left(\sum_{d\bmod 2^B}
   \left(\sum_{x\bmod 2^B} z^{J_B(x)+J_B(x+d)}\right)^{12}
           \right)^{1/24}
       \le 2^{fB+o(B)}.                                         \tag{1}
$$
Apply parts (b) and (c) of
[[theory/spine_potential/L13630_base2_spectral_transfer_operator/_proof|L13630]].
For clarity, the integer matrices to be applied to a
positive integer array $V(r,w)$ have indices modulo $2^{10}$
and $2^{11}$ respectively. For $c=0,1$ set
$q=\lfloor w/2\rfloor+c2^{10}$ using $0\le w<2^{11}$.
Set
$$
 \begin{aligned}
 (A_c V)(r,w)
    &=25^2 V(r,q)+41^2 V(r,3q-(3^r-1)/2)
                                          &&(w\text{ even}),\\
 (A_c V)(r,w)
    &=25\cdot41\big(V(r+1,3q+2)+V(r-1,q+(1-3^{r-1})/2)\big)
                                          &&(w\text{ odd}).
 \end{aligned}
$$
Use powers of three modulo $2^{12}$ before division by two,
using the inverse for a negative exponent. The
[[theory/g2_divergence/L13799_occupation_at_future_minima/evidence/_index|finite check]]
constructs $V$ and verifies entrywise
$$
     (10^6)^{12}\big((A_0V)^{12}+(A_1V)^{12}\big)
                       \le (2307770049 V)^{12}.
$$
The array is proposed by numerical iteration. Positivity,
the range of integer products and the final inequalities
are checked with integers. Dividing the resulting rate by
$25^2$ gives (1). The same check gives
$$
  \rho=13/24,\quad \omega=11/24,\quad
  \gamma=(f-a)/\rho<0.9083,\qquad \omega\gamma<a.                 \tag{2}
$$

For a finite simple bipartite graph let $P_L,P_R$ count
ordered pairs of vertices on the respective sides having
a common neighbor. Include diagonal pairs. Then
$$
                       (\#\text{edges})^2\le P_LP_R.            \tag{3}
$$
For a left vertex $u$ of positive degree the number of partners
is at least the average degree of its neighbors. Hence $P_L$
bounds the sum of $\deg(v)/\deg(u)$ over edges $uv$ with
$u$ on the left. Use $P_R$ for the reciprocal ratios and
apply Cauchy-Schwarz.

## 2. A family with a common height profile

Put
$$
 I_C(m)=\#\{T^{Cm}x:1\le x\le 2^m\},\qquad
 \alpha_C=\limsup_{m\to\infty}m^{-1}\log I_C(m),\qquad
 \alpha=\lim_{C\to\infty}\alpha_C
$$
for integer arguments. The last limit exists since taking
another image cannot increase cardinality. Suppose
$\alpha>\gamma$. Choose $C_j\to\infty$ and $m=m_j\to\infty$
with $I_{C_j}(m)=2^{(\alpha+o(1))m}$. Keep one initial integer
per final image.

We can pass to a subsequence and subsets still having
$2^{(\alpha+o(1))m}$ members on which
$$
   m^{-1}\log T^{\lfloor tm\rfloor}x-1\longrightarrow F(t)
       \quad\text{locally uniformly for }t\ge0,\qquad
   F(0)=0,\quad F\ge0.                                          \tag{4}
$$
Indeed fix $A>0$ and $0<\eta<1$, put $m'=\lceil(1-\eta)m\rceil$
and take a fixed $C'$ with $(1-\eta)\alpha_{C'}<\alpha$.
At each $r\le Am$ at most $I_{C'}(m')$ members can have
$T^r x\le 2^{m'}$ for large $j$. Their final images are distinct
and $C_jm-r\ge C'm'$. Their union over these $r$ has strictly
smaller exponential rate. After deletion the interpolated
profiles on $[0,A]$ are bounded with slopes in $[-1,1]$.
Cover them by finitely many balls of radius $\eta$ in uniform
norm and retain a largest part. Take $A\to\infty$, $\eta\to0$
sufficiently slowly that the losses are $o(m)$ bits. Compactness
on each bounded interval gives (4). Since every odd multiplier
there is $3/2+o(1)$, the limiting upward slope is at most
$\beta$, in the sense $F(t+u)\le F(t)+\beta u$ for $u\ge0$.

For each member put
$$
 L_r=3^{J_r(x)}2^{-r},\qquad W_r=T^r x/L_r .
$$
The exact increment and its consequences on fixed compact
time intervals are
$$
 \begin{aligned}
 W_{r+1}-W_r&=\frac{{\bf1}_{T^r x\ {\rm odd}}}{3L_r},\\
 m^{-1}\log L_r&=F(r/m)+o(1),\qquad
 W_r=x+O(2^{o(m)}).                                             \tag{5}
 \end{aligned}
$$
For the log estimate sum $\log(1+1/(3T^i x))$ over odd
departures. By (4) that sum is exponentially small. The
increment formula and $F\ge0$ now give the last estimate.

## 3. Intervals near future minima

Choose a sufficiently large fixed integer $K$ and put
$b=K^{-2}$, $\epsilon=b^3$, $R=24K$. Starting with $s_1=0$,
choose finite times $s_{i+1}\ge s_i+b$ with
$$
            F(s_{i+1})\le\inf_{t\ge s_i+b}F(t)+\epsilon .
$$
Write $F_i=F(s_i)$, $g_i=\inf_{t\ge s_i}F(t)$,
$d_i=g_{i+1}-g_i$ and $w_i=F(s_i+b)-F_i$. Then
$$
 \begin{gathered}
 0\le F_i-g_i\le\epsilon,\qquad
 0\le d_i\le\beta b+2\epsilon,\qquad w_i\ge d_i-2\epsilon,\\
             F(t)\ge g_{i+1}-\epsilon\qquad(t\ge s_i+b).
 \end{gathered}                                                  \tag{6}
$$
Choose the first positive multiple $n$ of $R$ satisfying
$$
       \rho nb\ge1+\omega D+K^{-1/2},\qquad
       D=\sum_{i=1}^n d_i=g_{n+1}.
$$
This exists with $nb=O(1)$ since $\rho>\omega\beta$.
The overshoot is at most $\rho Rb$ by monotonicity of $D$.
In particular
$$
                  \rho nb=1+\omega D+O(K^{-1/2}).               \tag{7}
$$
Every time up to $s_{n+1}$ is now fixed before $m$ increases.

Color indices $1,\ldots,n$ alternately left and right within
each consecutive block of $R$ indices. Choose the orientation
in each block to give the heavier part in $d_i$ to the side
of smaller total so far. The imbalance is bounded by the
largest block weight. Each side has $n/2$ indices of total
weight $D/2+O(Rb)$.

On each side sort the indices by decreasing $d_i$ and form
batches of twelve in this order. Make twelve lists, one for
each rank within the batches. Each list has weight $D/24+O(Rb)$.
Indeed the sum of the drops from first to last within batches
is at most the largest individual weight. Thus keeping all
of one side and one list of the other keeps $\rho n$ indices
and omits at most $\omega D+O(Rb)$ weight. This sorting affects
only the lists used for counting. The time order within blocks
still alternates.

## 4. Data at each observation

Set $r_i=\lfloor s_i m\rfloor$, $B=\lfloor bm\rfloor$.
Pass to a largest subfamily with fixed counts $a_i=J_{r_i}(x)$
for $1\le i\le n+1$ and fixed odd counts $k_i$ in the intervals
of $B$ steps starting at $r_i$ for $i\le n$. This costs $o(m)$
bits since the list of times is fixed. Put
$y_i=T^{r_i}x$ and $L'_i=3^{a_i}2^{-r_i}$. The symbol at
$i\le n$ consists of
$$
 \left(y_i\bmod 2^B,\ V_i\right),\qquad
 V_i=\left\lfloor 2^{m g_{i+1}}(W_{r_i+B}-W_{r_i})\right\rfloor .
$$
Keep just the residue at $n+1$. The residue determines all
$B$ parities, so in the fixed family (5) determines $V_i$
from that same residue. By (5) and (6),
$$
 \left|V_i-2^{m g_{i+1}}(W_{r_{i+1}}-W_{r_i})\right|
                   \le 2^{(\epsilon+o(1))m}.                   \tag{8}
$$
Indeed after the interval each increment through the next
observation has size at most $2^{(-g_{i+1}+\epsilon+o(1))m}$.
The rounding of the interval ends costs $O(1/m)$ in scaled
time and the number of steps is $O_{F,K}(m)$. This is where
the choice of times allows an excursion above both ends.

Fix the first symbol of each block and the last residue at
$n+1$ throughout the family. Keeping a largest part costs
at most $(n/R+1)B=O(m/K)$ bits.

## 5. Separation of differences

Subtract symbols in $(\mathbb Z/2^B\mathbb Z)\times\mathbb Z$
at each ordinary slot and in the first factor at $n+1$.
Let $O$ consist of the fixed slots, one whole side and one
list of the other side, with any additional slots allowed.
For a difference of two members, or the difference of two
such differences, assume the resulting symbols vanish on $O$.
Use the same signed combination of the actual states $y_i$
to define the integers $U_i$, and write $X_i=U_i/L'_i$.
We claim that, for all large $m$,
$$
                         U_i=0\quad(i\in O).                    \tag{9}
$$

For $i\in O$ the divisibility by $2^B$ and (5) give
$$
    X_i=2^{r_i+B}3^{-a_i}v_i,\quad v_i\in\mathbb Z,\qquad
    |X_i|\le 2^{(1+o(1))m}.
$$
Moreover for $i\in O$ and every $j>i$ through $n+1$,
$$
                 |X_j-X_i|\le2^{(-g_{i+1}+\epsilon+o(1))m}.      \tag{10}
$$
Use (8) and the vanishing combination of $V_i$ through
the next observation, then (5) and (6) for all later steps.

Suppose along a subsequence that every observed coordinate
is nonzero. Keep $O$ fixed by passing to a subsequence.
Apply the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem]]
at two, three and infinity to the vector of these coordinates.
Use coordinate forms at the finite places. At infinity take
the differences between consecutive observed coordinates
and the final coordinate itself. Each system is independent.
The product of the absolute values is bounded above by
two raised to $m$ times
$$
 \begin{aligned}
 &1+\sum_{i\in O}(F_i-b)
           -\sum_{i\in O,\ i\le n}(g_{i+1}-\epsilon)+o(1)\\
 &\qquad\le 1-|O|b+\sum_{1\le i\le n,\ i\notin O}d_i
                +(2n+1)\epsilon+o(1)\\
 &\qquad\le -K^{-1/2}+O(Rb+n\epsilon)+o(1)<0.                 \tag{11}
 \end{aligned}
$$
Indeed the finite places contribute at most
$2^{-r_i-B}3^{a_i}$ for each coordinate. Use (10) at
infinity. The middle line uses $g_1=0$, $g_{n+1}=D$.
The strict sign holds for large fixed $K$, then large $m$.

Clearing a common power of three preserves the product
and gives an integer vector of sup norm at most
$2^{O_{F,K}(m)}$. Thus the strict negative margin in (11)
suffices for the theorem. In dimension at least two, pass
to a subsequence with a fixed nontrivial integer relation.

We detail the elimination since a relation need not have
every coefficient nonzero. Write $a'_i$ for the current
denominator exponents, initially $a_i$. We keep the actual
surviving coordinates unchanged. They have representations
$2^{r_i+B}3^{-a'_i}v'_i$ with $v'_i$ integral up to a bounded
power of three in the denominator. The surviving indices
represent consecutive groups of the original observed indices.
Each surviving index is the last of its group and its $a'_i$
is the original exponent of the first member of that group.

Let $j$ be the last index with nonzero coefficient in the
relation and $i$ the previous surviving index. Such an $i$
exists since $X_j\ne0$. The relation gives
$v_3(v'_j)\ge a'_j-a'_i-O(1)$ by bounding all its earlier
terms at three. Replace $a'_j$ by $a'_i$ and divide $v'_j$
by $3^{a'_j-a'_i}$. Delete coordinate $i$, merging the two
groups. This preserves the stated representation.

For the new vector take the same systems of forms in the
smaller dimension. In the upper estimate for the binary log
of the product the increase is at most
$$
                 r_i+B-\lambda a'_j+mg_{i+1}+o(m)\le o(m),      \tag{12}
$$
with $a'_j$ its value before replacement. Indeed the deleted
finite term gives $r_i+B-\lambda a'_i$ and the new denominator
saves $\lambda(a'_j-a'_i)$. The difference at $i$ has been
removed and any preceding difference still satisfies (10).
These are changes in the bounds, so no division by a possibly
zero form is used. Finally $a'_j\ge a_{i+1}$ by the group
description and
$$
 \lambda a_{i+1}/m=s_{i+1}+F_{i+1}+o(1)
                    \ge s_i+b+g_{i+1}+o(1).
$$
This proves (12). The bounded denominators add at most
$O(1)$ to each estimate. There are only finitely many steps
at fixed $K$. Repeat to dimension one, where the product
for a nonzero integer at these three places is at least one,
a contradiction.

Some observed coordinate therefore vanishes. For an earlier
observed $i$, (10) gives $|U_i|\le 2^{(2\epsilon+o(1))m}<2^B$,
so $U_i=0$ by divisibility. After a vanishing observed $i$,
the next observed $j$ is at most $i+2$ by alternation within
blocks and the fixed first positions. Now (6) and (10) give
$|U_j|\le 2^{(\beta b+4\epsilon+o(1))m}<2^B$. This proves (9)
by propagation.

In particular any difference of two symbol vectors has at
most
$$
                       2^{(3n\epsilon+o(1))m}                  \tag{13}
$$
possible completions given its restriction to $O$. Compare
each completion with one fixed completion by using (9) for
four members. Each omitted slot $i$ has $i-1,i+1\in O$.
By (10) at $i-1$ the resulting $U_i$ has absolute value at
most $2^{(2\epsilon+o(1))m}$. For each possible integer value,
(8) and $U_{i+1}=0$ confine the combination of $V_i$ to at
most $2^{(\epsilon+o(1))m}$ values. Multiply over omitted slots.

## 6. Counting pairs and images

Make a bipartite graph with vertices the vectors of symbols
on the two sides. A member joins its two vectors. By (9)
at $i=1$ no two members give the same edge. Consider ordered
pairs on the left sharing a neighbor. Their symbol difference
can be extended by zeros on the right and at all fixed
positions using that neighbor. Let $\mathcal D$ be the set
of the resulting left differences. For each left slot $i$
let $c_i(d)$ count ordered pairs of the possible symbols at
that slot with difference $d$. Then
$$
                  P_L\le\sum_{\Delta\in\mathcal D}
                               \prod_{i\ {\rm left}}c_i(\Delta_i).
$$
Apply Hölder to the twelve factors obtained by grouping
the product by lists. Within each twelfth power sum use
(13) for the projection to the corresponding list and then
allow all differences on that list. This yields
$$
      P_L\le 2^{(3n\epsilon+o(1))m}
        \prod_{i\ {\rm left}}\left(\sum_d c_i(d)^{12}\right)^{1/12}.
$$
Grouping $d$ by the residue difference and dropping the
second datum can only increase the power sum. Every symbol
is determined by its residue, with $k_i$ odd departures.
Hence by (1),
$$
         \left(\sum_d c_i(d)^{12}\right)^{1/24}
               \le 2^{fB-k_i\log z+o(m)}.
$$
Indeed the indicator of an allowed residue $x$ is at most
$z^{J_B(x)-k_i}$. The same estimates hold on the right.

Apply (3) and restore the cost of the fixed slots. We have
$\lambda k_i/m=b+w_i+o(1)$ by (5). Taking the limit in $m$
first, (6) and (7) give
$$
 \begin{aligned}
 \alpha &\le nb(f-a)-aD+O(K^{-1}+n\epsilon)\\
        &\le \gamma+(\omega\gamma-a)D+O(K^{-1/2}).
 \end{aligned}
$$
Since $D\ge0$, (2) and $K\to\infty$ contradict $\alpha>\gamma$.
This proves $\alpha\le\gamma$. For any $s>\gamma$ choose
$C$ with $\alpha_C<s$ to get the asserted image bound.

## 7. Visits

Take $m=\lceil\log V\rceil$ for large $V$. In a finite segment
of distinct states delete the last $Cm$ terms, or all terms
if the segment is shorter. The remaining terms at most $V$
give distinct images $Cm$ steps later. Their number is at
most $I_C(m)$. On the union of all cycle points and one
forward ray from each escaping component, $T$ is injective
and maps the union into itself, so no deletion is needed.
This proves both visit estimates, absorbing bounded $V$ into
the constants. Choose $\gamma<s<10/11$ and sum over dyadic
intervals to obtain the uniform reciprocal power bound.
