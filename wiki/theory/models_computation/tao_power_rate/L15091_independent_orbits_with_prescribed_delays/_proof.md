---
name: theory/models_computation/tao_power_rate/L15091_independent_orbits_with_prescribed_delays/_proof
desc: |
  Sum the local first visit law on each progression.
  A finite restart bounds the largest atom off the
  cycles. Independence then gives the product.
tags: []
sources: []
created: 2026-12-25T03:57:51Z
updated: 2026-12-25T03:57:51Z
---

# theory/models_computation/tao_power_rate/L15091_independent_orbits_with_prescribed_delays/_proof

***

For [[theory/models_computation/tao_power_rate/L15091_independent_orbits_with_prescribed_delays/_index|L15091]]
fix a periodic $y$ in $C$. It is prime to three.
Visits at $n$ are first visits by $n$ in its class
modulo $\ell_C$. In L14158 the continuous factor
has period $\theta$ and mean one. The step $\ell_C$
is incommensurable with $\theta$. Freeze the Gaussian
on blocks of $m$ terms with $m\to\infty$ and
$m=o(\sqrt v)$. The sum error is $O_y(m/\sqrt v)$ by
variation. Uniform rotation averages and a vanishing
sum of absolute errors give $a(n)d_C/\ell_C+o(1)$.
L14130 lets us discard all but finitely many components
with arbitrarily small cost for both measures.

For a nonperiodic $y$ use the restart of L14129,
including the intermediate version `fair_walk_coupling_stage`
proved in the paper. Take cutoff $v^{1/4}$ and lag
$k=\lceil c(1+11v)^{1/8}\rceil$ with a sufficiently
large constant. For $n<k$ use $2^n$ possible inputs.
For $k\le n\le10v$ stop at $n-k$ or at the first
crossing of the cutoff, whichever comes first. With
no crossing the chance of hitting $y$ is at most
$O(2^{k-v^{1/4}})$. On crossing each fresh integer
through $2^{v^{1/4}}$ fixes at most one crossing date
because it visits $y$ at most once. The unit interval
for the height fixes the binomial count there. Its
mass is $O(v^{-1/2})$. The fresh atom costs
$O(2^{-v^{1/4}})$ conditionally on the stopped bits.
Sum over the fresh integers and add the restart
error. For $n>10v$ use the same argument on crossings
by $9v$. The remaining probability is exponentially
small by the binomial tail.

The error has bounded first norm and vanishing supremum
norm, hence vanishing norm of every order $r>1$.
For independent samples sum the product of the site
probabilities. Replace one factor at a time and bound
one other factor in first norm. Agreement persists,
so sending $t$ to infinity at fixed $X$ proves the
second law by uniformity. Periods are at least two and
the component of one has positive density by
Theorem B(2) in the paper. Thus $D_2\le1/2$ with
equality only if this component
has full density. By the same part of Theorem B, a nonempty
invariant complement has positive density. The converse follows
from the period two of one.
