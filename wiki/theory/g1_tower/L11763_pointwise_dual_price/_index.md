---
name: theory/g1_tower/L11763_pointwise_dual_price
desc: "A fixed affine lattice point has a dual phase price equivalent to its distance, without a character-order factor."
tags: []
sources: []
id: L11763
statement: |
  For a rank-n>=1 Euclidean lattice L and w in its real span, let
  mu=min_{l in L}||w+l|| and nu=sup_{0!=y in L^*}dist(<y,w>,Z)/||y||.
  Then nu<=mu<=sqrt(2pi)n nu, with strict upper inequality when nu>0.
  For an ambient v=w+v_perp the complete squared affine-fiber minimum lies
  between ||v_perp||^2+nu^2 and ||v_perp||^2+2pi n^2 nu^2.
  For integer row basis B and integral v, G=BB^t, D=det G, C=adj G,
  a=CBv give nu^2=sup_{z!=0}dist(z^t a,DZ)^2/(D z^t C z).
  No finite-order or character-index factor is required.
status: proved
tier: 0
depends_on: [L11748]
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T16:01:14Z
---

# theory/g1_tower/L11763_pointwise_dual_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11763_pointwise_dual_price/_proof|_proof]]: A fixed affine lattice point has a dual phase price equivalent to its distance, without a character-order factor.

***

**Standing.** Author-recorded, tier 0. No independent examination is claimed.

**Dependency roles.** [[theory/g1_tower/L11748_parity_coset_transference/_index|L11748 supplies only its explicitly derived shifted Gaussian tail estimate]]. The pointwise inequality, second moment and adjugate formula are proved here.

**How to verify.** Read the [complete argument](_proof.md) and the [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/boundary_fibers/evidence/_index|exact finite evidence and its limitations]].
The evidence command is `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/trace_contact_balance/boundary_fibers/evidence/main.py`,
run from the repository root. A finite check establishes no cofinal estimate.

## Roadmap

The [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/boundary_fibers/argument|boundary-fiber argument]] states the consequence for
[[theory/g1_tower/L11749_cofinal_trace_root_separation/_index|the calibrated separation target]] and keeps ordinary-positive-integer
H1 acquisition separate. The proposition itself has no remaining proof obligation at its recorded scope.
