---
name: theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_proof
desc: |
  Use the first visits with no class restriction at large X/y
  and a power of two times the target at bounded X/y. The
  predecessor indicator has at most one defect.
tags: []
sources: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_proof

***

We derive [[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
as in `predecessor_density_bound` (b) of
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`,
using the first-visit count and the existence of means in
`landing_law` (d) there.

Let $3\nmid y$, $X\ge y$ and $R=X/y$. In
[[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134]]
take $\alpha=\epsilon=1/2$, $u_1=-1$, $u_2=1$, $K=0$ and
the empty set of primes. With $j=0$, $q=1$ there is just one
class. Its prescribed count is zero and $1\le R^{1/2}$.
For some absolute $R_0>1$ and $c_0>0$, each $R\ge R_0$
therefore gives at least $c_0R$ distinct starts in $(X/2,X]$
reaching $y$. This specialization uses the direct count of
`fa_trivial_class` in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.

For $1\le R<R_0$ choose $h=\lfloor\log_2 R\rfloor$. Since
$2^h\le R<2^{h+1}$, we have $X/2<2^hy\le X$. Its $h$
halvings reach $y$, including the empty path at $h=0$.
Taking $c=\min(c_0,1/R_0)$ gives the interval bound in both
ranges.

Fix $y$. For $x\ne y$ a visit from $x$ occurs exactly when
there is a visit from $Tx$. Thus $f=\mathbf 1_{P(y)}$ is
bounded by one and satisfies $f(x)=f(Tx)$ off the finite set
$\{y\}$. By `landing_law` (d), its mean through real $X$
converges. This is $d(y)$, since $\lfloor X\rfloor/X\to1$.
For $3\nmid y$, divide the count through $X$ by $X$ and use
the interval bound to obtain $d(y)\ge c/y$.

If $3\mid y$, every odd departure gives a site congruent to
two modulo three, and halving preserves coprimality to three.
Hence no odd departure can precede the visit. Exactly the
starts $2^jy$ with integer $j\ge0$ reach $y$, as in
`label_facts` (d). Their count through $X\ge y$ is
$1+\lfloor\log_2(X/y)\rfloor$, giving density zero.
