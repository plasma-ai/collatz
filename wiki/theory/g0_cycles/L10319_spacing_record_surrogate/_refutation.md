---
name: theory/g0_cycles/L10319_spacing_record_surrogate/_refutation
desc: The exact word with 127 ascents followed by 179 exponent-two steps passes every stated relaxation but has a single steep record.
tags: []
sources: []
created: 2026-10-28T09:45:22Z
updated: 2026-10-28T09:45:22Z
---

# theory/g0_cycles/L10319_spacing_record_surrogate/_refutation

***

Take $W=1^{127}2^{179}$, with $K=306$, $E=485$, and
$\rho=3^{306}/2^{485}$. For each phase compute

$$
y_i=\frac{N_i}{2^{485}-3^{306}},\qquad
N_i=\sum_{j=0}^{305}3^{305-j}2^{S_j^{(i)}}.
$$

The exact checker verifies all hypotheses and the following strict bounds:

- $1956<\min_i y_i<1957$; the values are distinct and nonintegral.
- Every sorted gap exceeds 213, and the smallest gap is below 214.
- All sorted rank minorants $y_{(j)}\ge2j+5$ hold.
- $\rho^6>3/615$.
- The only homogeneous record is phase zero. At
  $t=\lceil\log_2H\rceil+1=18$, the maximum nonclosing exposure
  $3(H-1)u_{i+t}/(2\,9^t)$ lies strictly between
  $2\cdot10^{10}$ and $3\cdot10^{10}$.

Thus the sole record is steep. The exact word regenerates the complete
input; a cached decimal calculation is not required.

This control retains the unit equations and the same shared rational value
in both incidences. It loses ordinary integer occupancy. Its one-ascent
prefix also has gain $(3/2)^{127}>6(\min_i y_i)^3$, showing that
the ordinary ascent envelope cannot be applied after that relaxation.
It is not a counterexample to the integer-cycle supplier or to L2625:
the actual anchored cylinder test rejects it.
