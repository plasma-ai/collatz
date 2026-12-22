---
name: theory/models_computation/tao_power_rate/L14086_exact_windows_for_preserving_mergers
desc: |
  A sparse change preserves equal-date meetings and both
  parity histories up to an exact cutoff while giving
  escape positive density.
tags: []
sources: []
id: L14086
statement: |
  For any fixed cutoff and fixed ternary precision there is
  a map F on positive integers agreeing with shortcut T through
  the cutoff and except on O(X^0.23) starts through X. Each
  output keeps both parent counts by parity. Escape under F
  has positive natural density. Put L=log_2 max(x,y).
  For large L the equality tests at each common date j agree
  through (L-3 log_2 L)/(1+log_2 3). On meeting by this deadline
  both paths keep all parities and prescribed trits and incur
  relative error O(1/L^2) throughout. The logarithmic correction
  is sharp for this example. For any fixed map differing from T
  on O(X^(1-eta)) inputs, eta>0, the moving-power profile of
  L14084 (2) holds with the modified escape density.
  [map: shortcut T and modified positive maps]
status: proved
tier: 0
depends_on: [L13814, L13817, L14084]
created: 2026-12-17T22:48:32Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14086_exact_windows_for_preserving_mergers

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14086_exact_windows_for_preserving_mergers/_proof|_proof]]: Exchange two inverse trees and locate the largest
input in a failed test. Stop both maps at their first common
visit to a sparse set.

***

**A modified rule can agree on all equal-date meetings in a
growing range and still send a positive fraction of starts
to infinity.**

## Meeting range

Write $T(2x)=x$, $T(2x+1)=3x+2$, $\theta=\log_2 3$.
Fix positive integers $V,D$. There is a map $F$ from the positive
integers to themselves with the following properties.

* $F=T$ through $V$. For each output, the numbers of even and
  odd parents separately are the same for $F$ and $T$.
* There are $O((X/(\log X)^3)^{23/100})$ changed inputs through $X$. For every
  $x$, $Fx\equiv Tx\bmod 3^D$. As $x\to\infty$,
  $Fx/Tx=1+O((\log x)^{-3})$.
* The set of inputs escaping to infinity under $F$ has positive
  natural density.

For every sufficiently large integer $j$ the proof gives the
exact largest $B_j=\max(x,y)$ of any pair on which
$$
             F^j x=F^j y\quad\Longleftrightarrow\quad T^j x=T^j y        \tag{1}
$$
fails. It satisfies
$$
            \log_2 B_j=(1+\theta)j+3\log_2 j+O(1).
$$
Write $L=\log_2\max(x,y)$. For large $L$, (1) holds at every
integer date from zero through
$$
          H=\left\lfloor\frac{L-3\log_2 L}{1+\theta}\right\rfloor.       \tag{2}
$$
No smaller coefficient than three works here, even with a fixed
additive allowance in the numerator. If the pair meets at equal
dates by $H$ under either map, then for $w=x,y$ and $0\le k\le H$,
$$
 F^k w\equiv T^k w\bmod 2^{H-k+1}3^D,\qquad
 \left|\frac{F^kw}{T^kw}-1\right|\ll k/L^3 .                            \tag{3}
$$
Taking $x=y$ gives (3) for a single trajectory.

## Endpoint powers

More generally, let $G$ be any fixed positive integer map differing
from $T$ at $O(X^{1-\eta})$ inputs through $X$ for some $\eta>0$.
Its escape set has a natural density $\xi_G$. Use the harmonic sample,
$N,R,z,g,\phi,\Phi$ of
[[theory/models_computation/tao_power_rate/L14084_endpoint_information_and_moving_powers/_index|L14084]].
Put $S_t^G(q)=\sum_y\Pr(G^t X=y)^q$. Uniformly in integer $t\ge0$,
as $\delta\downarrow0$ with $R\delta\to\infty$,
$$
 S_t^G(1+\delta)=\Phi(z)[1-\xi_G(1-R^{-\delta})]
 +\frac{\phi(z)}{R\delta g\ln2}
 +o\left(\min(1,\delta\ln R)+\frac1{R\delta}\right).                    \tag{4}
$$
In particular the three powers in L14084 (1) give a strictly
positive limit for $F$. There is no bound here forcing the limit
for $T$ to vanish.

## Comparison

The fixed-depth construction of Plasma AI already keeps parity
histories and allows relative errors tending to zero. Here the
window grows with input size. Formula (3) controls both paths even
when only the larger input sets that window. Sharpness in (2)
concerns this particular construction. The modified rule has no
requirement to keep the halving branch unchanged.

## Roadmap

The construction concerns modified maps. The escape question
for the shortcut map itself remains open.
