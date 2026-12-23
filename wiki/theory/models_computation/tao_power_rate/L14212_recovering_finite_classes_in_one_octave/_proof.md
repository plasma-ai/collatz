---
name: theory/models_computation/tao_power_rate/L14212_recovering_finite_classes_in_one_octave/_proof
desc: |
  Count arrivals at the first tilted minimum in a set of
  binary classes. Use meetings of shifted pairs for the
  fine scales and rotate the whole component label for the
  coarse scales. Restore repeated columns by class sums.
tags: []
sources: []
created: 2026-12-22T23:07:15Z
updated: 2026-12-22T23:10:16Z
---

# theory/models_computation/tao_power_rate/L14212_recovering_finite_classes_in_one_octave/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14212_recovering_finite_classes_in_one_octave/_index|L14212]].
The arrival estimate gives mass in each represented class.
The barrier bound lets us condition the shifted pair estimate
on such a class. At the other end of the range of widths
it suffices to compare the distributions of all labels together.

## 1. Orthogonality and class mass

The projections $P_b$ have nested ranges, so the differences
$P_b-P_{b+1}$ are mutually orthogonal projections perpendicular
to $P_L$. This gives (1) and
$$
 \|F\|_2^2-\|QF\|_2^2
       =\|(I-P_A)F\|_2^2+\|(P_B-P_L)F\|_2^2.                   \tag{6}
$$
Call these the fine and coarse losses. Once $p_C>0$, the
$u_C$ are orthonormal by disjointness.

For odd $z$ write $\mathcal A_z$ for the odd starts $w$ with
$T^t w=z$ and $T^j w>2^{(t-j)/128}z$ for $0\le j<t$, including
$w=z$ at time zero. By
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]],
uniformly for $3\nmid z$, odd $a$ and integers
$0\le d\le\eta\log_2(X/z)$ with an absolute $\eta>0$,
$$
 \#\{w\le X\mid w\in\mathcal A_z,\ w\equiv a\bmod 2^{d+1}\}
         =\frac{X}{2^d z}(b_z+o(1)),\qquad b_z\asymp1           \tag{7}
$$
as $X/z\to\infty$. We use ternary depth zero. For every
$X\ge z$ the unrestricted count is $O(X/z)$. Indeed take
$d=0$ for large ratios. For bounded ratios L13814 (2) gives
$\sum_{w\in\mathcal A_z,\ w\le X}1/w\ll1/z$. If $3\mid z$
only $w=z$ is possible, since an odd step and all its
successors avoid multiples of three.

For an anchor $x$ let $u$ be its odd part and $z$ the odd
part of $3u+1$. Then $3\nmid z$, $z\le2R$, and $x$ reaches
$z$ in $v_2(x)+v_2(3u+1)\le\log_2 x+2$ steps. This path
is retained. Since $\delta<1$, the ratio $2^L/(2R)$ tends
to infinity. Subtract (7) at $2^L$ from (7) at $2^{L+1}$
with $d=0$. The endpoints are even, so this gives
$\gg2^L/z$ starts in the sample. Each reaches $z$ by time
$h$, since $w>2^{t/128}z$ for $t>0$. Thus
$$
                            p_{C(x)}\gg1/R.                     \tag{8}
$$
Here $z$ need not minimize its tilted orbit.

## 2. Conditioning on a finite class

Write $M(n)$ for the site at the first minimum of
$2^{j/128}T^j n$ over $j\ge0$. The date is at most
$128\log_2 n$ by comparison with time zero and positivity.
In particular $C(n)=C(M(n))$ on the sample. This uses only
the retained edges, with no invariance assumption on a finite
class.

Call $z$ a head if $M(z)=z$. Restarting at $M(n)$ shows that
it is a head. An initial halving strictly decreases the
tilted value, so $M(2w)=M(w)$ and every head is odd. For a
head $z$ the odd starts with $M(w)=z$ are exactly $\mathcal A_z$.
Strictness excludes earlier ties and the head condition takes
care of every later date. Thus for all starts through $X\ge z$
the count with $M(n)=z$ is $O(X/z)$ by summing the odd counts
at $X/2^v$ over initial halvings $v$. If $3\mid z$ the only
such starts are the $2^v z$.

We need the head count
$$
 \#\{2^\ell\le z<2^{\ell+1}\mid M(z)=z\}
             \ll (1+\ell)^{-3/2}2^{(1-\delta)\ell}.            \tag{9}
$$
Use the protected walk estimate in
[[theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/_proof|L13734, proof of (d2)]]
with tilt $1/128$. To see why it counts even the heads divisible
by three, put $u=127/(128\log_2 3)$ and let $J_j$ count odd
departures in the first $j$ steps from $z$. At a head each
site through $\ell$ is at least $2^{127\ell/128}$. Hence for
$j\le\ell$,
$$
 -j/128\le\log_2(T^j z/z)
   =J_j\log_2 3-j+O(\ell 2^{-127\ell/128}).
$$
Indeed each odd step adds the correction
$\log_2(1+1/(3T^i z))$ at its departure $i$. Thus $J_j-uj\ge-1$
for large $\ell$. The first $\ell$ parities range bijectively
over binary words in this octave. For a fixed prefix of length
$i$, changing the start by $2^i$ preserves the prefix and adds
$3^{J_i}$ at date $i$, toggling the next bit.

Under independent Bernoulli bits of mean $u$, the cited estimate
bounds the probability of this barrier and a prescribed end
excess $w=J_\ell-u\ell\ge-1$ by $O((w+2)\ell^{-3/2})$.
In the first third the centered sums must stay at least $-1$.
In the last third read backwards they must stay at most $w+1$.
The two independent restrictions cost $O(\ell^{-1/2})$ and
$O((w+2)\ell^{-1/2})$ in probability, respectively.
Given both ends, the middle third has to hit one count, of
probability $O(\ell^{-1/2})$ by the binomial maximum atom bound.
None of these tests uses $z\bmod3$.
Converting to a word count multiplies by
$2^{\ell H_2(u)}((1-u)/u)^w$. Since $1/2<u<1$, summation
over the possible excesses gives (9).

Choose $s=\lfloor c_0g\rfloor$, $D_0=\lceil(2+2/\eta)s\rceil$
and $Y=2^{L-D_0}$. Since $g\le\delta L+(3/2)\log_2 L$,
we may fix $c_0>0$ small enough that $D_0\le L/2$ and
$\delta D_0\le g/2$ eventually. On the sample,
$$
 \Pr(M(n)>Y\ \text{or}\ 3\mid M(n))
       \ll \tau,\qquad \tau=2^{-\delta(L-D_0)}L^{-3/2}.         \tag{10}
$$
For the first event sum $O(1/z)$ over heads above $Y$ using
(9). For the second, a head divisible by three contributes at
most one start $2^v z$ in the octave. Sum (9) through $\ell=L$
and divide by $2^L$, giving $O(2^{-\delta L}L^{-3/2})$.

For a represented class $C$ sum $1/z$ over its heads $z\le Y$
prime to three. This sum is $O(p_C)$, since the odd arrivals
in the octave are disjoint, lie in $C$ and number $\gg2^L/z$
per head by (7), uniformly as $2^L/Y\to\infty$.

For any set $S$ of residues modulo $2^s$ we claim
$$
 \Pr(n\in C,\ n\bmod 2^s\in S)\ll p_C |S|2^{-s}+\tau .         \tag{11}
$$
At each of the heads just retained, fix a nonzero residue with
valuation $v<s$. The odd part of $n$ belongs to one odd class
modulo $2^{s-v}$ through $X=2^{L+1-v}$. We have
$\log_2(X/z)\ge D_0-v$ and $s-v-1\le\eta(D_0-v)$, so (7)
gives $O(2^{L-s}/z)$ starts. For residue zero sum the
unrestricted bounds $O(2^{L+1-v}/z)$ over $v\ge s$, with
zero terms below $z$. This gives the same bound. Sum over
the selected residues and heads, then charge (10) just once
for the set $S$. This proves (11). In particular by (8)
$$
                    \tau/p_C\ll 2^{-g+\delta D_0}\le2^{-g/2}.  \tag{12}
$$

## 3. The fine loss

For a nonzero shift $d$ and a time $t\ge1$ let $S_d(t)$
be the residues of $n$ modulo $2^t$ for which $n,n+d$ fail
to meet at date $t$ with equal odd counts. Use representatives
with both starts positive. A translation by $2^t$ preserves
both parity words and adds the same amount to both endpoints
when the counts agree. Thus the test is well defined. A meeting
with equal counts at any earlier date persists. By
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744 (b1)]]
on a complete period, translating for negative $d$,
$$
             |S_d(t)|2^{-t}\ll\sqrt{(1+\ln(1+|d|))/t}.         \tag{13}
$$

Choose a uniform block of size $2^A$ and two independent uniform
starts $n,n'$ within it. The $2^{L+A}$ ordered pairs are equally
likely. Write $U$ for $C(n)\ne C(n')$. For $t\le h$, different
labels imply failure in (13). At each shift $d=n'-n$ we can
drop the requirement that the partner be in the block when
bounding the count from above. With $t=s\asymp g$, (11) to
(13) give
$$
 \begin{aligned}
 \Pr(n\in C,\ U)
    &\le 2^{-A}\!\!\sum_{0<|d|<2^A}
             \Pr(n\in C,\ n\bmod 2^s\in S_d(s))\\
    &\ll p_C\sqrt{(1+A)/g}+\tau\ll p_C e.
 \end{aligned}                                                   \tag{14}
$$
For $F=\sum_C a_Cu_C$, zero on the other classes, exchangeability
gives
$$
 \begin{aligned}
 \|(I-P_A)F\|_2^2
   &=\tfrac12\mathbb E (F(n)-F(n'))^2\\
   &\le 2\mathbb E(F(n)^2 1_U)
      =2\sum_C\frac{a_C^2}{p_C}\Pr(n\in C,\ U)
      \ll e\sum_C a_C^2 .
 \end{aligned}                                                   \tag{15}
$$
Indeed the difference vanishes off $U$. Taking the sum over
the separate unit columns gives fine trace loss $O(r_R e)$.

For (4), take $t=\lfloor L/2\rfloor$ and count failures
without conditioning on $C$. The octave consists of complete
periods modulo $2^t$. The same signed shift sum using just
(13) gives $\Pr(U)\ll\sqrt{(1+A)/L}$. For an indicator the
two orientations of a disagreement have equal probability, so
$$
 \sum_C\|(I-P_A)u_C\|_2^2
    =\sum_C\frac{\Pr(n\in C,\ U)}{p_C}
    \ll R\Pr(U)\ll R\sqrt{(1+A)/L}.                            \tag{16}
$$
Here (8) suffices. The last bound tends to zero with the
choices in (4), since its square is $O(R^2/L+R/\sqrt L)$.

## 4. The coarse loss

On the circle with uniform measure $dv$ set
$$
 N(v)=\lfloor 2^{L+v}\rfloor,\qquad Z(v)=C(N(v)),
 \qquad \alpha=\log_2(3/2),
$$
using the representative $0\le v<1$. We first show
$$
           \int 1_{\{Z(v)\ne Z(v+\alpha)\}}\,dv\ll L^{-1/2}.    \tag{17}
$$
Put $n=N(v)$, $m=N(v+\alpha)$ and $j=1+\lfloor v+\alpha\rfloor$.
Then $j=1$ or $2$ and $2^j m$ is $3\cdot2^{L+v}$ rounded
down to a multiple of $2^j$. In particular
$|2^jm-(3n+2)|\le5$. The graph contains
$$
             2n\to n,\qquad 2n+1\to3n+2,\qquad
                         2^j m\to\cdots\to m .
$$
Compare $2n$ with $2n+1$, then compare adjacent starts between
$3n+2$ and $2^j m$. All starts are below $2^{L+3}$. Over
that whole starting range, (13) with $d=1$ and
$t=\lfloor L/2\rfloor$ bounds the number of failures by
$O(2^L/\sqrt L)$ using complete periods. Each such pair occurs
for only $O(1)$ values of $n$, since its first entry is $2n$ or
within five of $3n+2$. Each $n$ occupies circle measure
$O(2^{-L})$. This proves (17).

For a block $I$ of size $2^B$ write $p_{C,I}$ for its fraction
in $C$. For this comparison let labels run over **all** classes.
Put $p_C=\Pr(n\in C)$ also for unrepresented labels. The circle
density giving a uniform integer of $I$ under $N$ is
$$
              w_I(v)=2^K(\ln 2)2^v 1_{\{N(v)\in I\}} .
$$
Indeed each integer interval in the variable $2^{L+v}$ has
length one. For a uniform choice of $I$ among the $2^K$ blocks,
$\mathbb E_I w_I(v)=(\ln2)2^v\le2$.

Replace $Z(v)$ under this density by $Z(v+i\alpha)$ for
independent uniform $0\le i<q$. For each $I$ the sum of
absolute changes of label probabilities is at most twice
the probability of a label disagreement. Averaging over $I$
first bounds this probability by
$$
 \frac{2}{q}\sum_{i=0}^{q-1}\int
       1_{\{Z(v)\ne Z(v+i\alpha)\}}\,dv
       \ll q/\sqrt L
$$
by telescoping (17) and translation invariance of $dv$.

The new density for the argument of $Z$ is
$q^{-1}\sum_{i=0}^{q-1}w_I(v-i\alpha)$. It differs uniformly
from one by $O(2^K/q)$. In fact the convergent with denominator
$q$ approximates $\alpha$ within $1/q^2$, so these points are
within $1/q$ of a translated, permuted $q$-grid. On any interval
the fraction differs from its length by $O(1/q)$. Integrate
this bound over the superlevel sets of $w_I$, which are intervals
and have level parameter at most $2^{K+1}$.

We have compared each block law to the law of $Z$ under $dv$
with average error $O(q/\sqrt L+2^K/q)$ in the sum of absolute
differences. Replacing this reference law by the average block
law costs at most the same error. Consequently
$$
            \mathbb E_I\sum_C |p_{C,I}-p_C|
                       \ll q/\sqrt L+2^K/q .
$$
Return to the represented classes. Since $p_{C,I}\le2^Kp_C$,
$$
 \sum_C\|(P_B-P_L)u_C\|_2^2
   =\mathbb E_I\sum_C\frac{(p_{C,I}-p_C)^2}{p_C}
   \le 2^K\mathbb E_I\sum_C|p_{C,I}-p_C|\ll c .                \tag{18}
$$
Here $c\ll L^{-3/16}+q^{-1/2}=o(1)$ since $\alpha$ is
irrational and $q\le L^{1/4}$. By Cauchy-Schwarz the coarse
loss on $F$ is at most (18) times $\sum_C a_C^2$. With
(6), (15) and (16) this proves (2) to (4).

## 5. Repeated columns and the fixed integer test

Fix $x\le R$. Let $H$ have columns $Qu_C$ for the $r_x$ classes
represented through $x$. Let $J$ send a vector of $x$ coefficients
to the $r_x$ sums within these classes. The observed columns
are those of $HJ$. By (2), $H$ is injective for large $L$ and
$$
    \ker G_x=\ker J,\qquad
    \|HJv\|_2^2\ge(1-\varepsilon)\|Jv\|^2.
$$
Here the coefficient spaces have the Euclidean norm. Since
$JJ^\top$ is diagonal with the positive class multiplicities,
$\|Jv\|\ge\|v\|$ on $(\ker J)^\perp$. Thus $G_x$ has rank
$r_x$ and positive eigenvalues at least $1-\varepsilon$.
Its nullity $x-r_x$ is the order at zero of $\det(zI+G_x)$.

For a repeated class choose one matching earlier column to get
$d(x)=0$. For a new class the sum of the residual coefficients
in $C(x)$ is one, whatever the earlier coefficients. Applying
(2) to the class sums gives $d(x)\ge1-\varepsilon$. Taking all
earlier coefficients zero gives $d(x)\le1$.

Every graph edge joins two starts whose full forward paths meet.
This relation is transitive, since two meeting dates on the
middle orbit are ordered and the earlier meeting continues to
the later one. A weak connection therefore gives a meeting.
If the right side of (5) holds, for each fixed $x>1$ the
residual stays below one by a fixed positive margin along a
subsequence. Since $\varepsilon\to0$, some such graph connects
$x$ to a smaller positive integer. By strong induction this
smaller integer reaches one, so $x$ reaches the ordinary cycle
and hence one. Conversely, if every start reaches one, for
each fixed $x$ all sufficiently large graphs contain its path
to one, giving $d_L(x)=0$.

## 6. Fixing five

Use the example “A fixed point at five” in
`paper/parts/p06_certificates/scope_and_open_problems.tex`.
Set $T(5)=5$ and keep every other edge. Take the parameters
of (5) at $x=3$. The anchors $1,2$ share one class and $3$
enters the fixed point $5$, so no connection to them is possible.

For the original map, strict arrivals at $5$ and $85$ each
have sample mass bounded below by a positive constant by (7).
They stay strictly above their target before arrival and thus
still reach it in the modified graph. From $85$ the retained
path goes to $128$ and then halves to one, avoiding five.
This proves the needed mass bound for both classes.

The pairs needed in (16) and (17) start at or above $2^L$.
Even repeated halving through $\lfloor L/2\rfloor$ steps
leaves these paths above five. We can therefore bound failures
on these pairs by (13) for the original map over full periods.
The explicit edges in (17) are also unchanged. Hence
(16) and (18) still give total trace loss $o(1)$ on the two
normalized columns. By Cauchy-Schwarz this bounds the loss
on any unit linear combination. The new class at $3$ therefore
has $d_L(3)\to1$ without any use of (11) for the changed map.
