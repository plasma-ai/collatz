---
name: theory/models_computation/tao_power_rate/L15078_leading_bits_at_a_prescribed_date/_proof
desc: |
  Restart in the intervals with a common prefix. Count
  the pairs after the first low crossing. For larger
  widths order the candidate counts at each site.
tags: []
sources: []
created: 2026-12-25T02:26:41Z
updated: 2026-12-25T02:26:41Z
---

# theory/models_computation/tao_power_rate/L15078_leading_bits_at_a_prescribed_date/_proof

***

For [[theory/models_computation/tao_power_rate/L15078_leading_bits_at_a_prescribed_date/_index|L15078]]
## Tracking the width

Use $H_i=m-i+\theta J_i(x)$ and $M=\max(0,\min_{i\le n}H_i)$.
The affine identity of L14556 gives
$$
 \frac{T^i x}{2^{H_i}}=u+2^{-m}U+
      \sum_{l<i,\ T^lx\text{ odd}}2^{-1-H_{l+1}}.
$$
Use the fair walk coupling of L13790, proof §§1–2, in
$[u2^w,(1+u)2^w)$ at each width $2^w$. The even branch
halves the interval. The odd branch shifts the interval
at height $w-1+\theta$ by $1/2$ and restricts to
$2\bmod3$. The rounding cost is $O(2^{-w})$. For the delay
in L13790 §1, given the starting class modulo three,
a word of length $l$ with $j$ ones selects one class
modulo $3\cdot2^l$. The word law costs $O(2^{l-w})$ to
make fair. The output progression has step $3^{j+1}$
in the translated interval of width $3^j2^{w-l}$.
Dropping the real offset, at most $(3/2)^j$, costs
$O(2^{l-w})$ uniformly in $u$ without changing the
congruence. For $j\ge l/4$ use L13756(a1), (E2) with
$j$ gaps, precision $j$ and one extra trit, retaining
the gap total as in L13790. This removes dependence on
the starting class. Smaller counts have exponentially
small total mass.

The fair height $V_i=m-i+\theta A_i$ uses
a count of independent fair bits. Up to its first passage
at $r/2$ the height error is $O((1+V_i)^{1/4})$, except
on mass $O_L(r^{-L})$ for every $L$.

For any $r\to\infty$ with $r/\sqrt m\to a$, we get
$\Pr(M>r)\to\Pr(Z>a)$. If the walk stops by $n$ both
minima are below $r$ on success for large $r$. Otherwise
they differ before truncation by $O(m^{1/4})$. The fair
endpoint divided by $\sqrt m$ tends to $Z$, and its
excess above the minimum has tail at most $2^{-z}$ at
$z>0$ by reversing the increments and stopping the
martingale $2^{V_i-m}$. This uses the untruncated normal
law, also at $a=0$.

## Ruling out a correct list on narrow paths

Put $h=\beta-\tfrac12\log_2 b$ and $r=h-\sqrt h$.
In each of the $2^b$ input intervals of a fixed leading
word, restart from height $m-b$ at fair cutoff $\sqrt b$.
For interval $i$ numbered from zero the translation ratio
is $2^bu+i$. If already below the cutoff take the empty
prefix. Give this stopped fair prefix to the rule.
It is independent of the desired leading bits.

Given this prefix, before imposing successful coupling,
the restart is uniform in each corresponding interval.
Their uniform mixture agrees up to $O(2^{1-\sqrt b})$
in variation with the uniform law on the union by rounding,
exactly so for the empty prefix. The union has width
$2^w$ with $b\le w\le b+\sqrt b$ and translation ratio $u$.
On success neither path can cross before agreement, since
the height stays within $O((1+v)^{1/4})$ of $b+v$ along
the prefix at local fair height $v$, and the delay
$O(b^{1/16})$ is less than the remaining margin.

Couple to the uniform law on the union and use L13790
again there until fair height $r/2$. With arbitrarily
small exceptional mass the first crossing of $r$ occurs
within $O(\sqrt b)$ steps of $(w-r)/\gamma$ by the
maximal inequality on the first $\lceil 3b/\gamma\rceil$
fair trials and the count bound. Use the affine
identity from the uniform restart on the union with
initial height $w$. Its offset sum through this crossing
is $o(1)$ in probability. Indeed it is
bounded on success by the sum of $2^{-V_i/2}$ through
the fair cutoff since true height is at least half fair
height. The fair walk has bounded expected visits to each
unit interval, so this last sum has mean $O(2^{-r/4})$.

At the crossing the height lies in $(r-1,r]$, so the date
determines the count. The affine formula confines the
site to $O(2^r)$ possibilities. On $M\le r$ the crossing
state and date determine the final pair. For each list
use the original conditional mass bound $s2^{-b}$ given
the fair prefix alone. Summing over the
$O(\sqrt b\,2^r)$ possibilities costs $O(2^{-\sqrt h})$.
Let the exceptional tolerance tend to zero.

## Ordering the counts

First fix $d,s$. Put $R=b+m^{1/3}$, $K=\lceil C m^{1/8}\rceil$
and $W(q)=2^{m-n}3^q$. Up to $o(1)$ mass the fair walk at
cutoff $m^{1/4}$ has not stopped by $n$ on $M>R$.
Use the stage comparison in L13790 at $n-K$ with large
$C$. Retain just survival through that stage and
$W(q)>2^R$. Conditional on the prefix the unrestricted
restart at that stage is uniform. Sum over all prefixes
for an upper bound. A final word $w$ with $j$ ones
requires earlier width $W(q)2^K/3^j\ge2^{R-K}$ and
maps a binary class to one class $c_w\bmod3^j$.
Dropping its shift of size at most $3^j$ loses $O(1)$
points per word. Summed with rounding this costs
$O(2^{2K-R})$.

For $u\le y/W(q)<u+1$ the resulting mass is
$$
 \frac1{W(q)}\sum_{|w|=K}
    \pi_{n-K}(q-j)2^{-K}3^j 1_{y\equiv c_w\bmod3^j}
$$
where $\pi_i$ is fair binomial. The numerator has period
$3^K$ and mean $\pi_n(q)$. Partial periods cost
$O(3^K2^{-R})$ in total by positivity. Discard the tails
$|q-n/2|>\sqrt m\ln m$. Elsewhere the factorial ratios
allow $\pi_n(q)$ in place of $\pi_{n-K}(q-j)$ at relative
cost $o(1)$. The numerator is now $\pi_n(q)$ times a
periodic weight independent of $q$. The total mass tends
to $\Pr(Z>a)$ by the binomial limit. Since this equals
the limiting mass of $M>R$, the upper bound is accurate
in summed absolute error.

For the correct count the affine formula recovers
$U/2^m$ from $y/W(q)-u$ with error $O(n2^{-R})$.
The chance of a wrong leading word is $O(n2^{b-R}+2^{b-m})$.
For each site and count residue, plausible counts increase
by $d$ and weights decrease because
$\pi_n(q+1)<3\pi_n(q)$ on the retained interval.
Discarding positions $y/W(q)<\epsilon$ costs
$O(\epsilon)+o(1)$ by periodic averaging. The others are
separated by at least $2\epsilon/3$ and give different
leading words. The first $s$ counts win. Apart from the
lowest $ds$ grades of total mass $O_{d,s}(m^{-1/2})$ this
requires
$$
       \max(u,(1+u)3^{-ds})\le y/W(q)<1+u.
$$
Average over periods and let $\epsilon$ decrease to zero.
The intermediate strip $r<M\le R$ has vanishing mass by
the two minimum limits.

For bounded $s$ and $d\to\infty$ a single count survives
the truncation at $\epsilon$ at most, since
$(u+1)/\max(u,\epsilon)\le1+1/\epsilon$. If $s\to\infty$
apply the fixed rule for $Y$ alone with $k$ guesses of
$b'=\lceil\beta+\log_2 k\rceil$ bits and list every extension.
This costs $k2^{b-b'}\le s$ guesses. The hypotheses still
hold since $b'\le b$ eventually. Send $k$ to infinity.
These cases suffice by taking subsequences.
