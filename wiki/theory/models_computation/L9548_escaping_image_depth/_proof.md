---
name: theory/models_computation/L9548_escaping_image_depth/_proof
desc: "Exact maximal escaping images, their native collision losses and a conditional logarithmic record-depth bound."
tags: []
sources: []
created: 2026-10-28T08:50:00Z
updated: 2026-10-28T08:50:00Z
---

# theory/models_computation/L9548_escaping_image_depth/_proof

All vertices and edges below refer to ordinary positive integers.
For an integer $Y\ge2$, classify each $1\le x<Y$ by following its
native edges until an exit or a repetition. The exiting sources form
$E_0(Y)$. This finite definition does not assume anything about the
orbit after its exit. Its components have no cycle. Every native
predecessor below $Y$ of an escaping vertex is itself escaping.

For $v\in E_0(Y)$ let $h_Y(v)$ be the greatest number of predecessor
edges in the interval ending at $v$. It is zero at a leaf and otherwise
one plus the maximum height of its predecessors. Define

$$E_{m+1}(Y)=T(E_m(Y))\cap[1,Y),\qquad N_m(Y)=|E_m(Y)|.$$

Induction gives $E_m(Y)=\{v\in E_0(Y):h_Y(v)\ge m\}$: membership at
the next step is exactly existence of a predecessor of height at least
$m$. Hence these images are nested and eventually empty. A leaf-to-root
ordering computes all heights, and their histogram computes every $N_m$.

## Original-endpoint depth consumer

Let $D(y)$ be the greatest length of a path $x_0,\ldots,x_n=y$ with
$0<x_i<y$ for $i<n$. Such a path is distinct: a repetition before
its endpoint would force an earlier occurrence of that endpoint.
If $y\le Y$ has a divergent forward orbit, every vertex of such a path
lies in $E_0(Y)$ until its first exit. For $n\ge m$, the $n-m$ distinct
vertices at positions $m,\ldots,n-1$ belong to $E_m(Y)$. Therefore

$$D(y)\le m+N_m(Y). \tag{1}$$

For $n<m$ the bound is immediate. When $y=Y$, reaching the endpoint
itself is an exit, so no divergence hypothesis is needed. When $y<Y$
that hypothesis matters: the orbit from 27 reaches its last record 4616
and never exits $[1,8192)$, so its prefix is not in $E_0(8192)$.

## Native loss identity

For $3x+1$ define

$$e_m=|\{x\in E_m:x\text{ odd},\ (3x+1)/2\ge Y\}|,$$
$$c_m=|\{x\in E_m:x\text{ odd},\ 3x+1\in E_m\}|.$$

Even sources cannot exit upward. Each image has at most two native
predecessors: an odd $x$ and the even value $3x+1$, with common image
$(3x+1)/2$. Whenever both predecessors are below $Y$, their common
image is below $Y$ too. Consequently the image loses precisely one
vertex per exit and one per such collision:

$$N_{m+1}=N_m-e_m-c_m. \tag{2}$$

For $T_a^c$, replace the companion $3x+1$ by $ax+c$ and retain its
native integrality and interval guards. Cycles are outside $E_0$ only
because they do not exit the chosen interval; they have not been
declared absent from the map.

## Conditional pressure implication

Suppose the stated pressure hypothesis holds. For $Y=2^q$ and large
$q$ with $Bq\ge1$, either $N_m\le Bq$ is reached earlier, or every
successive group of $b$ images contracts by $\rho$. Since $N_0<2^q$,
after at most $\lceil q/\log_2(1/\rho)\rceil$ groups its size is at
most one. Monotonicity preserves an earlier crossing of $Bq$.
Equation (1) thus gives

$$D(y)\le\left(\frac b{\log_2(1/\rho)}+B\right)q+O(1).$$

Take $q=\lceil\log_2y\rceil$. This proves the claimed bound at
divergent endpoints without changing any source or endpoint of their
paths. No pressure on arbitrary subsets or individual exit components
has been assumed; both stronger shortcuts have explicit finite failures
in the [[research/record_depth_duality/escaping_images/ancestry_pressure|pressure analysis]].
