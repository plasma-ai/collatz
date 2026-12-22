---
name: theory/g2_divergence/L14057_product_at_the_shortcut_clock
desc: |
  A product of ratios of integers counts cycles and
  escaping components. Integrating over an interval of
  starting costs gives the same constant.
tags: []
sources: []
id: L14057
statement: |
  Use the shortcut T on positive integers with J_n counting
  odd departures. Set d_n(y,t)=min 3^J_n(v) (v+t) over
  T^n v=y. For 0<=t<=1/2 let S_t be the set of v attaining
  this minimum at T^n v for every n, with ties going to
  the smallest v. Write P_n for the product of
  2 d_(n-1)(y,0)/d_n(y,0) over 1<=y<=3^n. It converges
  to a finite P. Each cycle contributes a factor 2^p/3^j
  to P, with period p and j odd sites. Each escaping
  component contributes the supremum over all its starts
  v of the product of 1+1/(3x) over odd departures x of v.
  These factors give P exactly. Its natural logarithm is
  the integral from 1/4 to 1/2 of sum_(v in S_t) 1/(v+t).
  P=4/3 iff every start reaches one, also equivalent to
  sum_(v in S_(1/3)) 1/(3v+1)<=11/28.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-17T13:14:21Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14057_product_at_the_shortcut_clock

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14057_product_at_the_shortcut_clock/_proof|_proof]]: Assign a decreasing charge to each start. A binary
count bounds the tails. Compare two initial shifts
to integrate over the permanent choices.

***

## A product over one ternary period

Take $T(2x)=x$, $T(2x+1)=3x+2$ on the positive integers.
Let $J_n(v)$ count odd departures in the first $n$ steps.
For $t\ge0$ form the minima
$$
 d_n(y,t)=\min_{T^n v=y}3^{J_n(v)}(v+t).
$$
Compute them by $d_0(y,t)=y+t$ and
$$
 d_{n+1}(y,t)=
 \begin{cases}
  \min\{d_n(2y,t),3d_n((2y-1)/3,t)\}&y\equiv2\bmod3,\\
  d_n(2y,t)&\text{otherwise}.
 \end{cases}
$$
Write $d_n(y)=d_n(y,0)$. Then the rational products
$$
                P_n=\prod_{1\le y\le3^n}
                          \frac{2d_{n-1}(y)}{d_n(y)}
                               \quad(n\ge1)
$$
converge to a finite limit $P$. Every factor is at least
one. The first two together equal $4/3$ at every depth.

A component consists of starts whose forward orbits
intersect, allowing different dates. Write $C$ for a
cycle of period $p_C$ with $j_C$ odd sites, $E$ for an
escaping component and $f(v)=[v\text{ odd}]\ln(1+1/(3v))$.
Then
$$
       P=\prod_C\frac{2^{p_C}}{3^{j_C}}
          \prod_E \sup_{v\in E}
                   \exp\left(\sum_{i\ge0}f(T^i v)\right).     \tag{1}
$$
Both products have finite logarithm. This uses every
shortcut and every source. For a related product at
odd returns with sources prime to three see
[[theory/models_computation/tao_power_rate/L13830_product_on_one_ternary_period/_index|L13830]].

## Shifting the starting cost

Break ties in the minima toward the smallest start.
Let $S_t$ consist of starts $v$ selected at their own
terminals $T^n v$ for every $n$. Then
$$
              \ln P=\int_{1/4}^{1/2}
                        \sum_{v\in S_t}\frac{1}{v+t}\,dt .    \tag{2}
$$
At $t=1/3$ there are no ties. The following are equivalent.

* Every positive integer reaches one.
* $P=4/3$.
* $\sum_{v\in S_{1/3}}1/(3v+1)\le11/28$.

## Roadmap

The upper bounds on the two expressions remain open.
