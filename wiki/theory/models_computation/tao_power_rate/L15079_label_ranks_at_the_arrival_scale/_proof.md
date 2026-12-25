---
name: theory/models_computation/tao_power_rate/L15079_label_ranks_at_the_arrival_scale/_proof
desc: |
  Compare the log mass to the least log width.
  On paths crossing a fixed cutoff use the dates of
  passage and the possible restarts.
tags: []
sources: []
created: 2026-12-25T02:26:41Z
updated: 2026-12-25T02:26:41Z
---

# theory/models_computation/tao_power_rate/L15079_label_ranks_at_the_arrival_scale/_proof

***

For [[theory/models_computation/tao_power_rate/L15079_label_ranks_at_the_arrival_scale/_index|L15079]]
## Information

Let $M$ be the positive part of the least log width
from L15078. On $M\le j$ the first crossing of $j$
restricts $F$ to $O((n+1)(2^j+n))$ labels. Each date
fixes the count. The affine sum confines the site to
an interval of length $2^j+n$ and its continuation is
deterministic. On $M>j$ any one label confines $U/2^m$
to at most $n+1$ intervals of length $n2^{-j}$ by the
same identity, allowing all final counts.

On $j<M\le j+1$ the labels of mass below $2^{-j-z}$
contribute $O((1+m)^2 2^{-z})$ by the first bound.
At most $2^{j+1-z}$ labels have mass above $2^{z-j-1}$.
Use the second bound with one rounding unit per endpoint.
Sum over $0\le j<m$, including the first bound at $M=0$.
Thus for $z\ge0$
$$
        \Pr(|-\log_2 p_F(F)-M|>z+1)\ll(1+m)^4 2^{-z}.
$$
At cutoff $m^{1/4}$ in L15078, $M$ is within $O(m^{1/4})$
of the positive part of the fair minimum off probability
smaller than any inverse power. The fair endpoint has the
normal limit with all moments by binomial tails, and its
excess over the minimum has an exponential tail. This proves
the information law.

If $v$ exceeds the proposed limit, labels of information
at most $v\sqrt m$ suffice, with at most $2^{v\sqrt m}$
labels. If $0<v<w$ are below it, that number carries at
most $\Pr(-\log_2 p_F(F)\le w\sqrt m)+2^{(v-w)\sqrt m}$,
too little. Nonnegativity handles zero exponent.

## Inside the atom

Restart at fixed large $R$ as in L15078. Fair passage
up to $n$ has limiting mass $\omega$ by the reversed
minimum comparison. Up to arbitrarily small error it
uses $O(\sqrt m)$ dates by the same comparison at
$n\pm C\sqrt m$ for large $C$. Each date has mass
$O(1/\sqrt m)$ since the passage strip determines one
fair count, and passage needs at least $m-R$ steps.
Discard the fixed delay just before $n$ and the coupling
failures.

For bounded $u$ the restart site is in a fixed finite set.
Given the fair prefix it escapes with probability
$e+o_{R\to\infty}(1)$ by subtracting the two counts given
by L13778 at the ends of the restart interval. This
difference is uniform for bounded ratios. Thus the
early restarts use $O_R(\sqrt m)$ labels, and their cyclic
part of mass approaching $(1-e)\omega$ uses $O_R(1)$
sites. Except on coupling errors, passage by $n$ forces
$M\le R+O(R^{1/4})$. Since $\Pr(M>m^{1/3})\to1-\omega$
by L15078, the mass with later passage and $M\le m^{1/3}$
vanishes in the successive limits in $m,R$.
The paths on $M>m^{1/3}$ give negligible mass to any $O(\sqrt m)$ labels
by the interval bound.

At a fixed escaping restart a given site occurs at most
once. At any fixed restart a given pair occurs at only
$O_R(1)$ passage dates. Indeed if the dates differ by $d>0$,
a return of length $d$ occurs with some $j$ odd moves,
which must equal the difference of fair prefix counts.
Thus $|d-\theta j|<1$ from the passage strip. On a given
cycle $d-\theta j$ is a multiple of a fixed positive
number by the affine formula, so $d$ is bounded. Each pair
and each escaping site therefore accounts for at most
$O_R(1/\sqrt m)$ of the successful restart mass. Taking
$R$ large enough for each strict margin proves the orders.

The best list of size $s$ for all input bits given $F$
has exact success $\sum_y\min\{p_F(y),s2^{-m}\}$. For the
pair with bounded $u$, the bound above applies on the
successful early restarts. On $M>m^{1/3}$ the interval bound is smaller.
Taking $s=\lceil C2^m/\sqrt m\rceil$ with sufficiently
large $C$ retains both contributions.
