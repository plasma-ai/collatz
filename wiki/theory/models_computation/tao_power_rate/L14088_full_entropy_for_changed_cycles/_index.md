---
name: theory/models_computation/tao_power_rate/L14088_full_entropy_for_changed_cycles
desc: |
  At half the input length the largest possible number
  of cycle minima has the parity entropy exponent, even
  with changes at every departure.
tags: []
sources: []
id: L14088
statement: |
  Write theta=log_2 3 and H=H_2(1/theta). For positive
  shortcut T let F=pi T with pi a permutation of the
  positive integers and pi(x)/x tending to one. Suppose
  every equal-date meeting test for x,y agrees between
  F and T through (log_2 max(x,y))/2-C for fixed C.
  At most X^(H+o(1)) starts through X never fall below
  themselves under F. For any nonnegative f(L)=o(L)
  and any fixed initial interval one involution pi
  fixing that interval and preserving residues modulo
  three gives agreement through L/2+f(L) for all large
  L=log_2 max(x,y), with X^(H+o(1)) distinct cycles
  entirely through X changed at every departure.
  [map: shortcut T and modified positive maps]
status: proved
tier: 0
depends_on: []
created: 2026-12-17T23:07:39Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14088_full_entropy_for_changed_cycles

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14088_full_entropy_for_changed_cycles/_proof|_proof]]: Read ordinary parity words at forward minima.
Close many words into cycles using a short circular past
and disjoint inverse trees.

***

**Even the correct equal-date meeting tests through half
the binary length allow the full parity entropy exponent
for cycle minima of a modified rule.**

## Upper bound

Use the positive shortcut $T(2x)=x$, $T(2x+1)=3x+2$.
Write $\theta=\log_2 3$, $\alpha=1/\theta$ and
$H=H_2(\alpha)$ with $H_2$ the binary entropy in bits.
Let $\pi$ be a permutation of the positive integers with
$\pi(x)/x\to1$, and $F=\pi\circ T$.
For positive inputs $x,y$ put $L=\log_2\max(x,y)$.
Assume for some fixed $C$ that
$$
     F^t x=F^t y\quad\Longleftrightarrow\quad T^t x=T^t y       \tag{1}
$$
for all pairs and all integers $0\le t\le L/2-C$.
Then
$$
 \#\{m\le X:F^i m\ge m\text{ for every integer }i\ge0\}
                    \le X^{H+o(1)}.                            \tag{2}
$$

## Attainment

Fix any positive integer $V$ and any nonnegative real function
$f(L)=o(L)$ at infinity. One involution $\pi$ as above fixes
$[1,V]$, preserves residues modulo three, and satisfies (1)
through $L/2$ for all pairs and through $L/2+f(L)$ for all
sufficiently large $L$. For this one rule,
$$
 \#\{\text{cycles of }F\text{ contained in }[1,X]
       \text{ with }Fv\ne Tv\text{ at every site }v\}
                 = X^{H+o(1)}.                                 \tag{3}
$$
Count a cycle once, irrespective of starting point. This holds
as $X$ tends to infinity through all cutoffs. In particular (2)
is sharp also for the count of all cycle minima. The two parent
counts by parity at each output agree with those of $T$.

## Roadmap

The earlier fixed-depth construction of Plasma AI can create an
additional cycle for each fixed comparison depth. Here one rule
has many cycles at growing depths. The argument adapts the
short-past construction and the inverse-fiber comparison of
Plasma AI to a circular word, with a packing estimate for
simultaneous cycles. The proof below includes both comparisons.
The permutation can change both branches. No new cycle for the
ordinary shortcut is asserted.
