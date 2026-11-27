---
name: theory/g1_tower/L10552_proportional_gap_degree_filtered_ideal/_proof
desc: "The residual ideal can force a degree increase in the specified polynomial basis."
tags: []
sources: []
created: 2026-10-28T22:35:00Z
updated: 2026-10-28T22:35:00Z
---

# theory/g1_tower/L10552_proportional_gap_degree_filtered_ideal/_proof

***

Independent leading row vectors give predictable degree:

    deg(sum f_i E_i)=max_i(deg f_i+deg E_i).

Indeed the terms of maximal degree have independent leading vectors and
cannot cancel. If the combination has degree at most d, every live row
of degree d can have only a constant coefficient; a higher-degree row
cannot occur. Lower-degree rows have zero residual by the definition of d.
Thus the residual lies in I_low and the stated ideal index inequality follows.

For the finite specialization start with the three constant coordinate rows.
At each node k in increasing order1-r,...,r, r=h-floor(h/6), evaluate the
compressed graph of L10549 at x_k=q^-k. Among nonzero residuals choose the
row of least degree, then the least away-2a principal-ideal residual loss returned
by the exact residual ideal, then its row index. Subtract its field multiples
from the other rows and multiply the pivot by X-x_k. This preserves leading
row independence: equal-degree subtraction is an elementary leading-row
operation, lower-degree subtraction leaves a higher leading row unchanged.
The retained evidence reconstructs all ten stages with this specified rule.

Exact rational ideal HNF computes I and I_low, with all twenty field
multiples, every denominator and every prime retained. The stages with
proper I_low are exactly -2,0,1,3,4 in both controls. Their away-2a indices
are checked as integers to exceed2^127, not by rounded logarithms.

For comparison every nonzero fractional O=Z[t] ideal, t^20=2, contains
a nonzero gamma with [I:gamma O]<=80^20<2^127. A coefficient-coordinate
Minkowski cube gives max|gamma_j|<=2covol(I)^(1/20). Each conjugate of
t^j has modulus less than2, so |Norm(gamma)|<=80^20covol(I).
The quotient is the principal-ideal index, also for a fractional ideal after
clearing a rational denominator. No principal-ideal or maximal-order
assumption is used. Therefore a generator with this bounded index must
increase the degree at each of the five specified stages.

This result does not preclude an integral polynomial whose coefficients in
the field basis have denominators cancelling jointly. It also gives no
cofinal degree-growth claim after replacing the basis.
