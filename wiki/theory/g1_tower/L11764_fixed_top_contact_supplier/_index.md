---
name: theory/g1_tower/L11764_fixed_top_contact_supplier
desc: "Two fixed top fibers supply root separation exactly when their complete pointwise prices are sublinear."
tags: []
sources: []
id: L11764
statement: |
  For the central one-flip trace-contact lattice with k>=3 and h=c+2k+21,
  suppose its fixed top image is P_2={(x,y):x=y mod2}. Let v_1,v_2 lift
  (1,1),(0,2), and L=K_(h-1) in the complete pair metric. Every choice from
  the two fibers has cross residual with leading coefficient 2, and hence
  separates at w=2^(2k+25)/a^(2k+18) for a=3 and5. Cofinal o(kT)-log lifts
  in these fibers are equivalent to the two pointwise price estimates in
  L11763, including the real perpendicular parts. The N/PC full-pencil
  premises also imply the required top image over composite moduli. These
  are sufficient inputs for calibrated separation, with no converse from it.
status: proved
tier: 0
depends_on: [L10758, L11755, L11757, L11762, L11763]
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T16:01:14Z
---

# theory/g1_tower/L11764_fixed_top_contact_supplier

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11764_fixed_top_contact_supplier/_proof|_proof]]: Two fixed top fibers supply root separation exactly when their complete pointwise prices are sublinear.

***

**Standing.** Author-recorded, tier 0. No independent examination is claimed.

**Dependency roles.** [[theory/g1_tower/L10758_one_flip_contact_border/_index|L10758 supplies the kernel rank]]; [[theory/g1_tower/L11762_contact_boundary_reversal/_index|L11762 supplies boundary separation]]; [[theory/g1_tower/L11763_pointwise_dual_price/_index|L11763 supplies the exact pointwise price equivalence]]; [[theory/g1_tower/L11755_pade_contact_metric_transport/_index|L11755 supplies Padé reconstruction]] and [[theory/g1_tower/L11757_complete_pencil_dual/_index|L11757 supplies the conditional full pencil code]].

**How to verify.** Read the [complete argument](_proof.md) and the [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/boundary_fibers/evidence/_index|exact finite evidence and its limitations]].
The evidence command is `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/trace_contact_balance/boundary_fibers/evidence/main.py`,
run from the repository root. A finite check establishes no cofinal estimate.

## Roadmap

The [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/boundary_fibers/argument|boundary-fiber argument]] states the consequence for
[[theory/g1_tower/L11749_cofinal_trace_root_separation/_index|the calibrated separation target]] and keeps ordinary-positive-integer
H1 acquisition separate. The proposition itself has no remaining proof obligation at its recorded scope.
