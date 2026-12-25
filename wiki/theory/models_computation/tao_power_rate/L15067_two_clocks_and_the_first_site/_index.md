---
name: theory/models_computation/tao_power_rate/L15067_two_clocks_and_the_first_site
desc: |
  The first date and the odd count have a joint local law
  retaining the exact entry site, even as the number of
  possible sites grows.
tags: []
sources: []
id: L15067
statement: |
  For T(2x)=x,T(2x+1)=3x+2 and x uniform through X,
  let t,j,Y be first time, odd count and site of entry
  in F, either a fixed finite set meeting the positive
  integers prime to 3 (condition on entry), or [1,R]
  with R growing (omit misses). Put R=max F and
  v=log2(X/R) tending to infinity. The sum over y,n,h
  of absolute errors in approximating the mass at y,n,h
  by p_y theta/sqrt(v) f_y((n-v/gamma)/sqrt(v),
  n-theta h-v) tends to zero with p_y,f_y as below.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14158, L14159]
created: 2026-12-25T00:57:48Z
updated: 2026-12-25T00:57:48Z
---

# theory/models_computation/tao_power_rate/L15067_two_clocks_and_the_first_site

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15067_two_clocks_and_the_first_site/_proof|_proof]]: Stop the walk above the target. Keep the site in the
rectangle estimates and control translations of the
clock pair to pass to individual atoms.

***

**The two clocks determine two different scales.** The date
has fluctuations of order $\sqrt v$. Subtracting a multiple
of the odd count leaves fluctuations of bounded order.

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$, on positive integers.
Choose $x$ uniformly through $X$. Let $t$ be the first time
$T^t x\in F$, allowing time zero. Write $j=J_t(x)$ for the
number of odd departures before entry and $Y=T^t x$. Put
$R=\max F$ and suppose $v=\log_2(X/R)\to\infty$. Use

- a fixed finite set $F$ of positive integers containing an
  integer prime to three, conditioning on entry, or
- $F=[1,R]\cap\mathbb Z$ with $R\to\infty$, omitting misses
  without conditioning. The missed mass tends to zero.

Let $p_y=p_y(X)=\Pr(Y=y)$ with these conventions. Put
$\theta=\log_2 3,\gamma=1-\theta/2,c=\theta/(2\gamma^{3/2})$
and let $\varphi_c$ be the centered normal density of scale $c$.
With $q(z)=(\ln2)2^z\mathbf1_{z\le0}$ define
$$
 f_y(u,z)=\varphi_c(u)(q*\nu_y)(z).
$$
For a fixed set $\nu_y$ is the limiting law given $Y=y$ of
$B=\log_2(R/y)-\log_2 D$, where $D=x3^j/(2^t y)$.
These limits exist at every site with positive limiting mass.
At the other sites take any fixed point mass.
For the growing interval take $\nu_y$ to be point mass at
$\log_2(R/y)$. In both cases
$$
 \sum_{y\in F}\sum_{(n,h)\in\mathbb Z^2}
 \left|\Pr(Y=y,t=n,j=h)-\frac{p_y\theta}{\sqrt v}
 f_y\left(\frac{n-v/\gamma}{\sqrt v},n-\theta h-v\right)\right|
 \longrightarrow0.
$$
The sum over sites does not bound the error conditional on
each site of very small probability.

## Standing

[[../library/freund_2026_delayed_parity/clocks|Freund]]
gives the local law at a growing interval without the site
and studies both clocks reduced modulo a lattice. Here the
site stays in the local law. For positive visit density see
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]. The proof uses [[theory/models_computation/tao_power_rate/L14159_rate_of_first_entrance_into_a_finite_set/_index|L14159]].

## How to verify

See `clock_entry_site` in
`paper/parts/p04_backward_tree/arrival_profiles.tex`. The
coordinate $z=t-\theta j-v$ equals $\log_2(x/X)+B$ exactly.

## Roadmap

Periodize the densities on the scaled lattice to measure
the discrepancy of any quotient.
