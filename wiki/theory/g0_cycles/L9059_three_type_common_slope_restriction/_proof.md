---
name: theory/g0_cycles/L9059_three_type_common_slope_restriction/_proof
desc: "Three context states with one smooth slope and all same-cell transitions supply only shifts."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L9059_three_type_common_slope_restriction/_proof

***

Let x_i be the fixed point of C_i, and let P_i be the complete set
of fixed points of positive-exponent words in its cell. The self-loop
forces y_i=phi_i(x_i) to belong to P_i. There are finitely many such
words: all compositions of A_i into K_i positive parts. Their counts
are 2,3,6 for cells(2,3),(3,4),(3,5).

Choose y_0,y_1,y_2 and the numerator n_01 of the target on edge 0->1.
Both coefficients of that edge give

$$\alpha=\frac{n_{01}/2^{A_0}-y_1+(3^{K_0}/2^{A_0})y_0}{x_0-x_1},
\qquad \beta_i=y_i-\alpha x_i.$$

The denominator x_0-x_1 is nonzero. Retain positive alpha and smooth
coefficients, then for each of the nine edges require

$$\alpha N(C_i)+2^{A_i}\beta_j-3^{K_i}\beta_i$$

to be an actual numerator in cell i. This is an exhaustive finite
reduction, with no multiplier or intercept cutoff. The adjacent
shared checker enumerates all choices. It finds 20 smooth candidates
and exactly the three maps in the statement, with common intercepts
0,1/2,-1/3 respectively. Each complete graph has only binary outputs.

This restriction fixes one slope, three contexts and separate counts
on every edge. It does not cover varying slopes with telescoping count
charges, longer context, admitted nonsmooth denominators, or identities
conditioned on an entire source. The integrality of an unknown ordinary
source is not used to upgrade this finite representation failure into
a cycle exclusion.
