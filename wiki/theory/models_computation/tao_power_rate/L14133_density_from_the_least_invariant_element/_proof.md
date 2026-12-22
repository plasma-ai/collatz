---
name: theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_proof
desc: |
  The minimum is odd. Its successor is prime to three, is at
  most twice the minimum and has all its predecessors in the set.
tags: []
sources: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_proof

***

For [[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]]
use `landing_law` (d) and the proof of `theorem_b_densities` (2)
in `paper/parts/p01_one_random_start/landing_law_and_densities.tex`.
The indicator of $B$ is bounded and unchanged by $T$ everywhere.
The finite exceptional set in the mean theorem can therefore
be taken empty. Its mean exists and equals $d(B)$.

Since $B$ is nonempty, $b=\min B$ exists. If $b$ were even,
$Tb=b/2$ would be a smaller member of $B$. Thus
$$
 y=Tb=(3b+1)/2\in B,\qquad y\equiv2\pmod3,\qquad y\le2b ,
$$
where the last inequality uses $b\ge1$. If $T^n x=y$ for
some integer $n\ge0$, applying the reverse implication of
invariance $n$ times gives $x\in B$. Hence $P(y)\subseteq B$.
Now [[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132 at the target $y$]]
and monotonicity of the counts give
$$
 d(B)\ge d(P(y))\ge c/y\ge c/(2b).
$$

Each $x$ meets $Tx$ at times one and zero. Meeting is transitive
because two sites on a common orbit have a common tail. Thus
$x$ and $Tx$ have the same component, and every component is
a nonempty invariant set. Taking $B=C$ proves the last bound.
