---
name: theory/models_computation/moving_scale_hubs/L5298_finite_prefix_certificate
title: "Finite-prefix zero certificates bound an orbit maximum"
desc: "Zero signed rewards on a quadratic source prefix bound one complete maximum; pointwise cancellation alone supplies no rate."
id: L5298
statement: "For either ternary sign, let K_x>b(x)=floor((3x+1)/2) be a finite integer ceiling with C_1(x,K_x)=0 in L5286. For n>=2, if such ceilings are supplied for every 2<=x<n(n+1), then sup_t T_c^t(n)<max_{2<=x<n(n+1)} K_x. In particular an all-state envelope K_x<=C(x+1)^alpha with fixed C>0 and alpha>=1 gives sup_t T_c^t(n)<C[n(n+1)]^alpha. No such uniform envelope is proved. The elementary upper bound for the minimum zero ceiling is 1+max(b(x),max_{floor(x/2)<v<=x} sup_t T_c^t(v)); neither omission of b(x) nor a converse bound by the largest positive-source peak is valid."
status: proved
tier: 0
depends_on: [L5286, L5449]
created: 2026-10-27T14:00:00Z
updated: 2026-10-27T14:04:45Z
---

# Finite-prefix zero certificates bound an orbit maximum

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5298_finite_prefix_certificate/_proof|_proof]]: A stopped submartingale comparison uses zero rewards at every required state and keeps the support term in the ceiling.

***

The [proof](_proof.md) keeps every state in the required prefix and the
support restriction on its ceiling. It does not turn pointwise certificate
existence into a polynomial rate. Standing is author-recorded, tier 0.

**Dependency roles.**
[[theory/models_computation/moving_scale_hubs/L5286_signed_exit_cancellation/_index|L5286]]
supplies the signed reward bound and ceiling monotonicity.
[[theory/models_computation/moving_scale_hubs/L5449_spatial_escape_resolvent/_index|L5449]]
supplies the normalized count identity and finite auxiliary stopping.

## Roadmap

The conditional implication is proved; constructing its ceilings with a
uniform rate remains open. The
[[research/models_computation/moving_scale_hubs/weighted_residual|research argument]]
distinguishes this maximum implication from the rate-free consumers.
The [[research/models_computation/moving_scale_hubs/evidence/_index|evidence entry point]]
with `--residual-only` recomputes the finite prefix and cancellation witnesses.
There is no numerical premise or independent promotion.
