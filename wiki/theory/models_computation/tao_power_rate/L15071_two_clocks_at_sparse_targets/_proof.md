---
name: theory/models_computation/tao_power_rate/L15071_two_clocks_at_sparse_targets/_proof
desc: |
  Use the first label law to truncate before conditioning.
  On the fixed scale the joint measures of mark and label
  are Cauchy in total variation.
tags: []
sources: []
created: 2026-12-25T00:57:48Z
updated: 2026-12-25T00:57:48Z
---

# theory/models_computation/tao_power_rate/L15071_two_clocks_at_sparse_targets/_proof

***

For [[theory/models_computation/tao_power_rate/L15071_two_clocks_at_sparse_targets/_index|L15071]]
## The first label

The label recording the first visit has defects only at
sites in the set, so L13806 proves convergence when the
series is finite. In the construction in
[[theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/oscillation|the converse of L13806]]
the oscillating label is a color of the first site, with
a fixed color on a miss. This proves the reverse implication.
A set containing a target prime to three has limiting hit
probability at least the positive density of visitors to
that target by L14158.

## Approximation on the fixed scale

Let $E$ be a hit of $A$, $E_M$ a hit of $A\cap[1,M]$ and
$H_M$ a hit of $A$ with first label at most $M$. Then
$H_M\subseteq E_M\subseteq E$. On $H_M$ all truncations
above $M$ agree with the full observation. They give the
same label, clock pair and $B=-\log_2(yD)$. Thus before
conditioning all the subprobability measures differ in
first norm by at most $2\Pr(E\setminus H_M)$. This tends
to zero as $X\to\infty$ and then $M\to\infty$ by tightness.
After conditioning, use the common submeasure on $H_M$
divided by $\Pr(E)$ to bound total variation distance
by $\Pr(E\setminus H_M)/\Pr(E)$.

For fixed $M$ large enough apply L15067 to the truncation.
Change $R$ to one, increasing the height by $\log_2 R$ and
decreasing $B,z$ by that amount. The standardized date
changes by a shift tending to zero and a scale factor
tending to one. The grid approximation is unchanged up to
$o(1)$ in first norm by the integrated oscillation estimate
and continuity of translations and dilations of the normal
density in $L^1$.

The limiting joint measures of the label and $B$ for the
truncations are Cauchy in total variation. Indeed the bound
on continuous tests persists on taking limits and controls
the variation norm of the limiting measures. The limit is
also the weak limit for the full set by the same bound.
By L14158 the marginal of $B$ is carried by a countable
union of null sets, as a multiple of three has visit
density zero.

## Summing the errors

First multiply the limiting measures by $\varphi_c$ in
the first coordinate and convolve with $q$ in the second.
These operations contract the norm summed over labels.
Sampling at the grid with the cell area changes the estimate
by $o(1)$ by L15067. The integrated oscillation estimate
uses the same constant for every translate of $q$.
Thus the local law for finite truncations passes to the
limit. Replacing limiting label masses by the current ones
costs $o(1)$ by convergence in total variation and the
uniform $1+o(1)$ grid mass of each probability density.
The same argument gives the approximation after spreading
the atoms over cells.

Periodize as in L15068. The proof of sufficiency uses the
uniform integrated oscillation bound. For necessity the
image of the countable union of null sets under a nonzero
dilation modulo one is null. Hence some nonzero integer
multiple of the limiting frequency detects the discrepancy,
with the zero frequency handled by the Gaussian factor
and the unit mass of the mark law.
