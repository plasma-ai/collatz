---
name: theory/models_computation/L12830_maximal_period_cofactor_rigidity/_refutation
desc: "Maximal period-cofactor divisibility and positive minimum do not force exponent-word repetition."
tags: []
sources: []
created: 2026-10-29T17:59:06Z
updated: 2026-10-29T17:59:06Z
---

# theory/models_computation/L12830_maximal_period_cofactor_rigidity/_refutation

***

Take

    w=(1,1,1,3,1,1,1,1,1,2,1,2,1,2,5).

Its original conductor is D=2^24-3^15=2428309. With k=5,a=8,d=3,
q=13 and

    F=D/13=186793=2^16+2^8*3^5+3^10,

define the complete odd integer list

    y=(131,203,311,473,179,275,419,635,959,1445,
       1087,1637,1231,1853,1393).

Direct exact substitution verifies 2^w_i*y_(i+1)=3*y_i+13 at
each row, including the closing row. All y_i are odd, so the specified
exponents are exact. Hence x_i=y_i/13 is a complete positive rational
3x+1 source. The affine closure equation gives original rho_i=F*y_i;
the full original numerator list is retained in
[[research/models_computation/constructive_cycle_residuals/periodic_comparisons/minimum_pinning/height_fibres|the complete cofactor witness]].

Every coordinate exceeds one and the actual minimum is 131/13. The
fifteen coordinates are distinct, so the source has no smaller period;
equivalently its displayed exponent word is not a repetition of a
five-letter word. Thus all hypotheses hold with d=gcd(K,A), and the
conclusion fails. The evidence reconstructs the entire source from w and
checks all rows, original numerators, cofactor divisibility and minimum.

This source is not integral. Its existence refutes this rigidity
assertion and does not refute ordinary-cycle exclusion.
