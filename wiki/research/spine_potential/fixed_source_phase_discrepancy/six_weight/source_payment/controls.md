---
name: research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/controls
desc: "Positive-cycle contraction, source integrality and fair-reference decay have distinct roles; their signed-map and five-map failures are explicit."
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:20:00Z
---

# research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/controls

The time-budget and finite-sector arguments keep each original ordinary
source fixed at every horizon. Nonrepeating orbits visit a bounded set
of positive integer endpoints only finitely often. A positive cycle has
coefficient below one, because its affine carry is positive.
The finite certificate uses the actual cycle $1\to2\to1$, with coefficient
$3/4$, and the exact height comparison $3^5<2^8$.

The $3x-1$ cycle $5\to7\to10\to5$ instead has coefficient $9/8$.
Its realizer decreases; at time 31 it violates the half-bit pressure.
At $(n,h,j)=(300,191,3)$ its one-source normalized term exceeds
$3068928$, the positive-map integer time-budget bound for the entire
$j\le3$ sector. The exact control is replayed in the
[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/evidence/_index|evidence]].
Neither the positive realizer inequality nor the contracting-cycle
argument transfers to it.

## The five-map reference

For the $ax+1$ map with odd-step weight $a^\gamma$, $\gamma>1$,
the normalized complete-period bulk factor is
$$
\rho_a(\gamma)=\frac{1+a^{\gamma-1}}{2^\gamma}.
$$
This follows by summing the word-density factor
$(1+a^{\gamma-1})^n$ and using the window condition
$h>n\log_a2$. For $a=3$, $\log\rho_a$ is strictly convex and zero
at $\gamma=1,2$, so $\rho_3<1$ between them.
For $a=5$, its derivative at one is
$(\log5)/2-\log2>0$ and increases; hence $\rho_5>1$ for every
$\gamma>1$. There is no decaying fair bulk in that source-summable range.

The five-map source $7$ at $(n,h,j)=(33,21,16)$ has its own
natural-ten-weight window term greater than $1/2$, checked exactly.
This is a finite counterexample to that proposed constant budget,
not a divergent-orbit assertion. It uses weight ten; the distinct
fixed-six-weight comparison is in the parent six-weight phase argument.

The claim that every available per-source ingredient transfers verbatim
to five is false. The positive five-map all-odd prefix $1\to3\to8$
has $n=o=2$, $\lambda=25/4$, $j=3$ and $\theta=32/25<j/2$;
thus the conclusion of L7783's few-even class fails there.
L6000 also uses a counting threshold strictly between $1/2$ and
$\log_3 2$, unavailable for five. Neither observation by itself supplies
the missing all-scale estimate.

## Original sources and limited conclusions

The tests retain sources $27,31$ at horizons 22 and 55 and through
longer fixed prefixes. The all-odd family $m=2^H-1$ at
$H=10,22,55,80,128$ has its original large realizer and zero own-window
contribution. No uniform estimate under source translation is inserted.

Positive carry alone is algebraic and holds on positive rational
prescribed paths. It is not the complete integrality input.
The source lattice, coherent integer orbit over every horizon, and
actual slot/suffix compatibility are stronger data. The formal
countermodels keep terminal integer arithmetic but explicitly lack
that coherent history.

The [[theory/models_computation/pair_trace/L7791_six_weight_rate_equivalence/_index|rate equivalence]]
therefore identifies the strength of an all-scale supplier; it does not
prove that a signed phase expansion or an ordered arithmetic norm cannot
bound the positive window mass. Only the specified estimators and formal
propagation classes have been refuted.
