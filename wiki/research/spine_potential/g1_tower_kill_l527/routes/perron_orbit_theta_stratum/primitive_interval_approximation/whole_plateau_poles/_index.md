---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_poles
desc: |
  Open binary-contact pole separation for whole-plateau rational models,
  with an exact pole-product bound, a settled same-modulus subclass,
  and the remaining inverse-Hankel and mixed-spectrum obligations.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T05:14:21Z
---

# research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_poles

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_poles/evidence/_index|evidence/]]: Exact finite reconstruction of short-contact witnesses, negative-pole
sign certificates, coprimality, inverse-row normalization, and the
Hankel determinant identity with proper and improper numerators.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_poles/j2_substitution|j2_substitution]]: Conditional substitution of the full pole hypothesis into the
exceptional-model width inequality, and an unconditional exclusion
of the subclass whose poles all have one modulus.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_poles/proof_sketch|proof_sketch]]: A sufficient inverse-Hankel inequality for the full pole gap,
the obstruction to a generic spectral-order reduction, and exact
limitations of periodic amplification and short-contact examples.

***

The general pole-separation statement below is open. The retained
progress is
[[theory/g1_tower/L857_binary_contact_pole_product/_index|L857's pole-product bound]],
which proves the statement when all denominator roots have one modulus.
Its [whole-plateau substitution](j2_substitution.md) excludes that
exceptional-model subclass uniformly, including bounded degree.
It does not close the general exceptional-model step.

[[theory/g1_tower/L858_short_binary_contact_small_poles/_index|L858]]
supplies a coprime family with exponentially small poles and exactly
twice-degree binary contact. It falls short of the logarithmic contact
threshold asymptotically and is retained as a precise control.

The [editable proof sketch](proof_sketch.md) gives the exact remaining
matrix inequality, the failed spectral reduction, and the reason that
periodic coefficientwise amplification cannot produce a counterfamily.
These are author-recorded arguments by Plasma AI. No independent tier
is inferred from the finite [controls](evidence/_index.md).

## Exact open statement

There should exist an integer $\delta_0$ such that, for every integer
$\delta\ge\delta_0$, every coprime $P,Q\in\mathbb Z[z]$ with
$Q(0)\ne0$ and $\delta=\max(\deg P,\deg Q)\ge1$, every positive
integer $K$, and every sequence $c_0,\ldots,c_{K-1}$ satisfying
$c_0=1$ and $c_{i+1}/c_i\in\{1,2\}$, the implication

$$
Q(z)\sum_{i<K}c_i z^i-P(z)\equiv0\pmod{z^K},
\qquad K\ge\frac\delta8\log_2\delta
\quad\Longrightarrow\quad
|\zeta|\ge\frac14+\delta^{-1/4}
\quad(Q(\zeta)=0)
\tag{WP}
$$

holds. An actual refutation requires reduced integer pairs with
$\delta\to\infty$, exact binary contact meeting this threshold, and a
certified pole strictly inside the required radius. A fixed-degree
example, an approximate root, or high contact with stable poles does not
refute this eventual statement.

This is a sufficient input to one step of the route toward
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]. It is not an
equivalent formulation of L527. Neither WP nor its proved same-modulus
subclass supplies arbitrary-choice discrepancy, resolves a rank-two
collapse, or transfers a local evaluation to the chronological target.
