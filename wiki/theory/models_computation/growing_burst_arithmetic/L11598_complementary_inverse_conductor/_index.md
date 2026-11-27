---
name: theory/models_computation/growing_burst_arithmetic/L11598_complementary_inverse_conductor
desc: "L11598: Complementary inverse conductor saturation."
tags: []
sources: []
id: "L11598"
statement: "Let p>q>=2 be coprime integers, c=p-q and M>=1. Suppose one positive integer y_0 has an integer binary prefix q*y_(j+1)=p*y_j+c*e_j for 0<=j<M, e_j in {0,1}. Put E_M=sum_(j<M)e_j X^j, F_0=p*y_0+c*E_M and F_1=-p*(y_0+1)+c*sum_(j<M)(1-e_j)X^j. Let f_i=F_i(0), R_i=f_i/F_i modulo X^M, D_i the least positive common denominator of the coefficients of R_i, A_i=D_i R_i and T_i=D_i f_i. Then gcd(|T_0|,|T_1|)=q^M. For integers u,v with u*T_0+v*T_1=q^M, the integer polynomial Phi=(1-X)[u*A_0*(p*y_0+c*U)+v*A_1*(-p*(y_0+1)-c*U)-q^M]+v*c*A_1 has contact Phi(X,E_M)=0 modulo X^M and Phi(q/p,-p*y_0/c)=-c*q^M/p. This cancels outside primes from the constants without bounding the primitive polynomial height."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T04:30:24Z
updated: 2026-10-29T04:30:24Z
---

# theory/models_computation/growing_burst_arithmetic/L11598_complementary_inverse_conductor

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L11598_complementary_inverse_conductor/_proof|_proof]]: Complete author argument for complementary inverse conductor saturation.

***

Let p>q>=2 be coprime integers, c=p-q and M>=1. Suppose one positive integer y_0 has an integer binary prefix q*y_(j+1)=p*y_j+c*e_j for 0<=j<M, e_j in {0,1}. Put E_M=sum_(j<M)e_j X^j, F_0=p*y_0+c*E_M and F_1=-p*(y_0+1)+c*sum_(j<M)(1-e_j)X^j. Let f_i=F_i(0), R_i=f_i/F_i modulo X^M, D_i the least positive common denominator of the coefficients of R_i, A_i=D_i R_i and T_i=D_i f_i. Then gcd(|T_0|,|T_1|)=q^M. For integers u,v with u*T_0+v*T_1=q^M, the integer polynomial Phi=(1-X)[u*A_0*(p*y_0+c*U)+v*A_1*(-p*(y_0+1)-c*U)-q^M]+v*c*A_1 has contact Phi(X,E_M)=0 modulo X^M and Phi(q/p,-p*y_0/c)=-c*q^M/p. This cancels outside primes from the constants without bounding the primitive polynomial height.

Author-recorded, tier 0. The [[theory/models_computation/growing_burst_arithmetic/L11598_complementary_inverse_conductor/_proof|complete argument]] has no independent review or Lean warrant.

## How to verify

Read the proof and run the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/canonical_remainders/evidence/_index|finite exact checks, with their stated scope and controls]]. These computations do not establish any infinite exclusion.

## Roadmap

The displayed algebraic result is complete at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/canonical_remainders/_index|source-value construction]] retains the missing cofinal primitive height and native Gamma-price estimate.
