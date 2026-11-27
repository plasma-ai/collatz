---
name: theory/models_computation/growing_burst_arithmetic/L8192_scaled_native_dual_condition
title: "L8192: The source-scaled dual condition"
desc: "Native divisibility fixes the dual-point scale and leaves an error bounded by a power of 243."
tags: []
sources: []
id: "L8192"
statement: "Put P=243, Q=128, rho=P/Q. Let J,t,n be integers with t>=1, n>=0 and n+t<=J, let epsilon_0,...,epsilon_(J-1) be binary, and let positive integers y_0,...,y_J satisfy Q y_(j+1)=P y_j+115 epsilon_j. Let M_(h,i)=epsilon_(h+i) for 0<=h<t, 0<=i<=n, V=ker_R M, Lambda=ker_Z M, and pi_V be Euclidean orthogonal projection. Put C=y_J rho^(-J), f=pi_V(1,rho,...,rho^n), and w=pi_V(y_0,...,y_n)/Q^t. Then Lambda*=pi_V(Z^(n+1)), w belongs to Lambda*, and ||w-(C/Q^t)f||_2<=sqrt(n+1)P^(-t). No assertion that w is nonzero or converse to a signed-row exclusion is made."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T07:07:29Z
---

# L8192: The source-scaled dual condition

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8192_scaled_native_dual_condition/_proof|_proof]]: Primitive-lattice duality, exact divisibility and finite tail projection at the native scale.

***

Put P=243, Q=128, rho=P/Q. Let J,t,n be integers with t>=1, n>=0 and n+t<=J, let epsilon_0,...,epsilon_(J-1) be binary, and let positive integers y_0,...,y_J satisfy Q y_(j+1)=P y_j+115 epsilon_j. Let M_(h,i)=epsilon_(h+i) for 0<=h<t, 0<=i<=n, V=ker_R M, Lambda=ker_Z M, and pi_V be Euclidean orthogonal projection. Put C=y_J rho^(-J), f=pi_V(1,rho,...,rho^n), and w=pi_V(y_0,...,y_n)/Q^t. Then Lambda*=pi_V(Z^(n+1)), w belongs to Lambda*, and ||w-(C/Q^t)f||_2<=sqrt(n+1)P^(-t). No assertion that w is nonzero or converse to a signed-row exclusion is made.

This is author-recorded, tier 0. The [complete proof](_proof.md) supplies a necessary condition only. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/calibration|explicit unscaled counterexamples]] explain why omitting Q^t produces the wrong question. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/evidence/_index|exact finite evidence]] checks rational projections on three native banks.

## Roadmap

Prove a useful directional separation theorem at this actual scale, with source-zero points and coefficient costs retained; then supply an arbitrary-conductor bridge.
