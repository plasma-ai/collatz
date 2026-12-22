---
name: theory/g2_divergence/L14073_common_arrival_clocks_and_minima/_proof
desc: |
  Transfer the clock law through a fixed low set. Count strict
  arrivals at prescribed times and bound sources in short intervals.
tags: []
sources: []
created: 2026-12-17T19:32:00Z
updated: 2026-12-17T19:32:00Z
---

# theory/g2_divergence/L14073_common_arrival_clocks_and_minima/_proof

***

We prove the [[theory/g2_divergence/L14073_common_arrival_clocks_and_minima/_index|arrival and minimum estimates]].

## Notation

Use binary logs, $\theta=\log 3$, $g=1-\theta/2$,
$\sigma=\theta/(2g^{3/2})$ and $T(2x)=x$, $T(2x+1)=3x+2$.
Fix a positive integer $x$. Put $y_k=T^k x$ and let $J_k$ count odd
departures before $k$. Fix $\epsilon>0$, take integers $f\ge\epsilon k$
and let $k\to\infty$. Set
$$
 q=3^{J_k},\qquad N=\theta J_k+f,\qquad X=2^N.
$$
Take $u=y_k+qs$ for $s$ uniform in $1,\ldots,2^f$, optionally
restricted to the half giving odd $u$. Let $\ell$ be its first visit
time to $y_k$, possibly infinite, and $j$ the number of odd departures
before a finite visit. Write $C$ for the component of $x$, consisting
of all starts sharing a forward state with $x$, and $d$ for its natural
density. [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]] gives this density and $d>0$ since $C$ contains a
fertile head, for example a sufficiently late odd tail minimum on
escape or the cycle minimum otherwise.

Put $b=k$ for an escape and $b=0$ for eventual periodicity.
For each fixed real $z$,
$$
 \Pr(\ell<\infty)\to d,\qquad
 \Pr(\ell\le b+N/g+z\sqrt N)\to d\,\Phi(z/\sigma).
$$
Conditionally on a hit, $\ell-\theta j$ is $k+f+O_P(1)$
on escape and $N+O_P(1)$ on eventual periodicity. Here $O_P(1)$
means tightness in probability.

## A fixed finite set under ordinary sampling

First sample uniformly through $X$. Let $m=N/g+z\sqrt N+O(1)$
be an integer. For each fixed integer $H\ge1$, the probability of
being in $C$ and visiting $[1,H]$ by $m$ has limsup at most
$d\Phi(z/\sigma)$ and liminf at least
$\pi(C\cap[1,H])\Phi(z/\sigma)$, with the tilted head law $\pi$
of L13778. Also the probability of any such visit, in any component,
by $p\le N/g-\delta N$ tends to zero for each fixed $\delta>0$.

To see this, start a fair walk $V_i=N-i+\theta K_i$ with $K_i$
the sum of $i$ independent fair bits. Set $v=N^{3/10}$ and
$D=\lfloor v/20\rfloor$. At node $i$ use the uniform positive
integers through $2^{V_i}$ and the same test with $m-i$ steps left.
Stop at the first $V_i\le v$ or at $i=m-2D$.
The initial probability differs by $o(1)$ from the mean of this
stopped test.

Indeed at each nonterminal node split by parity. The weights are
halves up to $O(2^{-V_i})$. The even images give the lower child
and the odd images lie in class two modulo three in the upper
child, up to bounded endpoint differences. A visit at the initial
site costs at most $O(H2^{-V_i})$. For the odd child, temporarily
test visits only from date $D$ of that child, with component read
at that date. An earlier visit would require a child start at most
$2^D H$, costing $O(H2^{D-v})$ under either law. Split the child
interval into blocks of $2^{2D}$ consecutive integers. [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]] at
date $D$ compares the class and uniform endpoint laws on each
complete block to $O(D^{-6})$ in absolute mass norm. Block weights
have relative error $O(2^{-2D})$, and the remainder costs
$O(2^{2D-v})$. At most $O(N)$ levels are used, proving the comparison.
For odd-only sampling force the very first bit one and apply the
same replacement. A fixed first increment has no effect on the
limits below.

For $\tau=\inf\{i:V_i\le v\}$, the difference
$V_l-\min_{i\le l} V_i$ is tight by reversal of the increments.
Indeed a small positive exponential moment of an increment is
less than one, so a geometric sum bounds the upper tail.
The ordinary central limit theorem gives
$\Pr(\tau\le m+O(v))\to\Phi(z/\sigma)$. At a time stop above
$v$ the test costs $O(H2^{2D-v})$. On $\tau\le m-200v$ the
remaining interval has log height in $(v-1,v]$, so the conditional
component probability tends uniformly to $d$. The first minimum
of $2^{i/128}T^i w$ for a residual start $w$ occurs by $128v$ by comparison
with date zero. Its law tends uniformly to $\pi$, giving the lower
bound. The intervening strip has probability $o(1)$. The early
claim follows by first taking the bound for the whole space with
any negative fixed $z$, then sending $z$ to minus infinity.

## The passage to the progression

Translate the unrestricted interval to $(y_k,y_k+X]$, changing
probabilities by $o(1)$. Indeed $y_k2^k/3^{J_k}\le x+2^k$ by summing the
normalized odd increments, so $y_k/X=O_x(2^{-f})$. This applies
to odd sampling also.

Take $p$ nearest to $(\log q+N)/(2g)$. Since
$\log q/N\le\theta/(\theta+\epsilon)<1$, [[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794]] applies at $p$,
with the optional odd restriction. It transfers the component
and the first visit to $[1,H]$ **from** $p$ onwards, jointly,
to $o(1)$ in absolute mass norm. The early claim just proved
allows using the same fixed-set bounds under this convention
in the unrestricted sample. The component probability in the
progression tends to $d$.

The limiting upper probability of membership in $C$ and missing
$[1,H]$ from $p$ onwards is at most $d-\pi(C\cap[1,H])$, by the
lower bound with $z$ arbitrarily large. Here probabilities are
on the whole sample. On an escape every fixed $w\in C\cap[1,H]$
hits $y_k$ after $k+O_H(1)$ steps for sufficiently large $k$, since
$w$ meets the ray at a fixed date. Nonperiodicity makes the date
unique. Thus if the first visit from $p$ to $[1,H]$ is at $l$ in
$C$, the first visit to $y_k$ is at $l+k+O_H(1)$, even if tests
before $p$ are omitted.

In the periodic case include the entire cycle in $[1,H]$. Visits
to $y_k$ before $p$ force $T^p u$ on the cycle, an event of
probability $o(1)$ by the unrestricted early bound and L13794.
Otherwise, a visit at $l$ as above yields first arrival at $y_k$
between $l$ and $l+O_H(1)$, since every such fixed $w$ enters
that cycle after a bounded wait. Let $H\to\infty$ last.
L13778 gives $\pi(C)=d$ and the asserted limits follow.

Finally the probability that $\log u<N-R$ is at most
$2^{1-R}+O(2^{-f})$, and $u\le(1+o(1))X$. On a first hit
the path through its last departure is distinct, so the product
of odd corrections is bounded absolutely by distinct-site
occupation. Thus $\ell-\theta j=N-\log y_k+O_P(1)$ on hits.
On escape $\log y_k=\theta J_k-k+O_x(1)$ by the same bound,
and on periodicity $y_k$ stays bounded. Subtract the two centers using
$1/g-1=\theta/(2g)$. The tight error divided by $\sqrt N$
vanishes in probability, proving the joint limit.

## Prescribing the same two counts

Now suppose $x$ escapes. Abbreviate $F_t=F_t(x)$ and $F=F_\infty(x)$.
The occupation estimate below gives $1\le F/x\ll1$ absolutely.
There are infinitely many tail minima because the path escapes.
They are odd since the next step from an even integer is smaller.
After the first odd departure all states are prime to three.
Here $C>0$ denotes the fixed width parameter. Take a fixed list
of these odd unit tail minima. For every integer duration
$|\ell-k-N/g|\le C\sqrt N$ take
$$
 j=\left\lceil(\ell-k+\theta J_k-N+\log F)/\theta\right\rceil .
$$
For each $z=y_t$ on the list put $h=\ell-k+t$ and $i=j-J_k+J_t$.
For sufficiently large $k$ one has $k>t$. We have
$h=N/g+O_C(\sqrt N)+t$, $h-2i=O_C(\sqrt N)+O_{x,t}(1)$ and
$$
 \frac{x}{3F} X\le \frac{F_t}{3F}X
 \le z2^h/3^i\le (F_t/F)X\le X .
$$
Thus the ratio $|h-2i|/\sqrt i$ is eventually bounded in terms
of $C$ alone.

Use the strict odd arrivals of
[[theory/g2_divergence/L14003_odd_and_shortcut_counts/_proof|L14003, Section 1]]
with tilt $1/128$. Their row $K_i(h)$ sums $z/u$ over odd starts
with duration $h$, odd count $i$ and $T^l u>2^{(h-l)/128}z$ for
$l<h$. For $P(r)=2^{-r}$ on positive integers that proof gives
$$
 K_i=\sum_{b=0}^i E_b*P^{*(i-b)},\qquad
 \|E_b\|_1\ll (1+b)^{-9},\qquad
 \sum_{b\ge0}\sum_d E_b(d)=\kappa_z .
$$
Here $P^{*0}$ is unit mass at zero. The uniform bound $\kappa_z\gg1$
for $3\nmid z$ follows from
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814, Section 4]].

For fixed $b,d$ the ratio $P^{*(i-b)}(h-d)/P^{*i}(h)$ tends uniformly
to one in this range by $P^{*i}(h)=2^{-h}\binom{h-1}{i-1}$
and Stirling's formula. The denominator is $\gg_C i^{-1/2}$.
For $b\le i/2$ the ratio is bounded uniformly in $d$ by the
negative binomial maximum. For $b>i/2$ the contribution after
division is $O_C(i^{1/2-8})$. Dominated convergence gives
$K_i(h)=(\kappa_z+o(1))P^{*i}(h)$ for each fixed $z$.
Strictness bounds the correction product by an absolute constant
by geometric summation. Thus the starts lie in $[cX,X]$ for
an absolute $c>0$, hence inside $(y_k,y_k+X]$ eventually.
Since the weight is at most $z/(cX)$, they number
$\gg_C X/(z\sqrt N)$.

Compare odd inputs in this interval with odd inputs in the class
$y_k\bmod q$ using L13794 at the same $p$ as before. We have
$h-p\gg_\epsilon N$ eventually. From the state and count at $p$
test that the path reaches $z$ at $h$ with $i$ prior odd departures
and stays at least $z$ between $p$ and $h$. This includes all the
strict starts above. Each fixed positive $w<z$ can reach $z$ at
most once by nonperiodicity. For sufficiently large $k$ none
could have occurred before $p$, since its duration to $z$ would
exceed $h-p$. Thus $z$ is the all-time minimum. The remaining
$k-t$ steps to $y_k$ have $J_k-J_t$ odd departures and give a
first visit, since $y_k$ cannot repeat.

The events are disjoint over $\ell$ and $z$ because the first
time and the minimum are unique. Their absolute probability
changes therefore sum to $o(1)$. A duration losing more than
half the lower bound at any listed site costs at least
$c_C/(\sqrt N\max z)$ in this sum, for a positive constant.
This gives the stated common exceptional set for any fixed
nonempty list. The class has $2^{f-1}$ odd inputs, all prime
to three eventually. If $q\le X^\delta$ for small enough
absolute $\delta>0$, apply L13897 to the odd starts indexed
by consecutive positive integers with step two. Indeed $p\ge N$
and $2q$ is at most the allowed small power of $X/2$. Its
$O(N^{-2})$ error gives every duration.

## The number of sources with a given minimum bound

Write $a=0.90679804$. Use the occupation and multiplier estimates
of [[theory/g2_divergence/L14043_relative_descent_on_translated_intervals/_index|L14043]]
without corrections. On a segment of distinct states the number
at most $W$ is $O_s(W^s)$ for fixed $a<s<1$. Summing on octaves,
the sum of reciprocals on a segment above or at $V\ge1$ is
$O_s(V^{s-1})$. These bounds are uniform in the duration, so they
apply also on escape. Since
$$
 \frac{F_t(u)}u=\prod_{i<t,\ T^i u\ {\rm odd}}
            \left(1+\frac1{3T^i u}\right),
$$
we have $u\le F_t(u)\le C_s u$ and
$F_t(u)-u\ll_s F_t(u)V^{s-1}$ when all states through the
last departure are distinct and at least $V$. The limit exists
on escape. Fixing one $s$ gives the absolute bound used above.

Now take $F_b(u)=Y\ge V$ under the distinctness and floor
hypotheses. Also allow $Y\le F_b(u)\le Y+Y^a$ when $b=\infty$.
All starts lie in one interval of $W\asymp_s YV^{s-1}$
consecutive integers, rounded up with a large enough constant,
since $Y^a\le YV^{s-1}$. For $n=\lceil A\log W\rceil$
from L14043 with slack $\delta>0$, each witness with $b\ge n$
has
$$
 L_t(u)=3^{J_t(u)}/2^t=T^t u/F_t(u)\ge V/(2Y)
 \qquad (0\le t\le n).
$$
Apply the bound on the sum of the $(1-a)$ powers of the
minimum multiplier. The resulting count is at most
$$
 O_\delta(W^{a+\delta}(Y/V)^{1-a})
       \ll_{s,\delta}Y^{1+\delta}V^{as-1}.
$$
For $b<n$ the exact increments
$F_{t+1}(u)-F_t(u)=(T^t u\bmod2)/(2L_{t+1}(u))$
give $Y-u\le nY/(2V)$. Thus these sources together cost
$O_{s,\delta}(1+Y\log(2Y)/V)$. Choose $s$ close to $a$
and $\delta$ small so $\delta+a(s-a)<\eta$. This proves
the count. If each source is its own minimum, take
$V=\max(1,Y/C_s)$ for a fixed absolute product bound $C_s$.

For the common clocks on escape,
$F_\infty(u)=2^{\ell-k}3^{J_k-j} F_\infty(x)$ by the common
future. The floor in the infinite estimate must persist beyond
the meeting. The finite estimate applies at the meeting with
$Y=2^\ell y_k/3^j$.

## A bound using just the number of even departures

Fix endpoint $y$, duration $b$ and odd count $j$. Let $r=b-j$
and $Q=1+r$. Suppose $T^t u\ge u/D$ through $b$. Write
$$
 2^b y/3^j-u=\sum_{t<b,\ T^t u\ {\rm odd}} 2^t3^{-J_t(u)-1}.
$$
Since $J_t(u)\ge t-r$, the terms from $4r$ onwards total at most
$3^r(2/3)^{4r}=(16/27)^r$. For $u>4QD$ the earlier terms total
at most $u(\exp(4rD/(3u))-1)\le 2rD$ by the product identity
and the chord bound on $[0,1/3]$. Thus two intervals of length
$W=\lceil5QD\rceil$ cover all sources, one starting at one
and the other ending at $\lfloor 2^b y/3^j\rfloor$.

If $1\le D\le Q^C$, then $n=\lceil A\log W\rceil\le b$
for sufficiently large $Q$. The relative descent assertion of
L14043 with exponent $1-\log D/\log W$ gives a count
$O_\delta(W^{a+\delta}D^{1-a})$ on each interval.
Indeed those counted never fall strictly below $u/D$ through
$n$. Taking $\delta<\eta/(1+C)$ proves the claim. Bounded
$Q$ follows from the interval lengths.
