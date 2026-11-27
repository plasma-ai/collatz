---
name: theory/models_computation/pair_trace/L7774_fixed_block_moment_consumer/_proof
desc: "A distinct-prefix carry bound gives the fixed-block moment equivalences and a finite absorption threshold."
tags: []
sources: []
created: 2026-10-27T20:10:53Z
updated: 2026-10-27T20:10:53Z
---

# theory/models_computation/pair_trace/L7774_fixed_block_moment_consumer/_proof

Write $x_t=T^t(m)$, $s=1/4$, and $\lambda_t=3^{o_t}/2^t$.
On any distinct positive prefix, the exact product formula and
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000's carry bound]]
give

$$
\log(x_t/m)=\log\lambda_t+e_t,\qquad
0\le e_t\le C_0=\frac8{3(1-2^{-1/40})}.
$$

This bound is used only before a repeat, never on repeated traversals of a
cycle. A divergent orbit has no repeat and $x_t\to\infty$, so
$\lambda_t\ge x_t/(m\exp C_0)\to\infty$. For any fixed block containing
this same ordinary $m$, its contribution forces $A_j(t)\to\infty$.
Thus finite $\liminf_t A_j(t)$ for every $j$ excludes divergence.

Conversely, absence of divergent positive orbits implies every orbit is
bounded. Indeed, a repeated state makes the orbit eventually periodic;
without repeats, only finitely many visits to any finite set are possible,
so an unbounded positive integer orbit tends to infinity. Bounded orbits
are eventually periodic. On a positive period of length $p$, with $o$ odd
inputs, telescoping the actual ratios gives

$$
1=\frac{3^o}{2^p}\prod_{\text{odd inputs }x}
       \left(1+\frac1{3x}\right).
$$

There is an odd input, since a positive all-even cycle is impossible.
Consequently the period coefficient $\rho=3^o/2^p$ is strictly below one.
Each fixed source has an exponentially contracting coefficient tail.
A finite block admits a common rate $r_j<1$ and a finite constant $C_j$;
the auxiliary source zero contributes $2^{-st}$. This proves the stated
exponential bound. It implies summability, which implies a finite limit
inferior, completing the equivalences.

For the finite absorption certificate set

$$
\varepsilon_j=\exp(-sC_0)(2^j-1)^{-s}.
$$

If the prefix from any $1\le m<2^j$ has not repeated by time $t$, then
$x_t\ge1$ and the distinct-prefix comparison imply

$$
\lambda_t(m)^s\ge\exp(-sC_0)m^{-s}\ge\varepsilon_j.
$$

This contradicts $A_j(t)<\varepsilon_j$. Therefore that inequality
certifies repetition of every positive source in the block. Their cycles
contract the coefficients by the preceding product identity, without any
classification of the cycles. Conversely, the exponential bound from L529
eventually makes $A_j(t)<\varepsilon_j$ for every fixed $j$.

## The exact fair rate has a stronger cycle consequence

Let $a=(3/2)^s$, $b=2^{-s}$, and $\kappa=(a+b)/2$. A positive cycle with
minimum at least three obeys

$$
\rho^{s/p}
=\exp\left(-\frac{s}{p}\sum_{\text{odd }x}
                     \log(1+1/(3x))\right)
\ge(9/10)^s>\kappa.
$$

For the last inequality, $a<1107/1000$, $b<841/1000$, and
$(487/500)^4<9/10$ follow from integer power comparisons. Thus
$\kappa<487/500<(9/10)^s$. Such a cycle contradicts a fixed-block bound
$A_j(t)\le C_j2^j\kappa^t$ along its period multiples. A cycle containing
1 or 2 is the known cycle. The exact fair-rate supplier therefore excludes
nontrivial positive cycles as well as divergence. An arbitrary rate $r_j<1$
in the equivalence above does not impose that additional cycle condition.

## Original cuts and controls

For the original interval $I_N=(N,2N]$, a moment bound would first exclude
divergence. The qualified
[[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|L6001 bridge then supplies all-source finite coefficient stopping]],
and [[theory/models_computation/pair_trace/L7501_split_supplier_equivalence/_index|L7501 supplies its original homogeneous discrepancy consumer]].
This does not replace the selected zero mode by $N$ times a fair mass;
all original cut and terminal corrections remain necessary.

For $3x-1$, the positive cycle $5,7,10$ has coefficient $9/8$ per period.
Its coefficients expand, so the positive-cycle contraction used here fails.
For $5x+1$, the fair factor is at least $(5/4)^{s/2}>1$; no decay premise
is available. The argument uses one ordinary integer at all horizons and
L6000's distinct-prefix hypothesis, not an average over changing realizers.
