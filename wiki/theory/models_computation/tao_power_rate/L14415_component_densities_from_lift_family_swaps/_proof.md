---
name: theory/models_computation/tao_power_rate/L14415_component_densities_from_lift_family_swaps/_proof
desc: |
  Bound visits to high families before the first tilted minimum.
  Each pair can connect two components. Find many partners with
  short paths to one, then choose them to avoid every other
  partner family and account for the time after an early lift.
tags: []
sources: []
created: 2026-12-23T03:04:02Z
updated: 2026-12-23T03:04:02Z
---

# theory/models_computation/tao_power_rate/L14415_component_densities_from_lift_family_swaps/_proof

***

Use the [[theory/models_computation/tao_power_rate/L14415_component_densities_from_lift_family_swaps/_index|two experiments of L14415]].
The proof uses the tilted minimum law, strict arrival bounds,
the first-site law and the progression comparison specified
below. The progression comparison assumes the finite-place
rational Subspace Theorem. All times count shortcut steps.

## Families and inverse words

Write $\mathcal F(r)=\{A^jr:j\ge0\}$. A proper lift is
$1\bmod4$, so injectivity of $A$ makes the selected families
disjoint. On odds the map $F$ is $T$ after the permutation
interchanging the two inputs at each level of each pair.
This permutation commutes with $A$, since an odd input outside
the selected families also has its lift outside them. Thus
$$
 T(Ax)=4T(x),\qquad F(Ax)=4F(x)\qquad(x\text{ odd}).
$$
At level $j$ of the pair $(u,v)$ the two possible outputs from
$A^ju$ are $4^jT(u)$ and $4^jT(v)$. Both $T(u)$ and $T(v)$
are odd by the root condition. It takes exactly $2j$ more steps
to reach them. The same holds in the opposite direction. This
proves the asserted time agreement and puts each entire family
in the original component of its root.

The absolute output difference is $4^j3(v-u)/2$, divisible by
$Q$ and $2^{a-1}$ for $a=v_2(D)$. Its ratio to the smaller
output is $3(v-u)/(3u+1)<(v-u)/u$. Since
$A^jr=4^jr+(4^j-1)/3$, the change divided by the input tends
to a positive constant along either family. From identical
starts the two states after $i$ steps agree modulo $2^{a-i}$
for $0\le i\le a$. Indeed, at $i<a$ their parities agree,
applying $T$ to both loses at most one binary digit, and
changing the second output adds a multiple of $2^{a-1}$.

Specify an inverse word by the parity of each successive parent,
starting at the target. The even parent is $2y$ under either
rule. The odd parent exists for both exactly when $y\equiv2\bmod3$.
The original parent is $(2y-1)/3$ and its replacement differs
by zero or $\pm4^j(v-u)$, divisible by $3^b$. Under $T$,
admissibility of a word of length $\ell$ depends only on
$y\bmod3^\ell$ because each inverse step loses at most one
ternary digit. Now induct on $\ell\le b+1$. After matching
the first branch, the remaining word under $F$ can be tested
under $T$ at the modified parent by induction. There are at most
$b$ remaining steps, so moving to the original parent preserves
the answer. The empty word starts the induction. Each admissible
word has a unique path in each map, so counts agree as well.

## One pair and returns

For one pair with $u\notin B$, $v\in B$, let $H_r$ be the
set of starts whose original paths hit $\mathcal F(r)$, including
at time zero. Let $I$ indicate that $T(u)\in H_u$. Pointwise,
$$
 [\tau_F(x)<\infty]-[x\in B]=[x\in H_u]-(1-I)[x\in H_v].        \tag{3}
$$
Indeed $H_u$ and $H_v$ are in distinct components. The original
suffix from $T(v)$ avoids $\mathcal F(u)$ and cannot visit
$\mathcal F(v)$, since this would repeat $T(v)>2$ inside the
basin of the cycle $\{1,2\}$. A switch from $\mathcal F(u)$
therefore leads to one. A switch from $\mathcal F(v)$ leads
to $T(u)$, whose original suffix stays outside $B$. It recovers
success exactly on a return to $\mathcal F(u)$. Such a return
repeats $T(u)$, so $I=0$ on escape and $I=1$ if $u$ lies on
a cycle. The test in (3) includes a possible return at a lift
even if the root itself is never revisited.

## Component probabilities and the deadline at one

Let $h(x)$ be the first minimizing time of $2^{t/128}T^t x$
over $t\ge0$ and $P(x)=T^{h(x)}x$. The tilted value tends to
infinity, and comparing with time zero gives
$h(x)\le128\log_2 x$. A halving decreases the tilted value,
so $P(x)$ is odd. Taking the suffix gives $P(P(x))=P(x)$.

Write $\Pr_X$ for the uniform law on positive integers through
integer $X$. By
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]],
the law of $P$ tends in total variation to a probability $\pi$
positive at every odd $z$ prime to three with $P(z)=z$. Every
component contains such a site. Follow the path through its
first odd departure. Its output is $2\bmod3$, all later sites
remain prime to three, and the minimum of this suffix qualifies.
Projecting the two laws to components gives total variation
convergence there too, since $P(x)$ belongs to the component
of $x$. This proves positivity and existence of all component
densities and a uniform $o(1)$ error for arbitrary unions of
components. Their masses sum to one, so the ordered lists exist.
A component without a cycle escapes, since each path there visits
each site at most once.

Write $\rho=\pi(B)$. For $X=2^M$, take a fixed finite set
of minima in $B$ of mass at least $\rho-\epsilon$. All starts
with $P(x)$ in this set reach that site by $128M$, then reach
one in bounded additional time. Letting $\epsilon$ decrease
to zero gives
$$
 \Pr_{2^M}(x\in B,\ \tau_T(x)>140M)=o(1).                      \tag{4}
$$

For a fixed choice of swaps the altered set $U$ has
$O(k\log(2X))$ sites through $X$. Adjoin all $z$ satisfying
$P(z)=z$. By the first-site law of
[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817]],
the first site in this union under $T$ has a limiting law in
total variation. Its sparseness hypothesis applies to $U$ with
exponent $1/2$ and a constant depending on the choice. The maps
agree until arrival and cannot have passed one, which is itself
in the union. Eventual success under $F$ is a function of that
site, proving existence of the density. This step takes $X$
to infinity at fixed $M,F$.

## Visits before the first minimum

For a finite set of odd sites $W\subset(Y,LY]$, $Y\ge1$ and
fixed $L>1$, we claim uniformly in $X$ that
$$
 \Pr_X(\exists t<h(x):T^t x\in W)\ll_L (|W|/Y)^\xi             \tag{5}
$$
for some absolute $\xi>0$. It suffices to consider
$0<r=|W|/Y<1$.

At the first such hit let $y$ be the state at the earliest
tilted minimum up to and including the hit, and let $\ell$ be
the time from that minimum to the hit. The site $y$ is odd,
since an earlier even site would be followed by a tilted drop
and the hit itself is odd. The path to $y$ is a strict arrival.
If its length is $m$, then $T^i x>2^{(m-i)/128}y$ for $i<m$.
By [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1),(2)]],
the number of odd starts through $X$ with such an arrival is
$O(X/y)$. For large $X/y$ take no extra digits in (1) there.
For bounded $X/y\ge1$ multiply its reciprocal sum bound (2)
by $X$, and for $X<y$ the count is zero. Stripping initial
halvings preserves strictness, so summing the bounds through
$X/2^i$ over $i\ge0$ gives the same order for all starts.

For fixed $\ell$ there are at most $2^\ell|W|$ possible $y$
by the indegree bound. Growth per step is at most two, so
$y>Y2^{-\ell}$. The probability for this $\ell$ is $O(4^\ell r)$.
For a second bound observe that a strictly lower tilted value
occurs later, because the first global minimum is after the hit.
By positivity there, and minimality up to the hit,
$$
 2^{\ell/128}<y\le LY2^{\ell/128},\qquad
 T^i y\ge2^{-i/128}y\quad(0\le i\le\ell).
$$
Together with $y>Y2^{-\ell}$ this leaves $O_L(1+\ell)$ dyadic
intervals $[2^n,2^{n+1})$. Each has $n\ge j=\lfloor\ell/128\rfloor$.

For any input $y$ and $J$ odd departures in $j$ steps,
$$
 T^j y=3^J2^{-j}y+c,\qquad 0\le c\le3^J .
$$
Indeed an additive contribution at step $i$, $0\le i<j$,
is at most $3^J2^{i-j}$. On the intervals above $y\ge2^j$,
so $2^{-j/128}y\le 2\cdot3^J2^{-j}y$ and
$J\ge(127j/128-1)/\theta$ for $\theta=\log_2 3$.

Every $j$-bit parity word occurs once per period $2^j$.
Inductively, adding $2^i$ preserves the first $i$ parities
and changes the next state by $3^{J_i}$, odd, where $J_i$
counts the odd departures among those $i$ steps.
Thus each extension is represented once. The required odd
fraction eventually exceeds $3/5$, since $3^5<2^8$. For small
fixed $\lambda>0$ the fraction with $J\ge3j/5$ is at most
$$
 \left(e^{-3\lambda/5}(1+e^\lambda)/2\right)^j
$$
by averaging $e^{\lambda J}$. The base has negative derivative
at zero and equals one there. Each full dyadic interval is a
union of periods, so the reciprocal sum over the possible $y$
in it is $O(2^{-c_1 j})$ for some $c_1>0$. The strict arrival
bound now gives probability $O_L((1+\ell)2^{-c_2\ell})$ at
fixed $\ell$, for some $c_2>0$. Sum the $O(4^\ell r)$ bound
through $\lfloor\log_2(1/r)/4\rfloor$, costing $O(\sqrt r)$,
and this exponential bound above it. Reducing the exponent
to absorb the logarithmic factor proves (5).

For at most $2k$ roots in $(M,CM]$ the level $j$ sites lie in
$(4^jM,(C+1)4^jM]$. Summing (5) gives
$$
 \Pr_X(\text{hit one of these families before }h(x))
 \ll_C (k/M)^\xi\sum_{j\ge0}4^{-j\xi}\ll_C (k/M)^\xi .        \tag{6}
$$
On cyclic components we can also bound later hits. Retain
a finite set of actual minima carrying all but $\epsilon$
of the cyclic mass. Their futures are bounded and hence avoid
all these families for large $M$. Total variation bounds the
remaining cyclic sample mass by $\epsilon+o_X(1)$. Consequently
for $k=o(M)$ the probability of a start in a cyclic component
ever hitting such a family is $o(1)$, uniformly over the roots.
This holds with $X=2^M$ and also for the upper limit in $X$
followed by $M\to\infty$. It applies in particular to the high
partners alone in the low-root experiment.

## Upper bounds

Make an undirected graph on the original components with one
edge between the components of each pair. A modified step stays
in a vertex or traverses its pair's edge, at any lift level.
At most $k$ vertices besides $B$ can be connected to $B$ by
these edges. Only those components can supply new successes
from outside $B$.

In the distant test, gains from cyclic components outside $B$
require hitting a high family along the original path, so their
mass tends to zero by (6) and the later-hit estimate. Escaping
contributors have mass at most $\sum_{i\le k}d_i$. In the low
test the bound outside $B$ is $\sum_{i\le k}e_i$. Uniform
convergence for unions of components transfers these bounds
to the samples. Equation (4) bounds improvements within $B$
for the deadline version. This proves the upper bounds in (2)
and for growing budgets, with $k=o(M)$ needed only for the
distant test.

## Partners reaching one quickly

For each $u\equiv3\bmod4$ in $(M,(3M+1)/2]$ there are
$\gg M^\kappa$ eligible distant partners $v$ reaching one by
$\lceil250\log_2 M\rceil$ under $T$. The same holds for each
low $u$ with partners in $(2M,3M]$. The constants are uniform
in $u$ for fixed parameters.

In the distant test take an interval $(w,w+L]=(u,(1+\eta')u]$
with fixed $0<\eta'<\eta$ and $(3/2)(1+\eta')<C$. It lies
within the root bound for large $M$. In the low test take
$(w,w+L]=(2M,3M]$. Thus $w,L\asymp M$. Write $D=2^a q$ with
$q$ odd. We have $4\mid D$ and $D\asymp M^{1-\kappa}$.
Fixing $u\bmod2^a$ fixes the first $a$ parities. With $j$
ones, the map $T^a$ there is $z\mapsto3^j2^{-a}z+c$ with
$0\le c\le3^j$ by the affine expansion above. The class
$u\bmod D$ in the interval maps bijectively onto a progression
of step $s=3^jq$ in the image interval. Indeed the affine
extension sends successive class members to successive members
of that progression. The image has length $H=3^j2^{-a}L$
and left endpoint comparable to $H$ since $2^a/L=o(1)$.
Rounding down both endpoints keeps the same integers and
changes the length by at most one.

We have
$$
 H/s=L/D\asymp M^\kappa,\qquad
 H\le (3/2)^a L\ll M^\theta .
$$
Thus $H\to\infty$ uniformly and $s\le H^{1-\kappa/(2\theta)}$
eventually, also with the rounded length. The prime factors
of $s$ divide $3Q$. Use
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794 (1)]]
with this fixed exponent, margin $\log_2 H$ and
$p=\lceil240\log_2 M\rceil$. Indeed for $\nu=1-\theta/2$
we have $(1+1/\nu)\theta<10$, so
$p\ge(\log_2 s)/\nu+\log_2 H$ for large $M$. The fraction
landing in $\{1,2\}$ at step $p$ in the progression differs
by $o(1)$ from the fraction in the full image interval.

In the full interval the minimum law tends uniformly to $\pi$,
by subtracting the counts at the two endpoints in L13778 (a)
and using their bounded ratios to $H$. All these starts reach
their own minima within $128\theta\log_2 M+O(1)$ steps. A fixed
finite list of minima in $B$ captures all but arbitrarily little
of $\rho$ and takes bounded further time to reach one. Since
$128\theta<240$, the fraction in $\{1,2\}$ at time $p$ tends
to $\rho>0$. No other component can contribute. Restoring the
first $a$ steps and allowing one more step from two fits the
claimed $250\log_2 M$ bound for large $M$. There are
$\asymp H/s$ candidates, proving the supply estimate.

## Attaining the sums

Fix a finite list of distinct escaping components for the distant
experiment, or components outside $B$ for the low experiment.
In each choose finitely many minima, losing at most $\epsilon$
in total mass across the list. In one component their paths have
a common downstream odd site. Indeed, merge the paths one by one
using intersection of forward paths and continue to an odd site.

For distant pairs follow successive odd sites from that common
site to the first above $R=(3M+1)/2$. For large $M$ its predecessor
$u$ exists and is at most $R$. If $T(u)$ were even, the next odd
site would be at most $(3u+1)/4\le u$. Hence $T(u)$ is odd and
$T(u)>R$, giving $u>M$ and $u\equiv3\bmod4$. Up to $u$ all
odd sites from the common site are at most $R$, and all even
sites are at most $(3R+1)/2$. Since they are distinct, every
retained minimum reaches $u$ within $3M+O(1)$ steps including
the fixed path to the common site.

For low pairs take a fixed downstream odd $u$ with $T(u)$ odd.
An escaping sequence of odd sites must rise somewhere. On an
extra cycle there is also such a rise, since an even $T(u)$
would lead to a strictly smaller next odd site at each $u>1$.
Use a root on the cycle in this case. These roots qualify for
large $M$ and take bounded time to reach from the retained minima.

For each selected root $u_i$ take an independent uniform choice
$v_i$ from its short partner list. The original path from $v_i$
through its first visit to one has $O(\log M)$ sites including
$v_i$. Each site belongs to at most one family. Conditional on
$v_i$, the chance that this path meets $\mathcal F(v_j)$ for
a given $j\ne i$ is $O(\log M/M^\kappa)$. A union bound over
the fixed list gives a choice with no such encounters. This
also excludes duplicate partners. The path from $T(v_i)$ avoids
its own family by the return argument for (3). All partner paths
lie in $B$ and avoid every $\mathcal F(u_j)$.

Now count precisely those starts $x$ whose **first global tilted
minimum** $P(x)$ is retained in component $i$. An arbitrary later
visit to a site minimizing its own suffix has no comparable time
bound. The original path from $x$ reaches $u_i$ at a time $t$
with
$$
 t\le h(x)+3M+O(1)\le131M+O(1)\qquad(x\le2^M).
$$
Before or at $t$ it encounters no selected family other than
$\mathcal F(u_i)$ by component membership. Let its first such
encounter be $A^ju_i$ at time $s\le t$, possibly before $h(x)$.
The modified path reaches $T(v_i)$ at $s+1+2j\le t+1$.
For $j=0$ this uses $s\le t$. For $j>0$ the original sites
at times $s+1,\ldots,s+2j$ are even, so the odd root cannot
appear there. The path from $T(v_i)$ is free of further changes.
The total time is at most
$$
 131M+O(1)+\lceil250\log_2 M\rceil<140M
$$
eventually. The same route gives eventual success without any
restriction on $x$.

The minimum law gives all the selected mass up to
$\epsilon+o(1)$ in either experiment. Losses in $B$ require
an original visit to a high partner family, negligible by (6)
and the later-hit estimate for this fixed list. Choose the
largest up to $k$ components of the appropriate type and send
$\epsilon$ to zero. An empty list needs no changes. This proves
(2) for both objectives. For a growing budget, each fixed list
eventually fits. Exhaust the mass by finite lists after taking
the lower limit. The low-root lower bound thus uses only fixed
numbers of high partners, regardless of the growth of $k$.

## Decreasing the width

For each fixed smaller positive width the partner estimate
eventually gives at least $\lceil M^{\kappa/2}\rceil$ entries
for every eligible $u$ in the defining range of $\eta_M$.
Such roots exist for all large $M$. Hence $\eta_M\to0$.
The retained lists still make each conflict probability
$O(\log M/M^{\kappa/2})=o(1)$, enough for every fixed list
of components. The lower bound follows as before and the upper
bound follows by inclusion among the choices at fixed width.
