---
name: theory/g2_divergence/L9441_equal_mass_source_factor_cost/_proof
title: "Proof: Sharp equal-mass cost of a rational source factor"
desc: "A nonzero integral polynomial with roots 1 and P/Q has positive coefficient mass at least P+Q, sharply."
tags: []
sources: []
created: 2026-10-28T06:16:58Z
updated: 2026-10-28T06:16:58Z
---

# Proof: Sharp equal-mass cost of a rational source factor

***

Since QX-P is primitive, Gauss's lemma gives
gamma(X)=(QX-P) beta(X) with beta in Z[X]. Evaluation at one
shows beta(1)=0. It is nonzero, so its nonzero coefficients
contain two consecutive entries of opposite signs. Let these
occur at i<j, with zeros strictly between.

Put B_l=sum_(a<=l) beta_a and C_l=sum_(a<=l) gamma_a.
With beta_(-1)=0, coefficient summation gives

    C_l=Q B_(l-1)-P B_l=-(P-Q)B_l-Q beta_l.

If beta_i>0 and beta_j<0, then
C_j-C_i=Q beta_i+P |beta_j|>=P+Q.
For the reversed signs, the absolute difference has the same bound.
Every difference of two partial coefficient sums of gamma has
absolute value at most its positive mass k. Hence k>=P+Q.

The polynomial (QX-P)(X-1) has coefficients
(P,-P-Q,Q), attaining the bound.

For ternary binary macros, equal-mass relations with k<371 are
automatically sourceful. Forward zero propagation needs a bound
on actual binary defects, uniformly supplied only by k<128.
The factor-cost threshold does not enlarge that propagation range.
At mass 371 the source factor already gives a literal zero-to-nonzero
transition on the legal word 001, replayed by the evidence.
