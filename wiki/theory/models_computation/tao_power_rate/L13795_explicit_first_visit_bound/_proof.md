---
name: theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_proof
desc: |
  A set of residue classes supplies many starts. An inverse
  path into this set controls both times to the target.
tags: []
sources: []
created: 2026-12-12T11:53:36Z
updated: 2026-12-12T11:53:36Z
---

# theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_proof

[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|..]]

***

An inverse step of gap $g$ takes $v$ to $(2^g v-1)/3$
when this is a positive odd integer. We use two facts.

1. The [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/counting|counting argument]]
   constructs a set $\mathcal A$ of residues modulo $3^{300001}$
   occupying more than $\exp(-9.72)$ of each nonzero digit
   modulo three. From any odd positive representative $u$ of
   this set one inverse step of gap $g\le13122$ leads to a
   site $t$ in the class of sites counted there.
2. The [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/routing|inverse construction]]
   reaches such a representative $u$ from $z$ in $s\ge1$
   inverse steps, of total gap $E<3750000000$, with
   $\log_2(u/z)>10s+11$. The immediate predecessor of $z$
   along this path is nonperiodic.

Take this path and the indicated step to $t$. Each inverse
step has growth factor at least $2^{g-2}$ and strictly less
than $2^g$. Indeed $2^g v=3w+1\ge4$ at the new site $w$.
Using also the sharper total cost in Section 11 of the
inverse construction gives
$$
 \begin{aligned}
   \ell=\log_2(t/z)&\ge\log_2(u/z)-1>10(s+1),\\
   \ell+13&<3749381030+13122+13<H.
 \end{aligned}
$$
The path to $t$ still has the required first predecessor.
For $n=m-\ell=\log_2(X/t)$ the hypotheses give
$n\ge2^{27}$ and $e\le n/2048$. The count from $t$
therefore gives at least
$$
              2^{-13}\frac{X}{t3^e}
              =\frac{X}{2^{\ell+13}z3^e}
              >\frac{X}{2^H z3^e}
$$
odd starts in the prescribed interval and class. That argument
bounds the two times all the way to $z$, including the
$s+1$ steps from $t$, on the same starts.

If $m\ge 2^{32}$, then $H\le7m/8$, whence
$(m-H)/2048\ge m/16384$. At $e=0$ the floored count with
$D=2^{H+2^{27}}$ is zero when $X<Dz$ and otherwise follows
from the proved estimate. Since
$H+2^{27}=3884217728<4294967296=2^{32}$, this implies the
stated count with $K=5$ at $X=N,z=1$.

Finally the first five terms of
$\ln(4/3)=2\sum_{k\ge0}7^{-2k-1}/(2k+1)$ give
$\ln(4/3)>.28768207$. Hence $1/\ln(4/3)<3.47606$ and
$3/\ln(4/3)<10.42818$.
