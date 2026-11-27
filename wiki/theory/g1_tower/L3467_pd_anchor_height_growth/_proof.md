---
name: theory/g1_tower/L3467_pd_anchor_height_growth/_proof
desc: Distinct anchor integers bound total high valuation, contradicting linear anchor height at successive pd exits.
tags: []
sources: []
created: 2026-10-27T20:00:00Z
updated: 2026-10-27T20:00:00Z
---

# theory/g1_tower/L3467_pd_anchor_height_growth/_proof

***

Fix $V\ge1$. H1 permits a fixed pd exit $E_0$ after which every pd
depth is at least $V$ and every following clearance is positive. Between
successive exits, a gap of length $G$ precedes a pd run of depth $d$,
with $G<3d/2$. Consequently the sum of these pd depths before $E_j$ is
greater than $2(E_j-E_0)/5$.

All anchor values are distinct, since an actual repeated state would make
the orbit eventually periodic. For every integer $X\ge1$,

$$
 \sum_{\substack{1\le n\le X\\v_2(n+1)\ge V}}v_2(n+1)
 =V\left\lfloor\frac{X+1}{2^V}\right\rfloor
  +\sum_{r>V}\left\lfloor\frac{X+1}{2^r}\right\rfloor
 \le\frac{(V+1)(X+1)}{2^V}.
$$

Apply this bound to $X=X_j$. It follows that

$$
 \liminf_j\frac{X_j}{E_j}\ge\frac{2^{V+1}}{5(V+1)}.
$$

Letting $V$ grow proves the claim. The fixed discarded prefix may depend
on $V$, but never on $j$. Neither a family of finite realizers nor a
2-adic word supplies the distinct positive integers used here. Cyclic
controls fail distinctness. This bound allows superlinear divergence
and does not prove L527.
