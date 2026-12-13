---
name: theory/models_computation/tao_power_rate/L13827_product_of_meeting_ratios/_proof
desc: |
  Lift each meeting ratio to a difference of logarithms.
  A fixed open gap can be crossed only at finitely many
  ordinary departures, so its left endpoint is attained.
tags: []
sources: []
created: 2026-12-13T08:36:31Z
updated: 2026-12-13T08:48:32Z
---

# theory/models_computation/tao_power_rate/L13827_product_of_meeting_ratios/_proof

[[theory/models_computation/tao_power_rate/L13827_product_of_meeting_ratios/_index|..]]

***

Put $d(x)=\ln(1+1/(3x))$. Use $q(x)$ from
[[theory/models_computation/tao_power_rate/L13826_null_inverse_sections/_proof|L13826]]
and put $f(x)=\ln q(x)$. Thus $-f(x)$ is the sum of
$d$ on the odd path up to first arrival at the least
odd cycle site, or on the whole path for escape. The
closure of all $f$ values is a bounded null set by (2)
there, since the logarithm is Lipschitz on $[\kappa,1]$.

## Logarithms of ratios

Two units are in the same weak component precisely when
their odd paths meet. Indeed having meeting forward paths
is an equivalence relation including every edge, and
one can always continue a meeting to an odd site.

Fix a component. In the absence of a cycle put $V=\{0\}$.
With an odd cycle $C$ put
$$
 p=\ln(2^{h_C}/3^{m_C})=\sum_{z\in C}d(z)>0,\qquad
 V=p\mathbb Z,
$$
by multiplying the odd steps around the cycle. For two
units $x,w$ of the component the set of logarithms in
(1) over all meetings is exactly
$$
                         f(w)-f(x)+V.                         \tag{3}
$$
Indeed $3^n2^{-H_n(x)}x$ equals $S^nx$ times the exponential
of the negative sum of $d$ over the $n$ departures.
At a meeting the endpoint cancels. In the escaping
case the two remaining tails coincide. In the cyclic
case continue the meeting to the least odd cycle site.
Each path has then made some number of complete turns
after its first arrival there. Conversely any difference
of numbers of complete turns is possible.

No two distinct units have the same value of $f$ modulo
$V$. Otherwise (3) gives a ratio one, and valuations
at three and two in (1) give $m=n$ and $H_m(w)=H_n(x)$,
hence $w=x$. The special entry of the list is itself a
meeting with $w=Sx,m=0,n=1$ once the cutoff is removed.
In particular $Sx$ is always a unit.

## The ordinary left endpoints

Let $D$ be the set of $f(x)+v$ over units $x$ of the
component and $v\in V$. Its closure $K$ is null. In the
periodic case the translates of the bounded original
set are locally finite. In the escaping case $\sup D=0$
because the tail sums tend to zero.

Starting at any value $f(x)+v$ in $D$, follow the actual
odd departures with increments $d(z)>0$. This stays in
$D$ since the next value is a lift of $f(Sz)$, including
at departure from the least odd cycle site when one adds
a period. On escape the values increase to zero. In the
periodic case they increase without bound.

Take any complementary gap $(a,b)$ of $K$ within its
closed convex hull. On escape $b<0$ since there are
points of $D$ strictly below zero arbitrarily close
to zero. Choose points of $D$ at or below $a$ tending
to $a$ from the left, allowing equality.
These exist since $a\in K$ and $(a,b)$ is empty of
points of $D$. Follow each path until it crosses the
gap, which happens in finite time by the description
of the increasing paths. At the crossing,
$d(z)\ge b-a$ leaves just
finitely many possible units $z$. Their lifts in a
bounded interval are also finite. The values immediately
before the crossings lie between the chosen points and
$a$, so one equals $a$. This proves $a\in D$.

Now $\ln R_N(x)$ decreases to the infimum of positive
differences from $f(x)$ to points of $D$, by (3).
This infimum is positive exactly at a left gap endpoint
and then equals the length of the gap. Distinct units
give distinct points modulo $V$. Thus summing the limits
over units of one component counts each gap once, up to
translation by $V$. On escape the sum equals $-\inf D$
by nullity of $K$. With a cycle it equals $p$, as seen
by taking a period interval with endpoints in $D$.
This also covers a single value modulo $p$.

## Finiteness and the criterion

The escaping sums are summable over components by
[[theory/models_computation/tao_power_rate/L13826_null_inverse_sections/_index|L13826 (2)]].
For a cycle with least odd member $o$ its period is
$d(o)-f(So)$. The second terms are summable by the
same result. Each $o$ is its own first tilted minimum
since all future heights are at least $o$. Thus the
first terms are summable by (6) in the proof of L13826.

For fixed $A$ take the inner limit in a finite product.
Then increase $A$ in the resulting sum of nonnegative
logarithms. The component sums just proved give (2).
The cycle at one contributes $4/3$. Every other
component has a unit, for example the image of any
odd member, and contributes strictly more than one.
This proves the criterion.
