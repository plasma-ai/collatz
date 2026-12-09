---
name: theory/g2_divergence/L11334_paid_schedule_compactness
title: Compactness and exclusion of uniformly paid original schedules
desc: "Uniform finite-horizon storage and mixed-switch bounds give an infinite original schedule, which the conditional polynomial consumer excludes on a divergent orbit."
tags: []
sources: []
id: L11334
statement: |
  Fix one positive ordinary shortcut orbit X_t=T^t(n), an initial time,
  a fixed allowed set of switch cuts, 0<theta<1 and C>0. Eligible states
  are primitive original rays (A,B), A>0, An+B nonzero, drawn from any
  fixed subset of the entire literal partial-clearing bank of this orbit.
  Write Q=2^v2(An+B)/(A+abs(B)) and N_t=P_t/Q for complete local price P_t.
  A finite paid schedule stores one eligible original r_t at every time,
  with N_t(r_t)^2<=C*X_t^theta. It may change originals only at allowed
  cuts t, where N_t(r_(t-1))*N_t(r_t)<=C*X_t^theta; the old price is
  its full transported price at t, whether or not it meets the solo bound.
  If schedules exist to arbitrarily large horizons with these same data,
  an infinite paid schedule exists. Assuming the published input in L11331,
  such schedules cannot exist to arbitrarily large horizons when X_t
  diverges to infinity. No supplier or uniform choice of C is asserted.
status: proved
tier: 0
depends_on: [L11328, L11331]
created: 2026-10-29T10:43:52Z
updated: 2026-12-09T06:46:49Z
---

# Compactness and exclusion of uniformly paid original schedules

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11334_paid_schedule_compactness/_proof|_proof]]: Exact original-price factorization, mixed reachability, finite branching and the conditional divergent-source contradiction.

***

**Standing.** Author-recorded, tier 0. Compactness and the storage-factor
identity below are elementary. Exclusion on a divergent source is
conditional on the published Evertse premise explicitly retained by
[[theory/g2_divergence/L11331_coupled_polynomial_consumer/_index|L11331's coupled polynomial consumer]].
That published proof is not reconstructed or independently verified here.

**Dependency roles.**
[[theory/g2_divergence/L11328_literal_joint_potential/_index|L11328 supplies complete primitive normalization and Q <= n]],
which make finite branching and expiry valid. L11331 excludes infinitely
many paid changes of primitive original at unbounded states. Repeated
representations of the same original never count as changes.

The [_proof.md](_proof.md) states the exact core, angle and reserve
factorization, gives the paid reachable-set recurrence, and proves the
claim. Full-pd structure is deliberately absent from this implication:
it must enter the still-open supplier of the finite paid schedules.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/renewal_schedules/_index|literal schedule construction supplies exact finite tests and counterexamples to pointwise and initial-credit shortcuts]].
Its evidence checks those finite calculations, not compactness or an
infinite supplier. A first pair's credit need not be an adequate constant.

## Roadmap

Prove that full-pd and permanent source-floor constraints supply paid
schedules for arbitrarily long horizons with one source-dependent
constant and exponent, or derive an actual descent. That implication
is open. This conditional reduction does not prove L528 and has no
independently confirmed keystone classification.
