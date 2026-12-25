---
name: theory/models_computation/tao_power_rate/L14532_sublinear_exit_samples/_proof
desc: |
  Cut at a tilted minimum. A second cut detects earlier
  labels on a strict prefix. Sum the prefix over a strip of
  count pairs and use the last steps of each generator to
  restrict the trits of the suffix. At linear size many
  labels admit strict arrivals from above the box.
tags: []
sources: []
created: 2026-12-24T04:09:36Z
updated: 2026-12-24T05:33:35Z
---

# theory/models_computation/tao_power_rate/L14532_sublinear_exit_samples/_proof

***

For [[theory/models_computation/tao_power_rate/L14532_sublinear_exit_samples/_index|L14532]]
we use the strict arrival estimates of L14423 and L13814.
Write $\log=\log_2$, $\theta=\log 3$ and $\tau=1/128$. Call
an odd integer prime to three a unit. Every label is odd with
$$
                        (2B-1)/3<y\le B .
$$
Each generator first enters $A$ at its own label since the next
step exits. Conversely any smaller start first entering there
would be in the scan. It could not have exited earlier since
that exit would supply an earlier label, nor repeated before
entry. Thus $b_y$ is also the least positive start whose
first visit to $A$ is at $y$.

## 1. Strict arrivals at two counts

For odd $z$ let $K_{z,i}(R)$ sum $z/x$ over positive odd $x$
with $T^R x=z$, $J_R(x)=i$ and
$$
             T^a x>2^{\tau(R-a)}z\qquad(0\le a<R).
$$
Include the empty path and use zero for impossible counts.
Let $p_i$ be the law of the sum of $i$ independent positive
gaps with $p_1(g)=2^{-g}$, and $p_0$ the unit mass at zero.
Use convolution in duration. With
$E_{z,0}=p_0$ and $E_{z,i}=K_{z,i}-p_1*K_{z,i-1}$ for $i\ge1$,
[[theory/g2_divergence/L14423_first_visit_variation_by_minimum/_proof|L14423, proof (6)]]
gives, uniformly in $z$,
$$
 K_{z,i}=\sum_{l=0}^i E_{z,l}*p_{i-l},\qquad
 \sum_{l\ge0,\ h\ge H}|E_{z,l}(h)|\ll(1+H)^{-8}\quad(H\ge0).
                                                                    \tag{2}
$$
This uses only the strict estimate there, valid also at periodic
terminals. No bound on the fibers of the label set is required.

For $R\ge i\ge1$, $p_i(R)=2^{-R}\binom{R-1}{i-1}$. The
binomial maximum and Stirling's formula give
$$
 \begin{aligned}
 K_{z,i}(R)&\ll (1+R)^{-1/2},\\
 \sqrt{4\pi n}\,K_{z,n+O(1)}(2n+O(1))&=2c\beta_z+o(1),
 \end{aligned}                                                     \tag{3}
$$
uniformly in $z$ and for bounded shifts. Indeed for $h\le R/2$
the kernel in (2) is $O((1+R)^{-1/2})$ and for larger $h$
use the tail against one. For each bounded $h$ we have $l\le h$
on the support. At the shifted counts the scaled kernel tends
to one for each such pair. Truncate first at a fixed $h$ cutoff,
using (2) in the two ranges to make the scaled remainder small.
The limiting coefficient $\sum_{l,h} E_{z,l}(h)$ equals
$\lim_{i\to\infty}\sum_R K_{z,i}(R)$ by summing (2).
By [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814, proof §§4 and 5]]
this is $(2-\theta)\ln(2)\,\beta_z=2c\beta_z$, where
$\beta_z$ is the constant denoted by $b_z$ in L13814.
It is comparable to one on units and zero otherwise.

For each interval $I$ of bounded length we also have
$$
        \sum_{R,i\ge0:\ R-\theta i\in I}\sup_z K_{z,i}(R)\ll1,      \tag{4}
$$
uniformly in its location. In (2) replace each error by its
absolute supremum, at most $C(1+h)^{-8}$ for $l\le h$ and
zero otherwise. These bounds sum over $l,h$. For fixed $l,h$
the remaining kernel sum counts expected visits to a translate
of $I$ by the walk with increments $g-\theta$, including time
zero. After first entry a visit $k$ steps later requires a fresh
sum of $k$ increments at most $|I|$. The increments have positive
mean $2-\theta$, so for small $a>0$,
$\mathbb E\exp(-a(g-\theta))<1$. The exponential bound on these
probabilities sums uniformly, proving (4).

## 2. A bound per octave with prescribed digits

At fixed odd terminal $w$, take strict arrivals from odd $z$
with a fixed count $m\ge 4n/5$ of odd departures.
Allow every duration. In any
octave $[2^b,2^{b+1})$ and any odd class modulo $2^{d+1}3^e$,
$$
                   \sum_z 1/z\ll_w 2^{-d}3^{-e}/\sqrt n           \tag{5}
$$
for $0\le d,e\le\delta n$ with a sufficiently small absolute
$\delta>0$.

Indeed the binary class prescribes $\ell\le d+1$ ones in its
first $d+1$ parities. Take $\delta<1/10$ small enough that
$\ell+e\le\epsilon_0(m-\ell)$ in
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814, proof (7)]]
for large $n$. Test the measure in position $\log(z/w)$ against
the function equal to one on $[b-\log w,b+1-\log w]$, decreasing
linearly to zero at distance one on both sides and zero beyond.
After multiplying the restricted $w/z$ weights by $2^d3^e$,
that estimate gives an average of translated tests against
the unrestricted strict row at $m-\ell$ odd departures, up to
$O(n^{-7})$.

In any strict arrival of duration $r$ and odd count $j$ the
position is $r-\theta j+O(1)$. In fact the correction in
$$
       T^r z=2^{-r}3^j z
           \prod_{\substack{a<r\\T^a z\ {\rm odd}}}
                       (1+1/(3T^a z))                            \tag{6}
$$
is bounded by strictness and the geometric sum of reciprocals.
Thus each translated test meets only boundedly many durations
at $j=m-\ell$, all at least $j\gg n$. Use (3) at each to obtain
(5). This argument drops a duration restriction only for an
upper bound.

## 3. Large cuts on the way to a label

Cut a first entry at the first minimum of $2^{\tau a}T^a x$
through entry inclusive. The cut site $z$ is odd since the
terminal is odd and halving decreases the tilted value. The
prefix to $z$ is strict. The suffix has length $s=H(z)$ and
$$
               T^a z\ge2^{-\tau a}z\qquad(0\le a\le s).          \tag{7}
$$
Hence $z$ determines the label and both suffix counts. In our
sample it therefore fixes the prefix counts $R,i$ as well.
By (3) its contribution is at most
$O(\sqrt{n/(1+R)}/z)$.

For $M,j\ge1$, summing over distinct such $z$ with $z\ge M$
and $s\ge j$ gives, for some absolute $\alpha>0$,
$$
               \sum_z 1/z\ll M^{-\alpha}+(1+j)2^{-\alpha j}.     \tag{8}
$$
In octave $[2^b,2^{b+1})$ and for $r\le\min(s,b)$ the affine
bound $T^r z\le3^{J_r(z)}(2^{-r}z+1)$ follows by summing the
additive terms at odd steps after division by $3^{J_r(z)}$.
Thus (7) forces
$J_r(z)\ge((1-\tau)r-1)/\theta$. The slope exceeds $1/2$.
The fraction of such words among all $r$ bits is exponentially
small in $r$ by the binomial tail. The parity words occur equally
often in the octave since changing bit $a$ preserves all earlier
parities and flips parity $a$ by the odd numerator of the slope.

For $s\ge\lfloor b/2\rfloor$ test $r=\lfloor b/2\rfloor$ once
and sum over octaves. Otherwise test $r=s$ and sum over $s$.
For each $s$ only $O(1+s)$ octaves occur, since
$$
             (2/3)^s(y+1)\le z+1,\qquad z\le2^{\tau s}y         \tag{9}
$$
by $T(u)+1\le3(u+1)/2$ and (7), with $y$ comparable to $B$.
This proves (8), decreasing $\alpha$ if needed. For $s<j$
and fixed $j$, at most $2^s$ preimages per label and (9) give
$$
                    \sum_z 1/z\ll 3^j |A|/B                     \tag{10}
$$
for all sufficiently large $B$.

Now assume $K=o(B)$. Through first entry all sites are distinct,
and for large $B$ no path reaching a label can have departed
from $1$, since it would then stay in $\{1,2\}$.
By [[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
the product in (6) for this path is below $29/20$. Consequently
$$
 x\ge(20/29)(4/3)^n\,2^{t_y}y/3^{q_y}
       \ge(20/29)(4/3)^n b_y ,
$$
the second inequality by (6) on the generator. When $R<n/10$
we have $z\ge2^{-R}x\ge2^{3n/10}$ eventually and $s\ge n$.
Use (8) at these two cutoffs to absorb even the factor $\sqrt n$.
For $R\ge n/10$ the cost per cut is $O(1/z)$. Apply (8) and
(10) with $|A|\le K$. Taking the upper limit first and then
letting $j,M$ grow shows that cuts above $M$ have vanishing
total mass in this order of limits.

## 4. Keeping the arrivals to a fixed cut

For each fixed odd $w$, eventually $w\le K$. A bounded orbit
then meets no label for large $B$. An unbounded orbit tends to
infinity by distinctness. Its time to its own label grows to
infinity, so it satisfies (7) through that label eventually
exactly when $P(w)=w$, where $P$ takes the site at the first
global tilted minimum. Indeed a failure of (7) at a fixed date
eventually precedes the label, and a later occurrence of $w$
has strictly larger tilted value than at zero.

For such an escaping $w$ let $m$ be the least member of its
component. The two paths from $w,m$ meet at fixed dates before
either exits for large $B$. Hence they give the same label $y$
and $b_y=m$. The differences of their durations and odd counts
to $y$ are fixed. The required strict arrivals to $w$ thus have
counts $H=2n+O_w(1)$ and $J=n+O_w(1)$. By (3) their full scaled
mass tends to $2\beta_w/w=\pi(w)$ by
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1) and the head identity]],
where $\pi$ is the law of tilted minima. Every such arrival
followed by the path from $w$ contributes with cut $w$ unless
it has already visited $A$.

Consider a lost arrival. Cut again, now through its first
label $y'\in A$, writing $z$ for the cut, $R,i$ for the counts
to $z$, and $s$ for the time from $z$ to $y'$. As in §3, $z$
fixes $s$. It also fixes the remaining counts to $w$ since
strictness forces a first visit there. Thus each $z$ still
has only one prefix pair and satisfies (7). The suffix from
$z$ to $w$ is strict and takes at least $\log(y'/w)$ steps,
so $z\gg_w B^\tau$. For $R\ge n/10$ equations (8) and (10)
give a scaled loss tending to zero as in §3.

Suppose $R<n/10$. By (6) and strictness to $w$,
$x\asymp_w (4/3)^n$ and again $z\ge2^{3n/10}$ eventually.
For $s\ge\delta n$ use (8) to absorb $\sqrt n$. It remains
to consider $s<\delta n$. In an octave of $z$ the possible
pairs $R,i$ satisfy
$$
                R-\theta i\in (2-\theta)n-b+[-C_w,C_w]
$$
by (6) on the strict prefix to $z$. At each such pair apply
(5) to the strict suffix to $w$ with $J-i\ge4n/5$. The prefix
cost multiplies that reciprocal estimate by at most
$\sqrt{4\pi n}\sup_z K_{z,i}(R)/c$. By (4), after summing
the pairs the scaled loss per octave in any one prescribed
class is therefore $O_w(2^{-d}3^{-e})$.

For $j\le s<\delta n$ prescribe the first $s$ parities,
using $d=s-1$, $e=0$. We have $s\le b$, so (7) restricts
the fraction of words to $O(2^{-\alpha s})$ as in §3, even
conditioning the first bit to be one. Summing the $O(1+s)$
octaves in (9) costs $O_w((1+j)2^{-\alpha j})$ in total.

For $s<j$ fix a large integer $L$. Since $K=o(B)$, every
generator needs at least $L$ steps to reach its label for
large $B$, by the first growth bound in (9). The last $L$
steps to $y'$ start at most at $B$. Thus their odd count $k$
satisfies
$$
           (2B-1)/3 < y'\le3^k(2^{-L}B+1),\qquad
           k\ge p=\lfloor L/\theta\rfloor-3
$$
eventually. There are $O(2^{(1-\eta)L})$ such parity words
for some $\eta>0$ by $1/\theta>1/2$. Each fixes a single
class of $y'$ modulo $3^p$, since the slope is $3^k/2^L$.
As $3^p\asymp2^L$, the fraction of allowed classes is
$O(2^{-\eta L})$. For each of at most $2^s$ words from $z$
to $y'$, pulling these classes back modulo $3^p$ increases
that fraction by at most $3^s$ by the same affine formula.
Use the octave bound with $d=0,e=p$, permitted for fixed $L$
as $n$ grows. The cost is $O_{w,j}(2^{-\eta L})$. Send
$n,K,B$ to infinity first, then $L$, then $j$. This proves
that each fixed cut loses vanishing scaled mass.

The cuts are disjoint by the first minimum rule. For finitely
many cuts their contributions converge in absolute sum, each
at its eventual component index. The remaining sample mass
is controlled by §3. By
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]]
$\pi$ is a probability supported on unit heads and each
component has natural density $\pi(E)$ by invariance. This
also applies to the union of escaping components. Exhausting
the cuts therefore gives $D$ in absolute sum.

## 5. Linear sizes

Suppose $K\ge\epsilon B$ along a subsequence for fixed
$\epsilon>0$. Fix $l\ge1$ with $(2/3)^l<\epsilon$. Every odd
$y\in[3B/4,4B/5]$ with $3^l\mid y+1$ is a unit label. Indeed
$2^l(y+1)/3^l-1$ is a positive odd start at most $K$ for
large $B$, with $l$ successive rises to $y$ and then an exit.
There are $\gg_\epsilon B$ such labels.

Discard labels with $b_y<\rho B$, choosing $\rho>0$ small
enough to retain a positive proportion by distinctness of
the $b_y$. If $t_y>D_0$ then the first $D_0$ steps stay at
least at $b_y$, since a smaller site would generate the same
label. For any fixed $D_0$, the word estimate of §3 bounds
the number of these starts by $O(B2^{-\alpha D_0})$ for
large $B$, by covering $[\rho B,B]$ with full octaves.
Choose $D_0$ large enough to leave $\gg_\epsilon B$ labels
with both shifts bounded.

For each retained $y$ choose $4\le g\le9$ with
$2^g y\equiv4\bmod9$, possible since two has order six.
Then $u=(2^g y-1)/3$ is an odd unit above $2B$. It reaches
$y$ in $g$ steps with one odd departure, with all intermediate
sites at least $2y>B$. Prepend the strict arrivals to $u$
at counts $2n+t_y-g,n+q_y-1$. Every resulting path first
enters $A$ at $y$. By the uniform estimate (3) and
$\beta_u\gg1$, these add $\gg_\epsilon 1/B$ at each retained
index since $u\ll B$. Thus a fixed positive mass remains at
indices at least $\rho B$, whereas the corresponding tail
of $D$ tends to zero. This proves necessity in (1).
