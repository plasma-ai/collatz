---
name: theory/g1_tower/L3718_logarithmic_moment_upper_bounds
desc: Complete polynomial moments give certified logarithmic-mass upper bounds through Hermite majorants, but a fixed level can miss bounded mass on a signed Collatz cycle.
tags: []
sources: []
id: L3718
statement: |
  Let G and nonzero q be finite time polynomials with Laurent character
  coefficients on the Haar group of Z times Q_{>0}, and let g=qG.
  Assume integral log|q|^2>=0. Put w=|q|^2+|g|^2 and mu_j=integral w^j.
  For any k distinct positive real nodes, the degree at most 2k-1
  Hermite interpolant A to log, matching its value and derivative at
  the nodes, majorizes log on (0,infinity). Consequently
  integral log(1+|G|^2)<=integral A(w), a linear combination of
  mu_0,...,mu_{2k-1}, where
  mu_j=sum_{i=0}^j binomial(j,i)||q^{j-i}g^i||_2^2.
  For positive rational nodes this bound has exact rational certificates
  using rational upper and lower bounds for their logarithms.
status: proved
tier: 0
depends_on: [L3717]
created: 2026-10-27T13:06:00Z
updated: 2026-10-27T13:25:50Z
---

# theory/g1_tower/L3718_logarithmic_moment_upper_bounds

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3718_logarithmic_moment_upper_bounds/_proof|_proof]]: Hermite logarithmic majorants, two-node Gaussian evaluation, and constructive approximation of the parameter-Hardy energy infimum.

[[theory/g1_tower/L3718_logarithmic_moment_upper_bounds/cycle_control|cycle_control]]: An actual positive signed cycle has bounded graph mass while its odd-seed two-node certificate and first scalar correction grow linearly.

[[theory/g1_tower/L3718_logarithmic_moment_upper_bounds/evidence/_index|evidence/]]: Rational Hermite upper certificates from full signed moments, with direct signed-cycle moment checks and quinary periodic controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the upper certificate and its two-node Gaussian formula. It also constructs
normalized finite multipliers approaching the optimal parameter energy
\(\exp\int\log(1+|G|^2)\). No cofinal H1 estimate is claimed.

**Dependency role.** The
[[theory/g1_tower/L3717_ordered_character_corrections/_index|ordered-cone normalization lemma]]
supplies admissibility of the polynomial approximants in the constructive
optimal-energy corollary. The Hermite inequality itself is proved directly.

The [signed-cycle calculation](cycle_control.md) shows that the two-node
bound can grow without bound although a periodic multiplier gives uniformly
bounded complete energy. It also tests the scalar correction of L3717.
[Exact evidence](evidence/_index.md) recomputes full moments, rational
Hermite certificates and both periodic controls. These finite checks do
not independently verify the analytic theorem.

**How to verify.** Read the proof and cycle calculation, then run the
evidence entry point. All its numerical upper bounds are checked as rational
inequalities; no torus sampling supplies an enclosure.

## Roadmap

The finite moment majorant is proved. The
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/_index|ordinary-source H1 sketch]]
needs a source-dependent cofinal upper bound with a suitable seed and
growing correction or certificate level. The control excludes reliance on
one fixed scalar or two-node level; it does not exclude the growing hierarchy.
