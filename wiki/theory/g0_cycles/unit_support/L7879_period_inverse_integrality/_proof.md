---
name: theory/g0_cycles/unit_support/L7879_period_inverse_integrality/_proof
desc: |
  Author argument with exact hypotheses, controls and limits.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7879_period_inverse_integrality/_proof

***

Every one-step affine branch has slope $m/2^{a_i}$. Their full-period
composition has slope $m^k/2^A$ and fixes the integer state $n$ at
the selected phase. Hence

\[
 F(t)=n+\frac{m^k}{2^A}(t-n),\qquad
 F^{-j}(t)=n+\frac{2^{Aj}}{m^{kj}}(t-n).
\]

Since $m$ is an odd prime, the fraction is integral exactly when
$m^{kj}\mid(t-n)$. For a nonfixed integer seed this is equivalent
to $j\le\lfloor v_m(t-n)/k\rfloor$. The fixed seed is immediate.
This is an ordinary integer divisibility statement, not a statement
about 2-adic or rational starting values.

The formula holds for either unit sign and for nonunit offsets as
well. It makes no positivity or support assertion about intermediate
inverse steps. Allowing the phase and seed to change after each move
is not covered by a fixed-seed valuation budget.

The explicit controls T1, M5, M17, F13, F17 and R47, with source
inputs and every retained eligible signed-product input as seeds,
give 130 phase-seed trials: twenty fixed and 110 nonintegral lifts.
Those finite failures need no completeness premise. Calling that
seed list the complete eligible integer coset does depend on the
conditional classification in
[[theory/g0_cycles/unit_support/L7878_signed_product_control_classification/_index|L7878]],
which is not needed for this theorem.

Support can fail even on an integral lift. The positive row
$121\to91$ generated from the first three rows of the orbit of
seven has support $\{2,3,7,11,13,17\}$. Pull it backward through
the trivial period at one: $1+4(121-1)/3=161=7\cdot23$.
The next lift is $643/3$. Thus the first lift introduces a new prime
and the second ceases to be an integer. The actual forward orbit
of 121 reaches one, as verified by literal rows in the evidence.
