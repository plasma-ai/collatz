---
name: theory/models_computation/pair_trace/L6030_residual_source_bound_supplier
desc: "A drop of the transported physical source cap below the original integer does not force a unit donor at the internal endpoint."
tags: []
sources: []
id: L6030
statement: |
  For every positive unit n and actual prefix x_t with clock
  A_t>=1 and kappa_U(x_t)=A_t, every actual unit inverse prefix b
  from x_t to z with clock k satisfying k*z/A_t<n has an actual
  unit incoming continuation at z of clock greater than A_t/k.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T02:50:00Z
updated: 2026-10-27T03:09:13Z
---

# theory/models_computation/pair_trace/L6030_residual_source_bound_supplier

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6030_residual_source_bound_supplier/_refutation|_refutation]]: Complete unit source pools at 31 and 41 refute the proposed cap-drop supplier without an incoming-length cutoff.

[[theory/models_computation/pair_trace/L6030_residual_source_bound_supplier/evidence/_index|evidence/]]: Complete positive unit source pools refute source-bound supply at 31 and 41.

***

The statement is **refuted**. The [counterexample](_refutation.md)
is n=31, t=0 and inverse word b=01, taking 31 to 41 with k=3/4.
Its source cap is 123/4<31, but kappa_U(31)=kappa_U(41)=1.
The required local clock would be 4/3.

The valid cap identity bounds possible donors but does not supply
one. The [unit-code construction](../../../../research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/unit_codes.md)
retains moving endpoints and actual local-clock tests as the open
repair. No all-time tight positive orbit is exhibited.

## Roadmap

The cap-drop implication is false. A source-conditioned lower
supply estimate at some later endpoint remains open.

## Verification

Author-recorded, tier 0. No independent review or Lean proof is asserted.
The [executable evidence](evidence/_index.md) states its finite scope;
universal conclusions use the written argument.
