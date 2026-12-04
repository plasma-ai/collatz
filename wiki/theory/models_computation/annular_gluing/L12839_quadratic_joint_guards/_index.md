---
name: theory/models_computation/annular_gluing/L12839_quadratic_joint_guards
title: "Quadratic modular lifts and joint integer-root guards"
desc: "A quadratic image space has a root-free member exactly when it has no common finite-field root; at most three source rows give a joint integer-root guard."
tags: []
sources: []
id: "L12839"
statement: "Over every odd prime field, a subspace of polynomials of degree at most two contains a polynomial with no field root if and only if its members have no common field root. For the dividends of L12838 with k=2 at one word length N, divide each D_i and T_i by the odd part g_i of its coefficient gcd, obtaining integral d_i and rational t_i with unchanged Q^N divisibility. If r<=3 normalized rows span an image with no common root modulo an odd prime ell, an integral combination d_*=sum a_i d_i with |a_i|<=(ell-1)/2 has no root modulo ell and cost t_*=sum |a_i|t_i<=((ell-1)/2)sum t_i; hence (Y+1)^2>Q^N/t_* on every actual positive integer source Y. More generally, if a collection of nonzero degree-at-most-k source polynomials has no common root in an admissible integer class, at most k+1 rows already have no common root there. Their source price is the minimum of their individual Q^(N_i)/T_i, not the sum; for a common N and k=2 it is Q^N/max T_i. The bound three cannot be reduced to two even for quadratic comparisons whose pairwise common roots are compatible with a whole native prefix."
status: proved
tier: 0
depends_on: ["L12838"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T23:02:02Z
---

# Quadratic modular lifts and joint integer-root guards

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L12839_quadratic_joint_guards/_proof|_proof]]: Exact author-recorded argument, controls and limitations.

***

Over every odd prime field, a subspace of polynomials of degree at most two contains a polynomial with no field root if and only if its members have no common field root. For the dividends of L12838 with k=2 at one word length N, divide each D_i and T_i by the odd part g_i of its coefficient gcd, obtaining integral d_i and rational t_i with unchanged Q^N divisibility. If r<=3 normalized rows span an image with no common root modulo an odd prime ell, an integral combination d_*=sum a_i d_i with |a_i|<=(ell-1)/2 has no root modulo ell and cost t_*=sum |a_i|t_i<=((ell-1)/2)sum t_i; hence (Y+1)^2>Q^N/t_* on every actual positive integer source Y. More generally, if a collection of nonzero degree-at-most-k source polynomials has no common root in an admissible integer class, at most k+1 rows already have no common root there. Their source price is the minimum of their individual Q^(N_i)/T_i, not the sum; for a common N and k=2 it is Q^N/max T_i. The bound three cannot be reduced to two even for quadratic comparisons whose pairwise common roots are compatible with a whole native prefix.

## Standing and evidence

The [proof](_proof.md) is author-recorded, tier 0. No independent
review or Lean warrant is claimed. [[research/models_computation/annular_gluing/coupled_payment/original_bank/nonlinear_comparisons/evidence/_index|The exact executable evidence]]
checks the retained finite witnesses; general deductions rely on the written argument.

## Roadmap

The stated proposition is closed at author-recorded scope.
[[research/models_computation/annular_gluing/coupled_payment/original_bank/nonlinear_comparisons/_index|The native-source and original-bank applications]]
retain their separate open obligations.

**Dependency roles.** [[theory/models_computation/annular_gluing/L12838_nonlinear_source_comparisons/_index|L12838 supplies the integral source dividends and their full costs]] used in the native specialization.
