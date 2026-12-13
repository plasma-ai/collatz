---
name: theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_proof
desc: |
  Group the sources by odd level. Every level has
  a unique permanent maximizer. Consecutive level
  minima give the stabilized ratios.
tags: []
sources: []
created: 2026-12-13T09:25:46Z
updated: 2026-12-13T09:25:46Z
---

# theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_proof

[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_index|..]]

***

## Finite comparisons

At $v\in X$ the unit predecessors are exactly
$z=(2^g v-1)/3$ with $g\ge1$ and
$2^g v\equiv4,7\bmod9$. The first admissible gaps on
$1,2,4,5,7,8\bmod9$ are $2,1,2,3,4,1$ respectively.
No such predecessor is one since $S1=1$.
The reward of a path is the product of $1+1/(3z)$
over its odd departures $z$, by multiplication of the
steps. The same path has offset $v-3^nx2^{-H_n(x)}$.
Larger rewards mean larger offsets at fixed $v$.

The greatest offset $M_n(v)=v(1-1/F_n(v))$ satisfies
$M_0(v)=0$ and
$$
 M_k(v)=\max_{g}\ 2^{-g}(1+3M_{k-1}(z))\qquad (k\ge1).         \tag{3}
$$
Indeed composing with the last edge gives the expression
inside the maximum. All offsets are at most $(3/2)^k-1$
by induction. Thus $1+3M_{k-1}(z)<2^k$, since the upper
bound $3(3/2)^{k-1}-2$ starts at one and goes from $u$
to $3u/2+1$. For the first step $5/2<4$, and thereafter
$3\cdot2^k/2+1\le2^{k+1}$. A choice $g\ge k+4$ gives
less than $1/16$, while a gap through four gives at least
$1/16$. This proves finite attainment recursively. Equal
rewards force equal $x2^{-H_n(x)}$, hence equal durations
and equal sources by oddness.

Prepending a predecessor gives $R_n(v)>1$. If $z$ is the
last predecessor on the optimum for $F_{n+2}(v)$, comparison
with the best shorter path using that edge gives
$R_{n+1}(v)\le R_n(z)$. If $x$ maximizes $F_{n+1}(v)$,
using its suffix for $F_n(v)$ gives
$$
                    R_n(v)\le1+1/(3x).                       \tag{4}
$$
For $R_n(v)\ge t>1$ only $x\le1/(3(t-1))$ need be tried,
each giving one candidate $v=S^{n+1}x$. Taking for example
$t=R_n(5)$ proves the assertion about computing $m_n$.
The last predecessor comparison proves monotonicity.

## Two labels for each source

In a component missing one take a reference path $r_j$,
$j\in\mathbb Z$, with $Sr_j=r_{j+1}$ in $X$. On a cycle
use just the periodic path. On escape extend any unit
path backwards by the predecessor rule. Write $h(r_0)=0$
and let the shortcut label on the reference path increase
by $g$ on each edge, keeping the index as part of the
label even on a repeated site.

A unit $x$ has level $j$ if $S^k x=r_{j+k}$ for some
$k\ge0$. Every unit has a level because paths meet within
a component. The level is unique on escape and unique
modulo the least odd period $p$ on a cycle. Keep every
lift in the latter case. At level $j$ put
$$
 h=h(r_{j+k})-H_k(x),\qquad Q(x)=2^h x/3^j .
$$
Continuing the meeting gives the same $h$. A forward edge
adds $(1,g(x))$ to $(j,h)$ and multiplies $Q$ by
$1+1/(3x)$. The two valuations recover $j,h$ from $Q$,
so a phase $Q$ determines the lifted unit. In a cycle
component shifting $j$ by $p$ multiplies $Q$ by
$2^s/3^p>1$, with $s$ shortcuts in one period.

We use a uniform bound on the logarithm of the reward
from departures above $Y$ on a segment of distinct
sites. It tends to zero as $Y\to\infty$. To see this,
put $l=\lfloor\log_2 V\rfloor$. Among starts through $V$
the number of different images at shortcut date $l$ is
$O(V^{1-\eta})$ for some $\eta>0$. Each parity word
uses one class modulo $2^l$, since lifting a start by
$2^i$ preserves the first $i$ parities and changes
the image at date $i$ by a power of three, which is
odd. Thus more than $3l/5$ odd steps cost
$O(Ve^{-c l})$ starts by the binomial tail for some
$c>0$. The other outputs are at most
$3^{3l/5}(V2^{-l}+1)$ by the affine formula.
Here $3^{3/5}<2$. On a distinct shortcut segment the
images of all but the last $l$ positions are distinct.
Therefore at most $O(V^{1-\eta})$ positions are through
$V$, decreasing $\eta$ if necessary. Sum over dyadic
shells using $\ln(1+1/(3x))\le1/(3x)$.
A path up to first entry on a cycle has distinct shortcut
sites before that entry, as does a whole escaping path.

## Attainment on each level

Put $B_j=\inf Q(x)$ on level $j$. On escape $Q$ tends
along every forward orbit to the same positive finite
limit $L$ by meeting and the uniform bound. Also
$Q(x)\to L$ uniformly on level $j$ as $j\to+\infty$,
since all subsequent levels then avoid any prescribed
finite set. On escape every $Q$ is at least a fixed
positive multiple of $L$. In the periodic case the first
odd cycle site reached from level $j$ has phase at least
$Q(r_j)$, and the reward up to it is uniformly bounded.
Thus in either case $B_j>0$.

Taking predecessors gives $B_j\le B_{j+1}$. A strict
increase forces attainment at $j$. Otherwise a minimizing
sequence goes to infinity in ordinary value and its
images have phases tending to $B_j$. There is a strict
increase at or after each level, since on escape
$B_j<L$ and $B_i\to L$ as $i\to+\infty$, and on a
cycle $B_{j+p}=(2^s/3^p)B_j$. Attainment at one level
gives strict increase from the preceding level by taking
a predecessor. Backwards induction proves strict increase
and attainment throughout. Write $x_j$ for the unique
minimizer.

A source on level $j$ maximizes the reward at every
depth at its own terminal precisely when it is $x_j$.
Indeed every competitor at equal depth is on that level,
and the reward is the terminal phase divided by the
source phase. Conversely $x_j$ eventually meets the given
source at equal depth. Any loss persists after following
a common suffix. A source reaching one eventually ceases
to qualify since the terminal must be in $X$.

## The stable entries

For each $j$, the paths starting at $Sx_j$ and $x_{j+1}$
meet at equal depth. Hence for all sufficiently large $n$
$$
          R_n(S^{n+1}x_j)=B_{j+1}/B_j>1.                      \tag{5}
$$
Use all levels on escape and one period on each cycle.
Distinct selected levels give distinct terminals at any
common depth, since meeting at equal depth identifies the
level up to a period. For each $t>1$, (4) leaves only a
fixed finite set of possible longer sources. Each either
ceases permanently to qualify or gives (5) eventually.
Also (4) bounds the sources of every entry of (5) at
least $t$. Thus $A$ consists of precisely these level
ratios with their indicated multiplicities.

The ratios telescope over a period to $2^s/3^p$, and
on escape to $L/\inf_j B_j$. The latter is the supremum
of the infinite rewards over the units of the component.
Apply [[theory/models_computation/tao_power_rate/L13827_product_of_meeting_ratios/_index|L13827 (2)]]
and omit the factor $4/3$ at one. This proves (2).

If every orbit reaches one, all stable restrictions are
empty, so $m_n\to1$. Any other component supplies a
ratio in (5), and stabilization at that threshold makes
$m_n$ eventually constant above one. Since $m_n>1$ is
nonincreasing this proves the strict drop criterion.
The sets of maximizing sources at their own terminals
are nonempty and decreasing. Their intersection is
exactly the set of permanent sources described above,
so their minima tend to infinity exactly in the absence
of any other component.
