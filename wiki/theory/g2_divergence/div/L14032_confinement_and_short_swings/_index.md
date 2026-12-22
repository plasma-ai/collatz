---
name: theory/g2_divergence/div/L14032_confinement_and_short_swings
desc: |
  Count positive starts confined over a fraction of their bit length.
  The same rate bounds exceptional visits lacking many short rises
  or falls by a prescribed factor in any translate.
tags: []
sources: []
id: L14032
statement: |
  Let T(2u)=u, T(2u+1)=3u+2 on positive integers. For C>=3 put
  B=log_3 C. Binary words of length k whose prefix sums J_i-i log_3 2
  (including zero, J_i the number of ones) have span at most B
  number 2^(k gamma(B)+o(k)), with gamma continuous and less than
  one. If B=1+b with 0<=b<=log_3 2, gamma(B) equals
  b + max(0,b+log_3 2-1) * log_2(3/4). For fixed C>3 and
  0<a<=1, the number of x<=X with maximum at most C times minimum
  through ceil(a(1+floor(log_2 x))) steps is X^(1-a+a gamma(B)+o(1)).
  For each gamma(B)<s<1 there exist positive integers D,Q and c>0.
  In any interval I of X>=2 consecutive positive integers put
  K=ceil(log_2 X), n=DK. Count disjoint blocks of 1 to Q steps
  whose final state exceeds C times the initial state (rises)
  or is less than 1/C times it (falls). The distinct n-step images
  of starts in I with fewer than cK rises number O_{C,s}(X^s).
  Endpoints in I admitting a positive n-step history with fewer
  than cK falls number O_{C,s}(X^s). On any distinct segment all
  but O_{C,s}(X^s) visits to I have cK such falls before and cK
  such rises after the visit within n steps. In particular on
  an escape bounded by O((1+i)^beta), for (beta,C)=(3/2,39/4)
  or (6/5,41), all but o(N) dates i<N have both kinds of blocks
  in the next O(log N) steps, at least a constant times log N of
  each kind.
  [map: shortcut]
status: proved
tier: 0
depends_on: []
created: 2026-12-17T05:37:49Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/div/L14032_confinement_and_short_swings

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L14032_confinement_and_short_swings/_proof|_proof]]: Irrational rotation gives a uniform rate for paths in a strip.
Two final parity choices give the lower count at full bit length.
For directed changes, count words by the decrease of their running
minima and contract the interval of possible values in the remaining
case.

[[theory/g2_divergence/div/L14032_confinement_and_short_swings/evidence/_index|evidence/]]: Enclose four strip rates by rational path counts at depths 59
and 60 and outward bounds for two logarithms on each phase cell.

***

Write $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Put
$p=\log_3 2$, $B=\log_3 C$, $C\ge3$. In a binary word let $J_i$
count the ones before date $i$. The number of words of length
$k$ for which the maximum minus the minimum of $J_i-ip$ over
$0\le i\le k$ is at most $B$ is
$$
 2^{k\gamma(B)+o(k)}.
$$
The function $\gamma$ is continuous, nondecreasing and strictly
less than one at finite widths. For $0\le b\le p$,
$$
 \gamma(1+b)=b+\max(0,b+p-1)\log_2(3/4).
$$

**Confinement.** Fix $C>3$ and $0<a\le1$. For a positive start $x$
put $n(x)=\lceil a(1+\lfloor\log_2 x\rfloor)\rceil$. Then
$$
 \#\{1\le x\le X:\max_{0\le i\le n(x)}T^i x
 \le C\min_{0\le i\le n(x)}T^i x\}
 = X^{1-a+a\gamma(B)+o(1)} .
$$
For the full bit length and $C=4$ the exponent is $\log_3(4/3)$.

**Directed changes.** Fix $C\ge3$ and $\gamma(B)<s<1$. There are positive
integers $D,Q$ and a real $c>0$ with the following properties.
Take any interval $I$ of $X\ge2$ consecutive positive integers,
$K=\lceil\log_2 X\rceil$ and $n=DK$. A rise ends above $C$ times
its starting state. A fall ends below $1/C$ times its starting
state. Count disjoint step intervals of lengths $1$ through $Q$.

* Starts in $I$ with fewer than $cK$ such rises in the next $n$
  steps give $O_{C,s}(X^s)$ distinct images at date $n$.
* There are $O_{C,s}(X^s)$ endpoints in $I$ admitting at least one
  positive $n$-step history with fewer than $cK$ such falls.
* On a segment of distinct states, all but $O_{C,s}(X^s)$ visits
  to $I$ have at least $cK$ such falls in the preceding $n$ steps
  and at least $cK$ such rises in the next $n$. Count incomplete
  windows as failures. For an $n$-step window on the same distinct
  segment with both endpoints in $I$, apply the two tests at opposite ends to get both signs
  inside the window with the same order of exceptions.

On a fixed escape $x_i=O((1+i)^\beta)$ with $\beta\gamma(B)<1$,
all but $o(N)$ dates $i<N$ have at least a constant times $\log N$
disjoint changes of **each** sign in the next $O(\log N)$ steps.
This includes $(\beta,C)=(3/2,39/4)$ and $(6/5,41)$ by the
[[theory/g2_divergence/div/L14032_confinement_and_short_swings/evidence/_index|integer enclosures]].
No one fall need land below the original integer.

The [[theory/g2_divergence/div/L14032_confinement_and_short_swings/_proof|proof]] compares the small widths with
[[theory/g0_cycles/L2444_raw_strip_entropy/_index|L2444]]
and extends the factor three tests of
[[theory/g2_divergence/div/L13911_short_falls_and_rises_in_translates/_index|L13911]].

## Roadmap

The exceptional-set estimates leave individual starts undecided.
