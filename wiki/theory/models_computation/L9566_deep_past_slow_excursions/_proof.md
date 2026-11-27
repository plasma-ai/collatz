---
name: theory/models_computation/L9566_deep_past_slow_excursions/_proof
desc: "Long down-up first-record excursions can have arbitrarily deep actual incoming paths at the same integer root."
tags: []
sources: []
created: 2026-10-28T14:40:00Z
updated: 2026-10-28T14:40:00Z
---

# theory/models_computation/L9566_deep_past_slow_excursions/_proof

***

Put $L=\log_2 3$ and $\alpha=L-1$. Fix a closed interval
$I\subset(0,\alpha)$ with positive length. There are arbitrarily large
$k$ with $\delta=\{\alpha k\}\in I$, since $\alpha$ is irrational
and an irrational rotation visits every interval infinitely often. Set
$e=\lfloor\alpha k\rfloor$ and $m=e+k$.

Choose $\theta>0$ so that $\eta(1+\theta L)<1$, and put
$j=\lfloor\theta m\rfloor$. Choose the unique odd representative
$u$ in $[1,2\cdot3^j)$ satisfying

$$2^m u\equiv2^e-1\pmod{3^j}.$$

The inverse exists because $2$ is a unit modulo $3^j$; adding $3^j$
selects odd parity when necessary. Define

$$r=2^e(2^ku-1),\qquad
s=2^j\frac{r+1}{3^j}-1.$$

The congruence makes $s$ an integer. The successive vertices
$2^{j-i}(r+1)/3^{j-i}-1$, $0\le i\le j$, form an actual all-odd
increasing path from $s$ to $r$. For large $k$, $j\ge2$, hence
$r\equiv8\pmod9$ and $D(r)\ge j$.

From $r$, take its actual $e$ even steps followed by $k$ odd steps.
The endpoint is $f(r)=3^ku-1>r$. The largest proper odd-run vertex is
$2\cdot3^{k-1}u-1$. Since $\delta$ stays in a fixed closed subinterval
of $(0,\alpha)$, for sufficiently large $k$,

$$2^{e+k}-2\cdot3^{k-1}>2^e-1.$$

Multiplication by $u\ge1$ shows that this proper vertex is below $r$.
The initial even vertices are also below $r$. Thus this is the first new
record and $\ell(r)=m$. The combined path cannot repeat, since it later
exceeds its entire earlier maximum.

Finally $u<2\cdot3^j$ gives
$\log_2r<m+1+jL\le m(1+\theta L)+1$. Our choice of $\theta$
therefore gives $m\ge\eta\log_2r$ for sufficiently large $k$, while
$j$ tends to infinity and can exceed $K$. The parameter $u$ is chosen
once for each entire finite path. This is not an orbit argument that
changes its source at successive joins, and it supplies no infinite path.

The [[research/record_depth_duality/escaping_images/record_clocks/excursion_charges|excursion-charge analysis]]
places this counterfamily beside the false gain-only and independent-log
payments. Its exact finite tests retain the source, root and endpoint.
