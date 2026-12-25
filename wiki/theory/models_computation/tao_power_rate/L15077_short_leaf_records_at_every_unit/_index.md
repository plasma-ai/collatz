---
name: theory/models_computation/tao_power_rate/L15077_short_leaf_records_at_every_unit
desc: |
  A specified word and leaf residue have a uniform
  relative estimate. A central total replaces independent
  trials by draws without replacement and a correction.
tags: []
sources: []
id: L15077
statement: |
  Under the signed input in L15075 use L15054 at p=1/4.
  At every ternary unit the relative error per record from
  the product law is O(exp(-c ln^2(K+2))) for l+b up to
  eta ln^2(K+2). At fixed j, abs(j-pH)<=eta sqrt(H) ln(H+2),
  the variation formula of L15054 holds uniformly for
  l+b<=eta ln^2(H+2), with the polynomial of L15076
  through degree four evaluated at j/H in place of f.
  One parity in a fixed central window needs a correction
  of order 1/H for one of the roots 1 and 2. Here eta,c
  are positive absolute constants. [map: shortcut and ordinary]
status: proved
tier: 0
depends_on: [L15052, L15054, L15075, L15076]
created: 2026-12-25T01:52:17Z
updated: 2026-12-25T01:52:17Z
---

# theory/models_computation/tao_power_rate/L15077_short_leaf_records_at_every_unit

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15077_short_leaf_records_at_every_unit/_proof|_proof]]: Pull back the leaf test. Recenter the products at
the observed proportion and compare two nearby layers.

***

**Fixing the root at one does not require averaging over
nearby roots. The length of the record is restricted.**

## Statement

Assume the signed input in L15075. Take the clocks, full
and pruned counts of L15052 with $p=1/4$, $q=1-p$.
Write $E(K)=\exp(-c\ln^2(K+2))$ with $c>0$ small enough.
For $a=0$ give every path equal weight. For $a=1$ give a
path with $j$ odd moves weight $(4/3)^j$. Use the record of
[[theory/models_computation/tao_power_rate/L15054_the_digits_and_parities_nearest_the_leaf/_index|L15054]].
It comprises $\ell$ forward shortcut parities starting at
the leaf and the leaf modulo $3^b$. Let $\nu_b$ be uniform
on all residues, restricted in the pruned case to units
when $b>0$. For $b=0$ use one label.

For some absolute $\eta>0$ and $\ell+b\le\eta\ln^2(K+2)$
the probability of each admissible record with $r$ ones
and residue $u$ is
$$
           p^r q^{\ell-r}\nu_b(u)(1+O(E(K))).
$$
Now condition on an exact count with
$|j-pH|\le\eta\sqrt H\ln(H+2)$ and
$\ell+b\le\eta\ln^2(H+2)$. All these layers occur for
large $H$. Let $x=j/H$, let $Q_y$ be the conditional law
at root $y$ and let $Q$ use $\ell$ draws without replacement
from $j$ ones and $H-j$ zeros, independently of $\nu_b$.
Then
$$
 d_{\rm TV}(Q_y,Q)=
 \frac{|P_y'(x)|}{2P_y(x)}\frac{\mathbb E_Q|r-\ell x|}{H-\ell}
                   +O((1+\ell)/H^2),
 \qquad
 P_y(x)=\sum_{d=0}^4 F_d(y)(x-p)^d/d!
$$
using [[theory/models_computation/tao_power_rate/L15076_uniform_derivatives_at_one_quarter/_index|L15076]].
These estimates are uniform in all units $y\in\mathbb Z_3$.

## Standing

[[../library/bobcik_2026_uniform_exact_depth_limits/limits|Bobčík]]
couples cumulative counts at each prescribed central total.
Here we estimate the probability of a specified ordered
word together with the leaf residue. L15054 permits longer
observations outside an exceptional set of roots.

## How to verify

See `ph_every_leaf` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.
The central expansion uses the finite polynomial $P_y$.
It does not assume a uniform estimate for nearby biases.

## Roadmap

For one bit with $|j-pH|\le C\sqrt H$ the distance is
$|pq F_1(y)/F_0(y)|/H+O_C(H^{-3/2})$. At least one of
the roots $1,2$ gives a positive coefficient.
