---
name: research/g2_divergence/zeta
desc: |
  The zeta family, the realization zeta function: words realized by
  positive cycles (chi-completeness via rotation identity), realized-zeta
  atomicity and determinant identity encoding the census, truncated
  explicit formula whose sole sign-consuming term is the atom side's
  positivity bit, and explicit-formula window landing. Cycle/realization
  questions as exact 2-adic bookkeeping; quantitative bounds remain open,
  with no route turning the positivity bit into an exclusion.
tags: []
sources: []
created: 2026-09-04T00:00:00Z
updated: 2026-12-09T05:58:09Z
---

# research/g2_divergence/zeta

[[research/g2_divergence/_index|..]]

[[research/g2_divergence/zeta/ef_reduction_window_landing_l270/_index|ef_reduction_window_landing_l270/]]: Two unproved bounds in L270's window-landing decomposition: sharp
near-term G collapse (measured to hit atom count by j ~ A + L vs proved
j ~ L + A log2 3; power-saving equidistribution of x_d(V) mod 2^j), and
any far-term F bound once near-critical cells |2^A - 3^k| < 3^k
2^{A-L-1} activate. For sufficiently negative A - L - 1, cells are
log2 3 convergents (accepting a Diophantine convergent-gap bound); for
A >= L + 1, all k with 3^k(1 + 2^{A-L-1}) > 2^A enter.

[[research/g2_divergence/zeta/realized_zeta_atomicity_l269/_index|realized_zeta_atomicity_l269/]]: Approaches around L269's exact determinant packaging of the realization
zeta: promoting the finite det(I - B_c) to a transfer operator whose
Fredholm determinant carries truncation control (dormant: a build stalls
at the equidistribution of the branch fixed points or imports per-word
Diophantine input; three revival conditions are recorded), and auditing
the published operator-index bound on cycle count, calibrated by the
twin: a sound reading must output at least 3 on 3n-1.

[[research/g2_divergence/zeta/truncated_explicit_formula_l440/_index|truncated_explicit_formula_l440/]]: Approaches to the one range L440's truncated explicit formula leaves
unproved: the middle range L < j < j*(A, L), where survivor counts are
measured to track the blind extrapolation 2^{A+L-j} for a few letters
past L and then collapse to the cycle-atom count N_d(A). Power-saving
equidistribution of the branch fixed points x_d(V) mod 2^j at those
levels would give a decay rate, which would turn the exact identity
into an asymptotic with an effective error term.

***

The zeta family treats cycle and realization questions as exact 2-adic
bookkeeping through the realization zeta function. Its open doors are the
quantitative bounds the exact identities leave: L270's sharp G-collapse and
far-term bound and L440's middle-range decay, the first and last being one
equidistribution question for the branch fixed points x_d(V) mod 2^j; L269's
operator/Fredholm promotion is dormant, with L270's two bounds as two of its
three revival conditions. Landau-type pole location, of which the
[[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|Lean
development that proves the Riemann hypothesis for Dirichlet L-functions]]
contains a windowed criterion, used in its zero-free-region files, is
recorded on
[[research/g2_divergence/zeta/realized_zeta_atomicity_l269/doors/operator_fredholm_promotion/_index|that
door as a closed channel, not a fourth revival condition]]. None of these
excludes a cycle: the one sign-consuming term of the truncated explicit formula
is the atom side's positivity bit, every other term is sign-blind, and no
recorded route turns that bit into an exclusion.
