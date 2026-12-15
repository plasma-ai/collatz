---
name: theory/models_computation/tao_power_rate/L13876_uniform_odd_meetings/_proof
desc: |
  Bound the reward of distinct odd departures. Localize
  high scores at small sites on escape and compare rewards
  up to first entry on a cycle.
tags: []
sources: []
created: 2026-12-15T04:47:47Z
updated: 2026-12-15T04:47:47Z
---

# theory/models_computation/tao_power_rate/L13876_uniform_odd_meetings/_proof

[[theory/models_computation/tao_power_rate/L13876_uniform_odd_meetings/_index|..]]

***

Use the odd return $S$, total shortcut count $H_n$, product $P_n$
and winner $W_n$ of the [[theory/models_computation/tao_power_rate/L13876_uniform_odd_meetings/_index|statement]].
All starting sites in the inverse comparison are positive and odd.

## Exact depth and finite comparison

The offset of a path of depth $n$ into $v$ is
$v-3^nx/2^{H_n(x)}$. Maximizing it gives the same winner. The initial
offset is zero. A last edge with gap $a$ sends offset $E$ to
$2^{-a}(1+3E)$, so every offset at depth $n$ is at most $(3/2)^n-1$.

The predecessors of $v$ are $(2^av-1)/3$ for $a\ge1$ with
$2^av\equiv1\pmod3$. Among the two such gaps through four, at least
one gives a predecessor prime to three. Indeed the two powers differ
by a factor of four, so the two numerators cannot both vanish modulo
nine. Thus every positive depth admits a path with offset at least
$1/16$ by extending backwards. Only finitely many last gaps satisfy
$$
 2^{-a}\big(1+3((3/2)^{n-1}-1)\big)\ge1/16.
$$
Recurse at their predecessors, discarding a multiple of three whenever
another inverse step is required. This computes the maximum $E_n(v)$
by finite rational comparisons. Equal normalized values force equal
sources by oddness. Any loss persists under a common continuation by
(1), so a winner at depth $n$ also wins at each earlier depth along
its own path.

For comparison, the
[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_index|adjacent inverse maxima]]
restrict sources to integers coprime to six, and the
[[theory/models_computation/L13780_rational_products_and_injective_orbits/_index|incoming cost maxima]]
allow shorter histories. At terminal $5$ the one-step winner is $3$,
while restricting to sources coprime to six gives $13$. The exact
two-step offset is $7/32$ via $13$, below the one-step offset $1/2$.
Indeed $3$ has no predecessor, the best predecessor of $13$ has gap
two, and every remaining last gap is at least five. These comparisons
supply no premise of the proof.

## A uniform bound on distinct departures

On any finite segment of distinct odd departures, the sum of
$\log(1+1/(3x))$ over the departures $x$ is below $34$. The part
from $x>B$ tends uniformly to zero as $B$ grows. Logs are natural.

Expand the segment into shortcut sites, stopping at the input of
the last odd departure.
All sites are distinct since a repeated even site would repeat the
next odd site. For $k\ge0$ omit the final $k$ odd departures, or all
if fewer remain. Let $a$ count the remaining starts $x$ in
$[2^k,2^{k+1})$. Their images $T^kx$ occur at distinct positions in
the expanded segment. Their length-$k$ parity words are distinct too.
Each shared parity reduces the two-adic valuation of a nonzero
difference by one, and distinct starts in this interval differ by
less than $2^k$.

With $s$ odd departures in the word, the initial term in $T^kx$ is
$3^sx/2^k<2\cdot3^s$. The added terms sum to at most
$\tfrac12\sum_{i=0}^{s-1}3^i$, so $T^kx<3\cdot3^s$. Sum over the
distinct positive images and then bound by all binary words to get
$$
 \frac23 a^{3/2}\le\sum_{i=1}^a\sqrt i
 \le\sum_x\sqrt{T^kx}\le\sqrt3(1+\sqrt3)^k.
$$
Thus $a<2(49/25)^k$ since $27/4<8$ and
$(1+\sqrt3)^2<15/2<(49/25)^3$. Restoring the omitted departures
and using $\log(1+u)\le u$ for $u\ge0$ gives the summable bound
$$
 \frac13\sum_{k\ge0}\left(k2^{-k}+2(49/50)^k\right)=34.       \tag{3}
$$
The tails of this series give the stated uniformity, also on infinite
paths without repetition by truncation.

## One terminal for all earlier starting levels

Fix $z$ and $r_j$ as above. Put $L=\lim_{j\to\infty}1/P_j(z)$,
which exists by monotonicity. For $m\ge0$ consider every positive odd
$y$ with $S^{m+t}y=r_t$ for some $t\ge0$. Define
$$
 R_m(y)=P_{m+t}(y)/P_t(z).
$$
The ratio is independent of the meeting index $t$ because later
factors cancel. For every $c>L$ there is a single $J\ge1$ such that
for every $m$ and every such $y$,
$$
 R_m(y)\ge c\quad\Longrightarrow\quad S^{m+J}y=r_J.           \tag{4}
$$

If the reference orbit never repeats, neither does any meeting orbit.
By (3) the infinite products are finite, and
$R_m(y)=P_\infty(y)/P_\infty(z)$. Since $cP_\infty(z)>1$, the
uniform tail forces each qualifying orbit to visit some $w\le B$ for
one common $B$. For each such small odd $w$ whose orbit meets the
reference, choose one equality $S^a w=r_b$. Take $J\ge1$ at least
all the chosen $b$. If $S^iy=w$, then for sufficiently large $k$
$$
 r_{b+k-i-a}=S^ky=r_{k-m}.
$$
Nonrepetition gives $i+a=m+b$. Advancing from $w$ by $a+J-b$
steps proves (4). The visit to $w$ may occur after the original
meeting. This proof gives no algorithm to decide
which small orbits intersect the reference.

If the reference enters a cycle at index $b$, every lap multiplies
the product by a factor greater than one, so $L=0$. Choose
$J\ge\max(1,b)$ with $\exp(34)/P_J(z)<c$. If a source misses
$r_J$ at depth $m+J$, its first aligned meeting has index $t>J$.
Its first cycle entry must be at depth $m+t$. Earlier entry would put
both paths on the cycle one step before meeting, where injectivity
would force earlier equality. Thus its first $m+t$ departures are
distinct and (3) gives $R_m(y)<\exp(34)/P_J(z)<c$.

The threshold is sharp. For any $J,m\ge0$ choose a predecessor
$w\ne r_J$ of $r_{J+1}$ with $3\nmid w$, and go back another
$m+J$ steps to $y$. Infinitely many such predecessors exist since
adding six to a gap $a$ preserves $2^a r_{J+1}-1$ modulo nine,
hence the predecessor's residue modulo three.
This source misses $r_J$ at depth $m+J$ and has
$R_m(y)>1/P_{J+1}(z)\ge L$.

Now take $c=1/P_1(z)>L$. For $j\ge J$ and $n=m+j$ there is a path
into $r_1$ at depth $m+1$ since $3\nmid r_1$. It continues to $r_j$
and has ratio above $c$. The winner $W_n(r_j)$ has at least this
ratio. A later strict improvement would have still larger ratio and
would already pass $r_J$ by (4), hence $r_j$ at depth $n$.
Cancellation contradicts optimality there. This proves permanence
and (2).

## Proof of the prescribed depth

If $q$ reaches one, any source entering $q$ is greater than one. At
arrival at one it loses to the constant odd path at one, whose factors
are all $4/3$ while the source has a strictly smaller first factor.

Conversely, remove initial powers of two from a start missing one.
On its odd orbit a rise has gap one and a fall has gap at least two.
The only fixed point is one, since $Sx=x$ implies $x\mid3x+1$.
At a peak $q$ entered by a rise and followed by a fall, the entering
step gives $2q\equiv1\pmod3$ and the departing step gives
$3q+1\equiv0\pmod4$. Thus $q\equiv5\pmod{12}$.

Without repetition there are arbitrarily late strict records. Follow
each such record to the end of its rising run. The run ends because
each rise gives $Sx+1=3(x+1)/2$ and removes one factor of two from
$x+1$. At the resulting record peak $q=r_j$, all $j+1$ sites through
$q$ are distinct positive odds at most $q$, so $2j+1\le q$. Choose
$j\ge J$. Uniform permanence applies to every $n\ge128q$ at this peak.

With repetition take the largest odd site $q$ of the cycle, again a
peak. Fix $n\ge128q$ and take the cycle source $x$ with $S^nx=q$.
Since $P_n(W_n(q))\ge P_n(x)$ and these two paths agree from $q$
onward, any later strict challenger to $W_n(q)$ also beats $x$.
Let $y$ be the challenger and $d$ the first depth with $S^dy=S^dx$.
If $d\le n$, then $S^ny=q$. Cancelling the common tail after $n$
gives $P_n(y)>P_n(W_n(q))$, contradicting optimality at $q$.
Thus $d>n$. Cancelling after $d$ gives $P_d(y)>P_d(x)$. By
injectivity on the cycle, $y$ first enters it at depth $d$.
Its preceding departures are distinct. Yet
$$
 \log P_d(x)\ge d\log(1+1/(3q))\ge\frac{d}{3q+1}>34,
$$
using $\log(1+u)\ge u/(1+u)$ for $u\ge0$ and $q\ge5$. By (3) the
challenger cannot beat it. Thus in either case a missed orbit gives
a peak with permanent winners at every depth at least $128q$.

## The remaining inequality

For $j\ge0$ write $v=S^jq$ and $d=h(q)+j$. The open step is to
show that for each tested $q$ some $j$ satisfies
$$
 2^{g(v)}E_{d+1}(Sv)>1+3E_d(v).
$$
The weak inequality follows by extending the current winner one step.
Equality keeps the same winner by uniqueness. Hence the first strict
inequality gives exactly the first loss of the prescribed source.
The argument gives no upper bound on the wait.
